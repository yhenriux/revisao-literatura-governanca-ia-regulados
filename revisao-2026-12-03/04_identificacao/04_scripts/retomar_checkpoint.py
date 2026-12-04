"""Retomada operacional por recibo de página. Não altera as buscas congeladas."""
import argparse,datetime as dt,fcntl,hashlib,http.client,json,os,sys,time
from openalex_autorizacao import openalex_bearer,verify_free_budget
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import urlsplit

def now():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def digest(b):
    return hashlib.sha256(b).hexdigest()

def write(path,b):
    temp=path.with_name(path.name+".tmp")
    with temp.open("wb") as f:
        f.write(b);f.flush();os.fsync(f.fileno())
    temp.replace(path)

def jsonwrite(p,j):
    write(p,(json.dumps(j,ensure_ascii=False,indent=2)+"\n").encode())

def read(p):
    return json.loads(p.read_text())

def receipt_safe(url):
    q=urlsplit(url)
    if q.scheme!="https" or q.netloc not in {
        "api.openalex.org","www.ebi.ac.uk","eutils.ncbi.nlm.nih.gov","doaj.org"
    } or any(x in q.query.lower() for x in ("api_key=","apikey=","access_token=")):
        raise ValueError("URL de recibo fora das bases públicas ou com credenciais.")

class Cache:
    def __init__(self,p):
        self.p=p
        p.mkdir(parents=True,exist_ok=True)
    def keys(self,url):
        receipt_safe(url)
        k=digest(url.encode())
        return self.p/(k+".bin"),self.p/(k+".json")
    def put(self,url,b,at):
        data,log=self.keys(url)
        rec={"url":url,"utc":at,"sha256":digest(b)}
        write(data,b);jsonwrite(log,rec)
        return rec
    def get(self,url):
        data,log=self.keys(url)
        if not log.is_file() or not data.is_file():
            return None
        rec=read(log); b=data.read_bytes()
        if rec["url"]!=url or rec["sha256"]!=digest(b):
            raise RuntimeError("Hash ou URL de recibo não confere.")
        age=dt.datetime.now(dt.timezone.utc)-dt.datetime.fromisoformat(rec["utc"])
        if age>dt.timedelta(hours=8):
            raise RuntimeError("Recibo com mais de oito horas; preservar e reiniciar a rota.")
        return rec,b
    def verify_pages(self, source):
        from coletar import split_page
        seen=set(); baseline=None
        for f in sorted(self.p.glob("*.json")):
            r=read(f);url=r.get("url","")
            if "efetch.fcgi" in url:
                continue
            rec=self.get(url)
            if rec is None:
                continue
            expected,rows,_=split_page(source,json.loads(rec[1]))
            if baseline is not None and expected!=baseline:
                raise RuntimeError("Total do índice mudou entre recibos.")
            baseline=expected
            for x in rows:
                i=x if source=="PubMed" else (x["source"]+":"+x["id"] if source=="Europe PMC" else x["id"])
                if i in seen:
                    raise RuntimeError("Identificador repetido nos recibos de páginas: "+i)
                seen.add(i)
    def import_manifest(self,d):
        m=d/"manifesto.json"
        if not m.is_file():
            return
        for r in read(m).get("requests",[]):
            if not {"arquivo","sha256","url","utc"}.issubset(r):
                continue
            p=Path(r["arquivo"])
            if p.name!=r["arquivo"]:
                raise ValueError("Recibo antigo sem nome local válido.")
            b=(d/p).read_bytes()
            if digest(b)!=r["sha256"]:
                raise RuntimeError("Hash de arquivo anterior não confere.")
            if self.get(r["url"]) is None:
                self.put(r["url"],b,r["utc"])

def complete(d):
    try:
        m=read(d/"manifesto.json")
        return m["complete"] is True and m["retrieved"]==m["expected"] and not m.get("error")
    except (OSError,ValueError,KeyError):
        return False

def orchestrate(root):
    import importlib
    sys.path.insert(0,str(root/"snapshot/03_coleta"))
    c=importlib.import_module("coletar")
    run=root/"busca_formal"; manifest=run/"execucao.json"
    state=read(manifest)
    proof=state.get("protocol") or {}
    if state["mode"]!="formal" or digest(c.route_config().read_bytes())!=proof.get("sha256_strings"):
        raise RuntimeError("A execução não corresponde ao protocolo público já conferido.")
    routes=c.pin()
    if set(state["routes"])!={v[0] for v in routes}:
        raise RuntimeError("Rotas diferentes das congeladas.")
    stamp=dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    vault=root/"checkpoint_paginas"/proof["commit"]
    stage=root/"reprocessamento"/stamp
    archive=root/"arquivadas_parciais"/stamp
    stage.mkdir(parents=True);archive.mkdir(parents=True)
    from threading import local
    tls=local()
    key_path=root/".credenciais"/"openalex.key"
    paid_guard=None
    key_calls=0
    def fetch_checkpoint(fetch,url,output,log):
        nonlocal paid_guard,key_calls
        try:
            rec=tls.cache.get(url)
            if rec:
                trace,b=rec
            else:
                for i in range(3):
                    try:
                        at=now()
                        kfile=root/".credenciais"/"openalex.key"
                        if urlsplit(url).netloc=="api.openalex.org" and kfile.is_file():
                            if paid_guard is None:
                                paid_guard=verify_free_budget(kfile)
                            if key_calls>=75:
                                raise RuntimeError("Limite conservador de chamadas com a cota gratuita atingido; reavaliar.")
                            key_calls+=1
                            b=openalex_bearer(url,kfile)
                        else:
                            b=fetch(url)
                        break
                    except (http.client.RemoteDisconnected,ConnectionResetError,TimeoutError):
                        if i==2:raise
                        time.sleep(4*(i+1))
                trace=tls.cache.put(url,b,at)
            write(output,b)
            log.append(dict(trace,arquivo=output.name))
            print(now(),tls.route,output.name,"recibo reaproveitado" if rec else "recibo salvo",flush=True)
            return b
        except Exception as e:
            log.append({"url":url,"utc":now(),"erro":str(e)})
            raise
    c.fetch_file=fetch_checkpoint
    def group(g):
        out={}
        for k,s,url in g:
            prior=run/k
            if complete(prior):continue
            tls.route=k
            tls.cache=Cache(vault/k)
            try:
                skip= vault/(k+".nao_usar_tentativa_original.json")
                try:
                    if not skip.exists():
                        tls.cache.import_manifest(prior)
                    tls.cache.verify_pages(s)
                except (RuntimeError,ValueError) as problem:
                    saved=archive/(k+"_recibos_nao_conciliados")
                    tls.cache.p.rename(saved)
                    jsonwrite(skip,{"utc":now(),"motivo":str(problem),"preservado":str(saved.relative_to(root))})
                    tls.cache=Cache(vault/k)
                    print(now(),k,"tentativa incompatível isolada; prosseguir com a consulta literal limpa",flush=True)
                c.collect(k,s,url,stage/k,pace=1.5)
                if not complete(stage/k):raise RuntimeError("Rota não reconciliada.")
                if prior.exists():prior.rename(archive/k)
                (stage/k).rename(prior)
                out[k]="rota reconciliada"
            except Exception as e:
                out[k]=str(e)
                print(now(),k,"PAUSA",str(e),flush=True)
            time.sleep(2)
        return out
    grouped=[[v for v in routes if v[1]==key and not complete(run/v[0])] for key in sorted({v[1] for v in routes})]
    with ThreadPoolExecutor(max_workers=4) as pool:
        outcomes={k:v for d in pool.map(group,[g for g in grouped if g]) for k,v in d.items()}
    current={k:read(run/k/"manifesto.json")["retrieved"] for k,s,u in routes if complete(run/k)}
    state.update(finished=now(),failures={k:v for k,v in outcomes.items() if k not in current},
                 rotas_conciliadas=current,retomada_por_recibo={"utc":now(),"tentativa":stamp,"resultados":outcomes})
    jsonwrite(manifest,state)
    print("Rotas reconciliadas:",len(current),flush=True)
    return len(current)==len(routes)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--workspace",type=Path,required=True);a=p.parse_args()
    root=a.workspace.resolve()
    with (root/"recuperacao.lock").open("a") as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        sys.exit(0 if orchestrate(root) else 1)

