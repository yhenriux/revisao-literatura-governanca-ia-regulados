"""Fila persistente para testar rotas OA catalogadas da Etapa 06, sem decidir elegibilidade."""
import argparse, asyncio, collections, csv, datetime as dt, email.utils, fcntl, hashlib
import json, os, pathlib, re, socket, sqlite3, subprocess, time
from urllib.parse import quote, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from http.client import IncompleteRead, RemoteDisconnected
import pmc_oai, zenodo_publico, html_oa

TRUSTED = set("""academic.oup.com acm.org dl.acm.org aclanthology.org assets.cureus.com www.aimspress.com
www.cambridge.org ceur-ws.org d-nb.info dergipark.org.tr digitalcollection.zhaw.ch
journals.plos.org www.frontiersin.org public-pages-files-2025.frontiersin.org
www.jmir.org ai.jmir.org mental.jmir.org formative.jmir.org medinform.jmir.org
pmc.ncbi.nlm.nih.gov www.scielo.br journals.lww.com www.nature.com link.springer.com
www.mdpi.com journal.parker.edu smw.ch philpapers.org journals.internationalrasd.org
invergejournals.com www.isjtrend.com www.ijsr.net www.avepubs.com qjssh.com
journal.ascendiumglobal.org journal.smartpublisher.id journal.scitechgrup.com
www.jisem-journal.com www.scirp.net rsisinternational.org informatics.bmj.com
meridian.allenpress.com www.esmorwd.org produccioncientifica.luz.edu.ve
www.atlantis-press.com ieomsociety.org papers.academic-conferences.org
ebooks.iospress.nl www.econstor.eu scindeks-clanci.ceon.rs spir.aoir.org
ojs.bonviewpress.com direct.mit.edu www.intechopen.com""".split())
# arXiv, Zenodo and preprint servers require dedicated version/deposit resolvers.
SAFE_UNI = re.compile(r"(?:^|\.)(?:edu(?:\.[a-z]{2})?|ac\.[a-z]{2})$")
PDF_PATH = re.compile(r"\.pdf/?$|/(?:download|pdf)(?:/|$)",re.I)
BLOCK = {401,403,429,503}
TEMP = {408,425,429,500,502,503,504,"TimeoutError","URLError","IncompleteRead","RemoteDisconnected"}
MAX_FILE = 35*1024*1024

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def rows(f):
    with f.open(encoding="utf-8-sig",newline="") as x:
        return list(csv.DictReader(x,delimiter=";"))

def digest(x):
    return hashlib.sha256(x.encode()).hexdigest()

def attempt_id(doc,url,at,code,outcome):
    return digest(json.dumps([doc,norm_url(url),at,str(code),outcome]))

def norm_url(url):
    return quote(url.strip(),safe=":/()=%?&+._-~")

def eligible_route(url,kind):
    p=urlsplit(url)
    return (p.scheme=="https" and p.hostname and not p.username and not p.password
            and p.netloc==p.hostname and p.hostname not in pmc_oai.NO_DIRECT and kind in {"pdf_oa_indicado","pdf_indicado_s2"}
            and (p.hostname in TRUSTED or SAFE_UNI.search(p.hostname))
            and bool(PDF_PATH.search(p.path)) and not p.fragment
            and not re.search(r"/(?:login|signin|sign-in|authorize|institutional-access)(?:/|$)",p.path,re.I))

def save(f,data):
    tmp=f.with_suffix(".writing")
    tmp.write_text(json.dumps(data,ensure_ascii=False))
    tmp.replace(f)

def retry_delay(value):
    if value.isdigit(): return int(value)
    if value:
        try:return max(0,int(email.utils.parsedate_to_datetime(value).timestamp()-time.time()))
        except (ValueError,TypeError):pass
    return 0

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args,**kw): return None

def fetch(url,limit,timeout,accept="application/pdf,application/json;q=0.9"):
    start=time.monotonic()
    r=Request(url,headers={"User-Agent":"CGCF scholarly full-text retrieval","Accept":accept})
    try:
        with build_opener(NoRedirect()).open(r,timeout=timeout) as h:
            length=h.headers.get("Content-Length","")
            if length.isdigit() and int(length)>limit:return h.status,"limite de tamanho",None,0,time.monotonic()-start
            body=h.read(limit+1)
            if len(body)>limit:return h.status,"limite de tamanho",None,0,time.monotonic()-start
            return h.status,"",body,0,time.monotonic()-start
    except HTTPError as e:
        return e.code,"redirecionamento não seguido" if 300<=e.code<400 else "resposta HTTP sem documento",None,retry_delay(e.headers.get("Retry-After","")),time.monotonic()-start
    except (OSError,URLError,IncompleteRead,RemoteDisconnected) as e:
        return type(e).__name__,"falha de transporte; não implica inexistência",None,0,time.monotonic()-start

SCHEMA="""
PRAGMA journal_mode=WAL;
CREATE TABLE IF NOT EXISTS doc(id TEXT PRIMARY KEY, record_id TEXT, truth TEXT, priority INT, payload TEXT);
CREATE TABLE IF NOT EXISTS route(id TEXT PRIMARY KEY, doc TEXT, url TEXT, host TEXT, source TEXT, kind TEXT, version TEXT, allowed INT, state TEXT, retry_at REAL DEFAULT 0, n INT DEFAULT 0);
CREATE INDEX IF NOT EXISTS route_by_doc ON route(doc);
CREATE INDEX IF NOT EXISTS route_by_state ON route(state,host,retry_at);
CREATE TABLE IF NOT EXISTS host(name TEXT PRIMARY KEY, next_at REAL, reason TEXT);
CREATE TABLE IF NOT EXISTS attempt(id TEXT PRIMARY KEY, doc TEXT, url TEXT, at TEXT, code TEXT, elapsed REAL, outcome TEXT, detail TEXT);
CREATE TABLE IF NOT EXISTS run(id TEXT PRIMARY KEY, started TEXT, finished TEXT, first_attempts INT, checked INT, copies INT);
"""
class Queue:
    def __init__(self,root):
        self.root=root; self.p=root/"privado"; self.raw=self.p/"pipeline_raw";self.raw.mkdir(exist_ok=True)
        self.lock=(self.p/"06_operacao.lock").open("a")
        fcntl.flock(self.lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        self.db=sqlite3.connect(self.p/"06_operacao.sqlite");self.db.row_factory=sqlite3.Row;self.db.executescript(SCHEMA)
        if not self.db.execute("PRAGMA user_version").fetchone()[0]:
            # Rebuild the operational attempt mirror from the immutable JSON receipts.
            self.db.execute("DELETE FROM attempt"); self.db.execute("PRAGMA user_version=1"); self.db.commit()
        self.metrics=collections.Counter()
    def ingest(self):
        docs=rows(self.p/"06_fila_documentos.csv")
        cov={x["document_id"]:x["estado_cobertura"] for x in rows(self.p/"06_cobertura_por_documento.csv")}
        assert len(docs)==4610==len({x["document_id"] for x in docs})==len(cov)
        attempts=collections.defaultdict(list); completed=set()
        for f in (self.p/"tentativas").glob("DOC-*.json"):
            receipt=json.loads(f.read_text())
            if receipt.get("data"):completed.add(f.stem)
            for a in receipt["calls"]:
                attempts[a["document_id"]].append(a)
        with self.db:
            self.db.executemany("INSERT OR REPLACE INTO doc VALUES (?,?,?,?,?)",
                [(d["document_id"],d["record_id"],("texto_recuperado_conferido" if d["document_id"] in completed else cov[d["document_id"]]),int(d["classificacao_pos_auditoria"]!="potencialmente_elegivel"),json.dumps(d,ensure_ascii=False)) for d in docs])
            for d,ls in attempts.items():
                for a in ls:
                    self.db.execute("INSERT OR IGNORE INTO attempt VALUES (?,?,?,?,?,?,?,?)",
                        (attempt_id(d,a["url"],a["executado_utc"],a["http_status"],a["resultado"]),d,norm_url(a["url"]),a["executado_utc"],str(a["http_status"]),a.get("duracao_s"),a["resultado"],a["motivo"]))
                    if str(a["http_status"]) in {"429","503"}:
                        try:until=dt.datetime.fromisoformat(a["executado_utc"].replace("Z","+00:00")).timestamp()+3600
                        except ValueError:continue
                        h=urlsplit(a["url_final"]).hostname
                        if h and until>time.time():
                            self.db.execute("INSERT INTO host VALUES(?,?,?) ON CONFLICT(name) DO UPDATE SET next_at=max(next_at,excluded.next_at)",(h,until,str(a["http_status"])))
            q={d["document_id"]:d for d in docs}
            for a in rows(self.p/"06_rotas_texto_integral.csv"):
                d=a["document_id"]; u=norm_url(a["url"]); h=urlsplit(u).hostname or ""; st="pendente"
                prev=attempts[d]
                exact=[x for x in prev if u in (norm_url(x["url"]),norm_url(x["url_final"]))]
                denied=any(str(x["http_status"]) in {"401","403"} and h in {urlsplit(x[k]).hostname for k in ("url","url_final")} for x in prev)
                allowed=bool(eligible_route(u,a["tipo_rota"]) and q[d]["doi"]
                             and not re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",q[d]["title"],re.I))
                existing=self.db.execute("SELECT state,allowed FROM route WHERE id=?",(digest(d+" "+u),)).fetchone()
                if d in completed or q[d]["arquivo"] or cov[d]=="texto_recuperado_conferido":st="copia_existente"
                elif denied:st="restricao_registrada"
                elif existing and (existing[0] in {"aguardar","tentado","recuperado"} or existing[0]=="pendente" and existing[1] and not exact and h not in pmc_oai.NO_DIRECT):continue
                elif exact:st="tentado_anteriormente"
                elif not allowed:st="outra_estrategia"
                self.db.execute("INSERT OR REPLACE INTO route(id,doc,url,host,source,kind,version,allowed,state) VALUES (?,?,?,?,?,?,?,?,?)",
                    (digest(d+" "+u),d,u,h,a["fonte_catalogo"],a["tipo_rota"],a["versao_catalogo"],int(allowed),st))
            self.db.execute("UPDATE route SET allowed=0,state='outra_estrategia' WHERE host IN (?,?) AND kind!=? AND state IN ('pendente','aguardar')", (*sorted(pmc_oai.NO_DIRECT),pmc_oai.KIND))
            # No unbounded replay on session loss: URLs with receipts were reconciled above.
        return self.state()
    def state(self):
        return {"documentos":dict(self.db.execute("SELECT truth,count(*) FROM doc GROUP BY truth")),
                "rotas":dict(self.db.execute("SELECT state,count(*) FROM route GROUP BY state"))}
    def runnable(self):
        now=time.time()
        rr=self.db.execute("""SELECT r.*,d.priority,d.payload FROM route r JOIN doc d ON d.id=r.doc
          LEFT JOIN host h ON h.name=r.host
          WHERE r.allowed=1 AND r.state IN ('pendente','aguardar') AND r.retry_at<=?
          AND coalesce(h.next_at,0)<=? AND d.truth!='texto_recuperado_conferido'
          ORDER BY d.priority,(r.version!='publishedVersion'),r.n,r.id""",(now,now)).fetchall()
        # One at a time per host and per report; await each small concurrent wave.
        selected=[]; h=set(); d=set()
        for x in rr:
            if x["host"] in h or x["doc"] in d:continue
            selected.append(x); h.add(x["host"]);d.add(x["doc"])
        return selected
    def ack(self,r,code,outcome,note,elapsed,retry_after=0,receipt_pre_effected=False):
        f=self.p/"tentativas"/(r["doc"]+".json")
        old=json.loads(f.read_text()) if f.exists() else {"calls":[],"data":None}
        got=bool(old["data"])
        event=next((c for c in reversed(old["calls"]) if c["resultado"]=="recuperado_conferido"),None) if got else None
        same_event=bool(event and self.db.execute("SELECT 1 FROM attempt WHERE id=?",(attempt_id(r["doc"],event["url"],event["executado_utc"],event["http_status"],event["resultado"]),)).fetchone())
        if receipt_pre_effected and not event and old["calls"]:event=old["calls"][-1]
        if not receipt_pre_effected and (not got or not event):
            d=json.loads(r["payload"])
            c=dict(record_id=d["record_id"],document_id=r["doc"],url=r["url"],url_final=r["url"],fonte="Pipeline OA em lote: "+r["source"],executado_utc=utc(),http_status=code,resultado=outcome,motivo=note,duracao_s=round(elapsed,3))
            old["calls"].append(c);save(f,old);event=c
        st="recuperado" if got else ("aguardar" if code in TEMP and r["n"]<1 else "tentado")
        wait=max(retry_after,1800*2**r["n"]) if st=="aguardar" else 0
        with self.db:
            self.db.execute("UPDATE route SET state=?,retry_at=?,n=n+1 WHERE id=?",(st,time.time()+wait,r["id"]))
            if got:
                self.db.execute("UPDATE route SET state='copia_existente' WHERE doc=? AND id!=? AND state IN ('pendente','aguardar')",(r["doc"],r["id"]))
                self.db.execute("UPDATE doc SET truth='texto_recuperado_conferido' WHERE id=?",(r["doc"],))
            if code in {401,403}:self.db.execute("UPDATE route SET state='restricao_registrada' WHERE host=? AND doc=? AND state IN ('pendente','aguardar')",(r["host"],r["doc"]))
            delay=max(retry_after,3600 if code in BLOCK else 1.25)
            self.db.execute("""INSERT INTO host VALUES (?,?,?) ON CONFLICT(name) DO UPDATE SET
                reason=CASE WHEN excluded.next_at>=host.next_at THEN excluded.reason ELSE host.reason END,
                next_at=max(host.next_at,excluded.next_at)""",(r["host"],time.time()+delay,str(code)))
            if event:
                at=event["executado_utc"]; status=event["http_status"]; result=event["resultado"]
                identity=attempt_id(r["doc"],event["url"],at,status,result)
                self.db.execute("INSERT OR REPLACE INTO attempt VALUES (?,?,?,?,?,?,?,?)",(identity,r["doc"],norm_url(event["url"]),at,str(status),round(elapsed,3),result,note))
        self.metrics["checados"]+=1; self.metrics["copias"]+=int(got and not same_event)
    async def validate(self,r,body,cr_sem,timeout):
        d=json.loads(r["payload"]);r0=self.raw/r["id"];pdf=r0.with_suffix(".pdf"); cr=r0.with_suffix(".crossref.json")
        doc_cr=self.raw/(r["doc"]+".crossref.json")
        if not doc_cr.exists():
            async with cr_sem:
                if not doc_cr.exists():
                    cooldown=self.db.execute("SELECT next_at FROM host WHERE name='api.crossref.org'").fetchone()
                    if cooldown and cooldown[0]>time.time():
                        r0.with_suffix(".unverified.pdf").write_bytes(body)
                        return False,"validação Crossref em espera; PDF bruto separado"
                    code,_,raw,ra,_=await asyncio.to_thread(fetch,"https://api.crossref.org/works/"+quote(d["doi"],safe="/"),2*1024*1024,timeout)
                    if code==200 and raw:
                        try:
                            j=json.loads(raw)
                            if j["message"]["DOI"].lower()==d["doi"].lower():save(doc_cr,j)
                        except (ValueError,KeyError,TypeError):pass
                    if code in BLOCK:
                        self.db.execute("INSERT OR REPLACE INTO host VALUES(?,?,?)",("api.crossref.org",time.time()+max(ra,3600),str(code)));self.db.commit()
                    await asyncio.sleep(1.1)
        if not doc_cr.exists():
            # Preserve a successfully acquired PDF for offline identity reconciliation
            # (e.g. a DataCite DOI). It is not a verified copy or a publishable asset.
            quarantined=r0.with_suffix(".unverified.pdf")
            staging=r0.with_suffix(".unverified.staging")
            staging.write_bytes(body)
            staging.replace(quarantined)
            return False,"Crossref indisponível ou identidade não confirmada; PDF bruto separado"
        pdf.write_bytes(body)
        cr.write_bytes(doc_cr.read_bytes())
        h=r["host"]
        uni={"biblio.ugent.be","digibug.ugr.es","iris.unito.it","repositum.tuwien.at"}
        label="biblioteca nacional aberta" if h in {"d-nb.info","pmc.ncbi.nlm.nih.gov"} else "repositório universitário aberto" if (
            h in uni or (h!="repository.isls.org" and not h.startswith(("journal","journals","revista","ojs")) and
                         any(x in h for x in ("repository","digitalcollection","research")))) else "editora"
        page="https://doi.org/"+d["doi"]
        if h=="arxiv.org" and (v:=re.fullmatch(r"/pdf/(\d{4}\.\d{4,5}v[1-9]\d*)",urlsplit(r["url"]).path)):
            label="depósito público do autor"
            page="https://arxiv.org/abs/"+v[1]
        def run():
            return subprocess.run(["python","registrar_pdf_dirigido.py",d["document_id"],str(pdf),str(cr),r["url"],page,label],cwd=self.root,capture_output=True,text=True,timeout=20)
        try: res=await asyncio.to_thread(run)
        except subprocess.TimeoutExpired:return False,"tempo de validação excedido"
        if res.returncode!=0:return False,"PDF recebido; identidade, referências ou versão a conferir"
        return True,"PDF completo com identidade, DOI e SHA-256 verificados; licença checada separadamente"
    async def one_xml(self,r,timeout):
        assert pmc_oai.valid_url(r["url"]) and pmc_oai.eligible_now()
        code,note,body,delay,elapsed=await asyncio.to_thread(fetch,r["url"],4_500_000,timeout,"application/xml")
        ok=False
        d=json.loads(r["payload"])
        if code==200 and body:
            info,note=pmc_oai.validate(body,d,re.search(r'%3A(\d+)&',r["url"])[1])
            if info:
                dest=self.p/"06_fulltext"/(r["doc"]+".xml")
                tmp=dest.with_suffix(".staging")
                tmp.write_bytes(body); tmp.replace(dest)
                info["arquivo"]=dest.name
                receipt=self.p/"tentativas"/(r["doc"]+".json")
                old=json.loads(receipt.read_text()) if receipt.exists() else {"calls":[],"data":None}
                note="OAI-PMH oficial: corpo, DOI, PMCID, título, autoria, ano e licença conferidos"
                old["calls"].append(dict(record_id=d["record_id"],document_id=r["doc"],url=r["url"],
                    url_final=r["url"],fonte="PMC OAI-PMH oficial",executado_utc=utc(),http_status=code,
                    resultado="recuperado_conferido",motivo=note,duracao_s=round(elapsed,3)))
                old["data"]=info; save(receipt,old); ok=True
            elif note == "identidade exige conferência de título, autoria ou ano":
                # Keep bounded, acquired bytes only in private quarantine for offline reconciliation.
                scratch = (self.raw/r["id"]).with_suffix(".pmc-candidato")
                staging = scratch.with_suffix(".staging")
                staging.write_bytes(body); staging.replace(scratch)
        self.ack(r,code,"recuperado_conferido" if ok else "tentativa_sem_validacao",note,elapsed,delay)
    def write_receipt(self,r,code,note,elapsed,data=None,url=None):
        d=json.loads(r["payload"]); addr=url or r["url"]
        f=self.p/"tentativas"/(r["doc"]+".json")
        old=json.loads(f.read_text()) if f.exists() else {"calls":[],"data":None}
        old["calls"].append(dict(record_id=d["record_id"],document_id=r["doc"],url=addr,url_final=addr,
            fonte=r["source"],executado_utc=utc(),http_status=code,
            resultado="recuperado_conferido" if data else "tentativa_sem_validacao",
            motivo=note,duracao_s=round(elapsed,3)))
        if data:old["data"]=data
        save(f,old)
    async def one_zenodo(self,r,timeout):
        d=json.loads(r["payload"])
        assert r["url"]==zenodo_publico.record_url(d["doi"])
        meta_path=(self.raw/r["id"]).with_suffix(".zenodo.json")
        if meta_path.exists():
            meta=json.loads(meta_path.read_text())
        else:
            code,note,body,delay,elapsed=await asyncio.to_thread(fetch,r["url"],2_000_000,timeout,"application/json")
            meta=None
            if code==200 and body:
                try:meta=zenodo_publico.verify_record(json.loads(body),d)
                except (TypeError,ValueError,KeyError,AttributeError):pass
            if not meta:
                self.ack(r,code,"tentativa_sem_validacao",note or "depósito sem PDF único e aberto vinculado ao relato",elapsed,delay)
                return
            self.write_receipt(r,code,"metadados do depósito e licença verificados; PDF ainda não validado",elapsed)
            save(meta_path,meta)
            await asyncio.sleep(1.25)
        addr=meta["url"]
        if urlsplit(addr).hostname!=zenodo_publico.HOST:raise ValueError("invalid repository host")
        code,note,body,delay,elapsed=await asyncio.to_thread(fetch,addr,zenodo_publico.MAX,timeout,"application/pdf")
        info=None
        if code==200 and body and zenodo_publico.pdf_checksum(body,meta):
            try:
                result=await asyncio.to_thread(subprocess.run,["pdftotext","-layout","-","-"],input=body,capture_output=True,check=True,timeout=8)
                text=result.stdout.decode("utf-8","replace")
                page=pmc_oai.norm(text.split("\f")[0][:7000])
                if (pmc_oai.norm(meta["titulo_conferido"]) in page
                    and set(pmc_oai.norm(meta["autor_conferido"]).split()).intersection(page.split())
                    and len(text.split())>=600):
                    dest=self.p/"06_fulltext"/(r["doc"]+".pdf")
                    tmp=dest.with_suffix(".zenodo-staging")
                    tmp.write_bytes(body);tmp.replace(dest)
                    info={k:v for k,v in meta.items() if k not in {"url","bytes","checksum"}}
                    info.update(arquivo=dest.name,sha256=hashlib.sha256(body).hexdigest(),palavras_corpo=len(text.split()))
            except (ValueError,subprocess.SubprocessError):pass
        happened=note or ("PDF integral e checksum do depósito conferidos" if info else "PDF não confirmou identidade, integridade ou conteúdo")
        self.write_receipt(r,code,happened,elapsed,info,addr)
        self.ack(r,code,"recuperado_conferido" if info else "tentativa_sem_validacao",happened,elapsed,delay,receipt_pre_effected=True)
    async def one_html(self,r,timeout):
        assert html_oa.allowed(r["url"])
        code,note,body,delay,elapsed=await asyncio.to_thread(fetch,r["url"],html_oa.MAX,timeout,"text/html,application/xhtml+xml")
        if code==202:
            note="HTTP 202 sem confirmação de artigo; aguardar fonte, sem seguir intersticial"
            delay=max(delay,1800)
        info=None
        if code==200 and body:
            doc=json.loads(r["payload"])
            info,note=await asyncio.to_thread(html_oa.verify,body,doc,r["url"])
            # A real public article with its expected DOI can later be reconciled offline.
            # Do not retain pages that could be logins, interstitials or unrelated documents.
            if not info and html_oa.intech_html.public_candidate(body,doc,r["url"]):
                digest_raw=hashlib.sha256(body).hexdigest()
                raw=self.p/"pipeline_raw"/(digest_raw+".intech-candidato")
                temp=raw.with_suffix(".intech-writing")
                temp.write_bytes(body);temp.replace(raw)
                note=note+" Candidato HTML preservado para verificação offline; SHA-256 "+digest_raw+"."
        if info:
            dest=self.p/"06_fulltext"/(r["doc"]+".html")
            tmp=dest.with_suffix(".html-staging")
            tmp.write_bytes(body);tmp.replace(dest)
            info.update(arquivo=dest.name,sha256=hashlib.sha256(body).hexdigest())
            note="HTML editorial integral, DOI, título, autoria, ano e licença confirmados"
            self.write_receipt(r,code,note,elapsed,info)
        self.ack(r,code,"recuperado_conferido" if info else "tentativa_sem_validacao",note,elapsed,delay)
    async def one(self,r,cr_sem,timeout):
        if r["kind"]==html_oa.KIND:
            return await self.one_html(r,timeout)
        if r["kind"]==zenodo_publico.KIND:
            return await self.one_zenodo(r,timeout)
        if r["kind"]==pmc_oai.KIND:
            return await self.one_xml(r,timeout)
        code,note,b,ra,dur=await asyncio.to_thread(fetch,r["url"],MAX_FILE,timeout)
        if code==200 and b and b.startswith(b"%PDF-") and b"%%EOF" in b[-4096:]:
            check=self.db.execute("SELECT next_at FROM host WHERE name='api.crossref.org'").fetchone()
            if check and check[0]>time.time() and not (self.raw/(r["doc"]+".crossref.json")).exists():
                # Preserve complete bytes privately for later verification; never count them as obtained.
                (self.raw/r["id"]).with_suffix(".unverified.pdf").write_bytes(b)
                # This host served the PDF. Crossref's cooldown must not become a fictitious
                # publisher-side HTTP 503, trigger a new publisher download or pause this domain.
                self.ack(r,code,"tentativa_sem_validacao","HTTP 200 editorial; PDF bruto separado para validação offline enquanto Crossref aguarda",dur)
                return
            ok,note=await self.validate(r,b,cr_sem,timeout)
            self.ack(r,code,"recuperado_conferido" if ok else "tentativa_sem_validacao",note,dur,ra)
        else:
            if code==200 and not note:note="resposta não é PDF íntegro (HTML, barreira de acesso ou texto parcial)"
            self.ack(r,code,"tentativa_sem_validacao",note,dur,ra)
    async def cycle(self,workers,seconds,timeout):
        started=utc();tick=time.monotonic(); cr=asyncio.Semaphore(1)
        while time.monotonic()-tick < seconds:
            r=self.runnable()[:workers]
            if not r:break
            await asyncio.gather(*(self.one(x,cr,timeout) for x in r))
        self.db.execute("INSERT INTO run VALUES(?,?,?,?,?,?)",(digest(started),started,utc(),self.metrics["checados"],self.metrics["checados"],self.metrics["copias"]));self.db.commit()
        return dict(self.metrics,segundos=round(time.monotonic()-tick,1),inicio_utc=started,checkpoint=self.state())
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--raiz",type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1]);p.add_argument("--workers",type=int,default=8);p.add_argument("--segundos",type=int,default=300);p.add_argument("--timeout",type=int,default=18);p.add_argument("--somente-inventario",action="store_true");a=p.parse_args()
    q=Queue(a.raiz.resolve());print(json.dumps(q.ingest(),ensure_ascii=False),flush=True)
    if not a.somente_inventario:print(json.dumps(asyncio.run(q.cycle(max(1,min(a.workers,12)),max(1,a.segundos),max(1,a.timeout))),ensure_ascii=False),flush=True)
if __name__=="__main__":main()
