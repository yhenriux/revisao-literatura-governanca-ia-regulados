"""Worker contínuo sobre a fila SQLite existente. Sem esperas entre tarefas prontas."""
import argparse, asyncio, collections, json, os, pathlib, re, signal, time
from urllib.parse import urlsplit
from recuperar import Queue, utc, digest, norm_url, rows, eligible_route, TEMP

class Daemon(Queue):
    def __init__(self,root):
        super().__init__(root)
        self.stop=False
        self.created=utc()
        self.recent=collections.deque(maxlen=24)
        self.base_count=self.db.execute("SELECT count(*) FROM attempt").fetchone()[0]
        self.follow={}
        self.ident=digest(self.created)
    def log(self,event,**data):
        print(json.dumps(dict(evento=event,utc=utc(),pid=os.getpid(),**data),ensure_ascii=False),flush=True)
    def ack(self,r,code,outcome,note,elapsed,retry_after=0):
        old=self.metrics["copias"]
        super().ack(r,code,outcome,note,elapsed,retry_after)
        copied=self.metrics["copias"]>old
        self.recent.append(code in TEMP)
        self.log("tarefa_persistida",id_rota=r["id"][:12],fonte=r["host"],http=code,recuperado=copied,segundos=round(elapsed,2),checados=self.metrics["checados"],copias=self.metrics["copias"])
    def ready(self):
        t=time.time()
        return self.db.execute("""SELECT r.*,d.priority,d.payload FROM route r JOIN doc d ON d.id=r.doc LEFT JOIN host h ON h.name=r.host
            WHERE r.allowed=1 AND r.state IN ('pendente','aguardar') AND r.retry_at<=? AND coalesce(h.next_at,0)<=?
            AND d.truth!='texto_recuperado_conferido' ORDER BY d.priority,(r.version!='publishedVersion'),r.n,r.id""",(t,t)).fetchall()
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
    def heartbeat(self,active,budget,elapsed):
        state=dict(self.db.execute("SELECT state,count(*) FROM route GROUP BY state"))
        p=self.p/"06_continuo_heartbeat.json"; tmp=p.with_suffix(".tmp")
        data=dict(pid=os.getpid(),inicio_utc=self.created,utc=utc(),ativos=len(active),workers_limite=budget,
                  checados=self.metrics["checados"],copias=self.metrics["copias"],rotas=state,
                  minutos=round(elapsed/60,3),documentos_por_minuto=round(60*self.metrics["checados"]/max(elapsed,1),2))
        tmp.write_text(json.dumps(data,ensure_ascii=False)); tmp.replace(p)
        self.log("heartbeat",**{k:v for k,v in data.items() if k not in {"pid","utc"}})
    async def feed_discovery(self):
        # Discovery lives in separate processes; never start a second acquisition writer.
        plans=[("openaire",["descobrir_openaire.py","150","--ampliar-rotas"],1800),
               ("datacite",["06_pipeline_recuperacao/descobrir_datacite.py","--limite","100"],1800),
               ("europe_pmc",["descobrir_europe_pmc.py","90"],1800),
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
        self.catalog_seen=sig
        self.log("catalogo_reconciliado",checkpoint=sig,novas_rotas_diretas=added)
    async def loop(self,workers,timeout,discover):
        trace_start=time.monotonic(); pulse=0;check=0; active={}; sem=asyncio.Semaphore(1); last_discovery=-1e9
        self.log("processo_iniciado",inicio_utc=self.created,limite_workers=workers,inventario=self.ingest())
        while not self.stop or active:
            now=time.monotonic();elapsed=now-trace_start
            budget=max(2,workers//2) if len(self.recent)>=12 and sum(self.recent)/len(self.recent)>0.45 else workers
            if now>=pulse:
                self.db.execute("INSERT OR REPLACE INTO run VALUES(?,?,?,?,?,?)",(self.ident,self.created,None,self.metrics["checados"],self.metrics["checados"],self.metrics["copias"]));self.db.commit()
                self.heartbeat(active,budget,elapsed);pulse=now+8
            if not self.stop:
                if discover and now-last_discovery>=60:
                    await self.feed_discovery();last_discovery=now
                if now>=check:
                    self.feed_catalog();check=now+10
                if len(active)<budget:
                    used_h={r["host"] for r in active.values()};used_d={r["doc"] for r in active.values()}
                    for r in self.ready():
                        if r["host"] in used_h or r["doc"] in used_d:continue
                        t=asyncio.create_task(self.protect(r,sem,timeout))
                        active[t]=r;used_h.add(r["host"]);used_d.add(r["doc"])
                        if len(active)>=budget:break
            if active:
                done,_=await asyncio.wait(active,timeout=min(2,max(.01,pulse-time.monotonic())),return_when=asyncio.FIRST_COMPLETED)
                for t in done:
                    active.pop(t)
                    # Stop and preserve state for supervisor only for a non-local failure.
                    t.result()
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
    p.add_argument("--workers",type=int,default=8);p.add_argument("--timeout",type=int,default=14)
    p.add_argument("--sem-descoberta",action="store_true");a=p.parse_args()
    q=Daemon(a.raiz.resolve())
    async def run():
        loop=asyncio.get_running_loop()
        for s in (signal.SIGINT, signal.SIGTERM):loop.add_signal_handler(s,lambda:setattr(q,"stop",True))
        await q.loop(max(2,min(a.workers,12)),a.timeout,not a.sem_descoberta)
    asyncio.run(run())
if __name__=="__main__":main()
