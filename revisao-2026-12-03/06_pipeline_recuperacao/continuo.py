"""Worker contínuo sobre a fila SQLite existente. Sem esperas entre tarefas prontas."""
import argparse, asyncio, collections, json, os, pathlib, re, signal, time
from urllib.parse import urlsplit
from recuperar import Queue, utc, digest, norm_url, rows, eligible_route, TEMP
from escalonamento import Scale, distribute, next_test_level, sustained_denial
import pmc_oai, zenodo_publico, html_oa, intech_html

class Daemon(Queue):
    def __init__(self,root):
        super().__init__(root)
        self.stop=False
        self.created=utc()
        self.recent=collections.deque(maxlen=24)
        self.last_minute=collections.deque()
        self.base_count=self.db.execute("SELECT count(*) FROM attempt").fetchone()[0]
        self.follow={}
        self.ident=digest(self.created)
        self.scale=Scale()
        self.last_scale=time.monotonic()
        bm=self.p/"06_benchmark_workers.json"
        if bm.exists():
            try:
                old=json.loads(bm.read_text())
                if old and old[-1].get("escolhido") in (8,16,32):
                    self.scale.chosen=old[-1]["escolhido"]
            except (ValueError,TypeError):pass
        self.nonpdf=collections.Counter()
        self.db.execute("CREATE TABLE IF NOT EXISTS lease_live(route TEXT PRIMARY KEY,doc TEXT UNIQUE,host TEXT UNIQUE,owner TEXT,claimed TEXT)")
        # Exclusive whole-acervo lock proves the previous writer is gone before reassigning stale leases.
        old=self.db.execute("SELECT count(*) FROM lease_live").fetchone()[0]
        self.db.execute("DELETE FROM lease_live");self.db.commit()
        if old:self.log("leases_retomadas_apos_termino_do_exclusivo",quantidade=old)
    def log(self,event,**data):
        print(json.dumps(dict(evento=event,utc=utc(),pid=os.getpid(),**data),ensure_ascii=False),flush=True)
    def ack(self,r,code,outcome,note,elapsed,retry_after=0,receipt_pre_effected=False):
        old=self.metrics["copias"]
        super().ack(r,code,outcome,note,elapsed,retry_after,receipt_pre_effected)
        copied=self.metrics["copias"]>old
        self.recent.append(code in TEMP)
        self.last_minute.append((time.monotonic(),copied))
        self.scale.completed(time.monotonic()-self.scale.started,copied,code in TEMP,elapsed)
        if code==200 and not copied and note.startswith("resposta não é PDF íntegro"):
            self.nonpdf[r["host"]]+=1
            if self.nonpdf[r["host"]]>=4:
                self.db.execute("INSERT INTO host VALUES (?,?,?) ON CONFLICT(name) DO UPDATE SET next_at=max(next_at,excluded.next_at),reason=excluded.reason",(r["host"],time.time()+3600,"quatro respostas não-PDF; investigar XML/HTML oficial"))
                self.db.commit(); self.nonpdf[r["host"]]=0
                self.log("gargalo_desviado",fonte=r["host"],motivo="respostas não PDF; domínio em espera, os demais continuam")
        if code in (401,403):
            host=r["host"]
            last=self.db.execute("SELECT doc,code FROM attempt WHERE url LIKE ? ORDER BY at DESC LIMIT 3",
                                 ("https://"+host+"/%",)).fetchall()
            if sustained_denial(last):
                self.db.execute("UPDATE host SET next_at=max(next_at,?),reason=? WHERE name=?",
                    (time.time()+21600,"três recusas consecutivas; buscar apenas fontes alternativas durante a espera",host))
                self.db.commit()
                self.log("gargalo_desviado",fonte=host,motivo="recusas repetidas em três relatos; ampliação da espera apenas nesta fonte")
        if r["kind"]==zenodo_publico.KIND and code in {301,302,303,307,308}:
            recent=self.db.execute("SELECT code FROM attempt WHERE url LIKE ? ORDER BY at DESC LIMIT 3",
                                   (zenodo_publico.BASE+"%",)).fetchall()
            if len(recent)==3 and all(x[0] in {"301","302","303","307","308"} for x in recent):
                self.db.execute("UPDATE host SET next_at=max(next_at,?),reason=? WHERE name=?",
                    (time.time()+21600,"três redirecionamentos sem dados verificáveis; revisão da fonte",zenodo_publico.HOST))
                self.db.commit()
                self.log("gargalo_desviado",fonte=zenodo_publico.HOST,motivo="três redirecionamentos; pausa apenas nesta fonte")
        self.log("tarefa_persistida",id_rota=r["id"][:12],fonte=r["host"],http=code,recuperado=copied,segundos=round(elapsed,2),checados=self.metrics["checados"],copias=self.metrics["copias"])
    def reconcile_pmc_authorship(self):
        """Queue each legacy identity rejection once after the validator was corrected."""
        self.db.execute("""CREATE TABLE IF NOT EXISTS pmc_authorship_replay(
            doc TEXT, url TEXT, queued TEXT, PRIMARY KEY(doc,url))""")
        candidates=self.db.execute("""SELECT DISTINCT a.doc,a.url,d.payload FROM attempt a
            JOIN doc d ON d.id=a.doc
            WHERE a.code='200' AND a.detail='identidade exige conferência de título/autoria/ano'
            AND a.url LIKE ? AND d.truth!='texto_recuperado_conferido'
            AND NOT EXISTS (SELECT 1 FROM pmc_authorship_replay p WHERE p.doc=a.doc AND p.url=a.url)
            AND NOT EXISTS (SELECT 1 FROM attempt h WHERE h.doc=a.doc
                AND h.url LIKE ? AND h.code IN ('401','403','429','503'))""",
            (pmc_oai.BASE+"%","https://"+pmc_oai.HOST+"/%")).fetchall()
        n=0
        with self.db:
            for a in candidates:
                doc,url=a["doc"],a["url"]
                d=json.loads(a["payload"])
                if (not pmc_oai.valid_url(url) or not d["doi"] or not d["authors"]
                    or re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",d["title"],re.I)):
                    continue
                self.db.execute("""INSERT INTO route(id,doc,url,host,source,kind,version,allowed,state)
                    VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET allowed=1,state='pendente'
                    WHERE route.state IN ('tentado','tentado_anteriormente','outra_estrategia')""",
                    (digest(doc+" "+url),doc,url,pmc_oai.HOST,"PMC OAI-PMH oficial; rever autoria",
                    pmc_oai.KIND,"a confirmar em JATS",1,"pendente"))
                self.db.execute("INSERT INTO pmc_authorship_replay VALUES(?,?,?)",(doc,url,utc()))
                n+=1
        if n:self.log("pmc_revalidacao_autoria_enfileirada",rotas=n,nota="Uma revalidação por rota; mesmas reservas e limites.")
    def ready(self):
        t=time.time()
        return self.db.execute("""SELECT r.*,d.priority,d.payload FROM route r JOIN doc d ON d.id=r.doc LEFT JOIN host h ON h.name=r.host
            WHERE r.allowed=1 AND r.state IN ('pendente','aguardar') AND r.retry_at<=? AND coalesce(h.next_at,0)<=?
            AND d.truth!='texto_recuperado_conferido' AND (r.kind!=? OR ?)
            ORDER BY d.priority,(r.version!='publishedVersion'),r.n,r.id""",(t,t,pmc_oai.KIND,pmc_oai.eligible_now())).fetchall()
    def next_time(self):
        v=self.db.execute("""SELECT min(max(r.retry_at,coalesce(h.next_at,0))) FROM route r LEFT JOIN host h ON r.host=h.name
            JOIN doc d ON d.id=r.doc WHERE r.allowed=1 AND r.state IN ('pendente','aguardar')
            AND d.truth!='texto_recuperado_conferido'""").fetchone()[0]
        return v
    async def protect(self,r,cr,timeout):
        try: await self.one(r,cr,timeout)
        except (OSError,ValueError,KeyError,UnicodeError) as ex:
            self.log("falha_isolada",id_rota=r["id"][:12],classe=type(ex).__name__)
            self.ack(r,"FalhaLocal","tentativa_sem_validacao","revisar falha local; não determina acesso",0)
    def claim(self,r):
        # Readiness may have changed since scheduling; acquire only a fresh exclusive lease.
        now=time.time()
        with self.db:
            self.db.execute("BEGIN IMMEDIATE")
            check=self.db.execute("""SELECT 1 FROM route r JOIN doc d ON r.doc=d.id
                LEFT JOIN host h ON r.host=h.name WHERE r.id=? AND r.allowed=1
                AND r.state IN ('pendente','aguardar') AND r.retry_at<=?
                AND coalesce(h.next_at,0)<=? AND d.truth!='texto_recuperado_conferido'""",(r["id"],now,now)).fetchone()
            if not check:return False
            return bool(self.db.execute("INSERT OR IGNORE INTO lease_live VALUES(?,?,?,?,?)",
                (r["id"],r["doc"],r["host"],self.ident,utc())).rowcount)
    def heartbeat(self,active,budget,elapsed):
        state=dict(self.db.execute("SELECT state,count(*) FROM route GROUP BY state"))
        p=self.p/"06_continuo_heartbeat.json"; tmp=p.with_suffix(".tmp")
        tick=time.monotonic()
        while self.last_minute and self.last_minute[0][0] <= tick-60:
            self.last_minute.popleft()
        data=dict(pid=os.getpid(),inicio_utc=self.created,utc=utc(),ativos=len(active),workers_limite=budget,
                  checados=self.metrics["checados"],copias=self.metrics["copias"],rotas=state,
                  minutos=round(elapsed/60,3),documentos_por_minuto=round(60*self.metrics["checados"]/max(elapsed,1),2),
                  tentativas_ultimos_60s=len(self.last_minute),
                  copias_confirmadas_ultimos_60s=sum(x[1] for x in self.last_minute),
                  copias_confirmadas_por_hora=round(3600*self.metrics["copias"]/elapsed,2) if elapsed>=60 else None)
        tmp.write_text(json.dumps(data,ensure_ascii=False)); tmp.replace(p)
        self.log("heartbeat",**{k:v for k,v in data.items() if k not in {"pid","utc"}})
    async def feed_discovery(self):
        # Discovery lives in separate processes; never start a second acquisition writer.
        plans=[("openaire",["descobrir_openaire.py","150","--ampliar-rotas"],1800),
               ("datacite",["06_pipeline_recuperacao/descobrir_datacite.py","--limite","100"],1800),
               ("europe_pmc",["descobrir_europe_pmc.py","90"],1800),
               ("pmc_idconv",["06_pipeline_recuperacao/descobrir_pmc_idconv.py"],120),
               ("doaj_oai",["06_pipeline_recuperacao/descobrir_doaj_oai.py","--limite","22"],120),
               ("pmc_ano",["06_pipeline_recuperacao/reconciliar_pmc_ano.py"],180),
               ("promover_pdf",["06_pipeline_recuperacao/ampliar_rotas.py"],180),
               ("repositorios_abertos",["06_pipeline_recuperacao/promover_repositorios_abertos.py"],180),
               ("doi",["descobrir_editor_doi.py","40"],900),
               ("s2",["descobrir_s2_oa.py","200"],3600)]
        d=self.p/"06_descoberta_continua";d.mkdir(exist_ok=True)
        now=time.time()
        for label,args,budget in plans:
            prev=self.follow.get(label)
            if prev and prev[0].returncode is None:continue
            clock=d/(label+".ts")
            if clock.exists() and now-float(clock.read_text())<budget:continue
            clock.write_text(str(now))
            with (d/(label+".log")).open("ab") as f:
                proc=await asyncio.create_subprocess_exec("timeout","140s","python",*args,cwd=self.root,stdout=f,stderr=f)
            self.follow[label]=(proc,now)
            self.log("descoberta_iniciada",fonte=label)
    def feed_catalog(self):
        # The off-thread snapshot is complete before its pointer is atomically replaced.
        ready=self.p/"06_catalogo_continuo.ready"
        if not ready.exists():return
        sig=ready.read_text().strip()
        if sig==getattr(self,"catalog_seen",""):return
        snap=(self.p/"06_snapshots"/sig/"etapa06_execucao"/"privado"/"06_rotas_texto_integral.csv")
        if not snap.exists() or not re.fullmatch(r"[0-9T]+",sig):return
        states={x["id"]:x for x in self.db.execute("SELECT * FROM doc")}
        denied={(x["doc"],urlsplit(x["url"]).hostname) for x in self.db.execute("SELECT doc,url FROM attempt WHERE code IN ('401','403')")}
        added=0
        with self.db:
            for a in rows(snap):
                d=a["document_id"]; u=norm_url(a["url"]); h=urlsplit(u).hostname or ""; r=states.get(d)
                if not r or self.db.execute("SELECT 1 FROM route WHERE id=?",(digest(d+" "+u),)).fetchone():continue
                orig=json.loads(r["payload"])
                allowed=bool(eligible_route(u,a["tipo_rota"]) and orig["doi"]
                    and not re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",orig["title"],re.I))
                st="copia_existente" if r["truth"]=="texto_recuperado_conferido" else "restricao_registrada" if (d,h) in denied else "pendente" if allowed else "outra_estrategia"
                self.db.execute("INSERT OR IGNORE INTO route(id,doc,url,host,source,kind,version,allowed,state) VALUES(?,?,?,?,?,?,?,?,?)",
                    (digest(d+" "+u),d,u,h,a["fonte_catalogo"],a["tipo_rota"],a["versao_catalogo"],int(allowed),st))
                added+=int(st=="pendente")
        with self.db:
            l=list(self.db.execute("SELECT doc,url FROM route WHERE kind='pmc_xml' OR host=?", (pmc_oai.HOST,)))
            tested={(x["doc"],norm_url(x["url"])) for x in self.db.execute("SELECT doc,url FROM attempt WHERE url LIKE ?",(pmc_oai.BASE+"%",))}
            for x in l:
                d=x["doc"]; u=pmc_oai.route_for(x["url"]); r=states.get(d)
                if not u or not r or r["truth"]=="texto_recuperado_conferido" or (d,u) in tested or (d,pmc_oai.HOST) in denied:continue
                orig=json.loads(r["payload"])
                if not orig["doi"] or re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",orig["title"],re.I):continue
                added+=self.db.execute("INSERT OR IGNORE INTO route(id,doc,url,host,source,kind,version,allowed,state) VALUES(?,?,?,?,?,?,?,?,?)",
                    (digest(d+" "+u),d,u,pmc_oai.HOST,"PMC OAI-PMH oficial",pmc_oai.KIND,"a confirmar em JATS",1,"pendente")).rowcount
        with self.db:
            known_zenodo={x["doc"] for x in self.db.execute("SELECT doc FROM attempt WHERE url LIKE ?",("https://zenodo.org/%",))}
            for d,r in states.items():
                if d in known_zenodo or r["truth"]=="texto_recuperado_conferido" or (d,zenodo_publico.HOST) in denied:continue
                orig=json.loads(r["payload"]); u=zenodo_publico.record_url(orig["doi"])
                if not u or re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",orig["title"],re.I):continue
                added+=self.db.execute("INSERT OR IGNORE INTO route(id,doc,url,host,source,kind,version,allowed,state) VALUES(?,?,?,?,?,?,?,?,?)",
                    (digest(d+" "+u),d,u,zenodo_publico.HOST,"Zenodo REST oficial",zenodo_publico.KIND,"depósito nativo a confirmar",1,"pendente")).rowcount
        with self.db:
            # No request is made solely because the DOI resolver found a publisher.
            tried={(x["doc"],x["url"]) for x in self.db.execute("SELECT doc,url FROM attempt")}
            for a in rows(snap):
                d=a["document_id"];u=norm_url(a["url"]);r=states.get(d)
                if not r or r["truth"]=="texto_recuperado_conferido" or a["tipo_rota"] not in html_oa.KINDS or not html_oa.allowed(u):continue
                h=urlsplit(u).hostname
                if (d,u) in tried or (d,h) in denied:continue
                orig=json.loads(r["payload"])
                if not orig["doi"] or re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",orig["title"],re.I):continue
                added+=self.db.execute("UPDATE route SET kind=?,source=?,allowed=1,state='pendente' WHERE id=? AND state='outra_estrategia' AND id NOT IN (SELECT route FROM lease_live)",
                    (html_oa.KIND,"HTML editorial com pista OA: "+a["fonte_catalogo"],digest(d+" "+u))).rowcount
        with self.db:
            # A public PDF catalogue entry from IntechOpen also exposes the canonical chapter page.
            # Do not requery hosts that denied access, and never treat a redirect as a recovered copy.
            src=self.db.execute("""SELECT r.doc,r.url,d.payload FROM route r JOIN doc d ON r.doc=d.id
                WHERE r.host=? AND r.kind='pdf_oa_indicado' AND r.version='publishedVersion'
                AND d.truth!='texto_recuperado_conferido'""",(intech_html.HOST,)).fetchall()
            for x in src:
                d=x["doc"];u=intech_html.chapter_page(x["url"])
                orig=json.loads(x["payload"])
                if (not u or not intech_html.DOI.fullmatch(orig["doi"]) or (d,u) in tried or
                    (d,intech_html.HOST) in denied or re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",orig["title"],re.I)):
                    continue
                added+=self.db.execute("""INSERT INTO route(id,doc,url,host,source,kind,version,allowed,state)
                    VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET allowed=1,kind=excluded.kind,state='pendente'
                    WHERE route.state='outra_estrategia' AND route.id NOT IN (SELECT route FROM lease_live)""",
                    (digest(d+" "+u),d,u,intech_html.HOST,"Capítulo HTML editorial indicado no catálogo OA",
                        html_oa.KIND,"publishedVersion",1,"pendente")).rowcount
        self.catalog_seen=sig
        self.log("catalogo_reconciliado",checkpoint=sig,novas_rotas_diretas=added)
    async def loop(self,workers,timeout,discover):
        trace_start=time.monotonic(); pulse=0;check=0; active={}; sem=asyncio.Semaphore(1); last_discovery=-1e9; self.scale.started=trace_start
        self.log("processo_iniciado",inicio_utc=self.created,limite_workers=workers,inventario=self.ingest())
        self.reconcile_pmc_authorship()
        while not self.stop or active:
            now=time.monotonic();elapsed=now-trace_start
            target=min(workers,self.scale.level())
            budget=max(2,target//2) if len(self.recent)>=12 and sum(self.recent)/len(self.recent)>0.45 else target
            if now>=pulse:
                self.db.execute("INSERT OR REPLACE INTO run VALUES(?,?,?,?,?,?)",(self.ident,self.created,None,self.metrics["checados"],self.metrics["checados"],self.metrics["copias"]));self.db.commit()
                self.heartbeat(active,budget,elapsed);pulse=now+8
            if not self.stop:
                if discover and now-last_discovery>=60:
                    await self.feed_discovery();last_discovery=now
                if now>=check:
                    self.feed_catalog();check=now+10
                ready=self.ready()
                hosts={x["host"] for x in ready}|{x["host"] for x in active.values()}
                # Rebenchmark as soon as the next tier becomes feasible, not only at 32.
                next_cap=next_test_level(self.scale.chosen,workers)
                if next_cap and len(hosts)>=next_cap and now-self.last_scale>=300:
                    self.scale=Scale(started=now);self.last_scale=now
                    self.log("reavaliar_escala",dominios_prontos=len(hosts),proximo_teto=next_cap)
                self.scale.observe(elapsed,len(hosts),len(ready),len(active))
                step=self.scale.decide(now)
                if step:
                    self.log("benchmark_escala",**step)
                    dest=self.p/"06_benchmark_workers.json";tmp=dest.with_suffix(".pending")
                    tmp.write_text(json.dumps(self.scale.results,ensure_ascii=False,indent=2));tmp.replace(dest)
                if len(active)<budget:
                    for r in distribute(ready,list(active.values()),budget):
                        if not self.claim(r):continue
                        t=asyncio.create_task(self.protect(r,sem,timeout))
                        active[t]=r
            if active:
                done,_=await asyncio.wait(active,timeout=min(2,max(.01,pulse-time.monotonic())),return_when=asyncio.FIRST_COMPLETED)
                for t in done:
                    r=active.pop(t)
                    # Never release a lease while a blocking download or validator can still commit.
                    t.result()
                    self.db.execute("DELETE FROM lease_live WHERE route=? AND owner=?",(r["id"],self.ident));self.db.commit()
            else:
                if self.stop:break
                earliest=self.next_time()
                other=self.db.execute("SELECT count(*) FROM route WHERE state='outra_estrategia'").fetchone()[0]
                if not discover and earliest is None:
                    self.log("adaptador_sem_tarefa_executavel",outras_rotas=other,nota="não encerra a busca")
                    break
                if int(elapsed)%30<2:
                    self.log("aguardando_rotas",outras_rotas=other,proxima_janela_epoch=earliest)
                await asyncio.sleep(min(3,max(.1,earliest-time.time())) if earliest else 2)
        elapsed=time.monotonic()-trace_start
        self.db.execute("INSERT OR REPLACE INTO run VALUES(?,?,?,?,?,?)",(self.ident,self.created,utc(),self.metrics["checados"],self.metrics["checados"],self.metrics["copias"]));self.db.commit()
        self.heartbeat(active,workers,elapsed)
        self.log("processo_encerrado",parada_solicitada=self.stop)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz",type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1])
    p.add_argument("--workers",type=int,default=32);p.add_argument("--timeout",type=int,default=14)
    p.add_argument("--sem-descoberta",action="store_true");a=p.parse_args()
    q=Daemon(a.raiz.resolve())
    async def run():
        loop=asyncio.get_running_loop()
        for s in (signal.SIGINT, signal.SIGTERM):loop.add_signal_handler(s,lambda:setattr(q,"stop",True))
        await q.loop(max(2,min(a.workers,32)),a.timeout,not a.sem_descoberta)
    asyncio.run(run())
if __name__=="__main__":main()
