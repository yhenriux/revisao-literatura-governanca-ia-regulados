"""Consulta DOI por identificador, designada para rodar após a coleta reconciliada."""
import argparse,json,sys,time,hashlib,urllib.request,urllib.parse,urllib.error
from datetime import datetime,timezone
from pathlib import Path
from reconciliar import ingest,outjson,sha
from preparar_fila import doi

CROSSREF="https://api.crossref.org/works/"
DATACITE="https://api.datacite.org/dois/"
def get(url):
    req=urllib.request.Request(url,headers={"User-Agent":"CGCF bibliographic identity verification","Accept":"application/json"})
    with urllib.request.urlopen(req,timeout=15) as f:
        return f.read()

def check_one(key, rawdir, fetch=get, pace=0.4):
    attempts=[]
    for name,host in (("Crossref",CROSSREF),("DataCite",DATACITE)):
        if pace:time.sleep(pace)
        url=host+urllib.parse.quote(key,safe="/")
        trace=dict(provider=name,url=url,utc=datetime.now(timezone.utc).isoformat())
        try:
            raw=fetch(url)
            j=json.loads(raw)
            a=j.get("message",{}) if name=="Crossref" else j.get("data",{}).get("attributes",{})
            titles=a.get("title",[]) if name=="Crossref" else [x.get("title","") for x in a.get("titles",[])]
            title=titles[0] if titles else ""
            received=doi(a.get("DOI") or a.get("doi"))
            if received!=key:
                trace["error"]="identificador retornado não corresponde"
                attempts.append(trace);continue
            filename=sha(key.encode())[:24]+"_"+name.lower()+".json"
            (rawdir/filename).write_bytes(raw)
            trace.update(raw_file=filename,sha256=sha(raw),http=200)
            attempts.append(trace)
            return dict(status="resolvido",provider=name,title=title,url=url,attempts=attempts)
        except urllib.error.HTTPError as e:
            trace["http"]=e.code
            retry=e.headers.get("Retry-After","") if e.headers else ""
            if e.code==429:
                delay=int(retry) if retry.isdigit() else 30
                attempts.append(trace)
                if delay>120:
                    return dict(status="limite temporário da API",title="",url=url,attempts=attempts,shutdown=True)
                time.sleep(delay)
                return dict(status="limite temporário da API",title="",url=url,attempts=attempts)
        except (urllib.error.URLError,TimeoutError,ValueError) as e:
            trace["error"]=str(e)
        attempts.append(trace)
    status="não localizado em Crossref/DataCite" if all(x.get("http")==404 for x in attempts) else "falha ou metadados inconclusivos"
    return dict(status=status,title="",url="",attempts=attempts)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--entrada",type=Path,required=True);p.add_argument("--saida",type=Path,required=True)
    p.add_argument("--citacoes",type=Path);p.add_argument("--teste",action="store_true");p.add_argument("--max-dois",type=int,default=0)
    a=p.parse_args()
    test,rows,*_=ingest(a.entrada,a.teste,a.citacoes)
    if a.max_dois and not test:
        p.error("--max-dois só é aceito em teste.")
    keys=sorted({doi(r.get("doi")) for r in rows}-{""})
    if a.max_dois:
        keys=keys[:a.max_dois]
    a.saida.mkdir(parents=True,exist_ok=True)
    rawdir=a.saida/"respostas_doi";rawdir.mkdir(exist_ok=True)
    path=a.saida/"doi_verificados.json"; marker=a.saida/"modo.json"
    current={"modo":"piloto" if test else "formal","identificadores":keys}
    if marker.exists() and json.loads(marker.read_text())!=current:
        raise ValueError("Dossiê DOI anterior não corresponde ao mesmo modo/conjunto. Use nova pasta.")
    outjson(marker,current)
    known=json.loads(path.read_text()) if path.exists() else {}
    for k in keys:
        if k in known and known[k]["status"] in {"resolvido","não localizado em Crossref/DataCite"}:
            continue
        known[k]=check_one(k,rawdir)
        tmp=a.saida/"doi_verificados.tmp";outjson(tmp,known);tmp.replace(path)
        if known[k].get("shutdown"):
            print("Limite temporário comunicado pela API; trabalho salvo para retomada.")
            break
    if not path.exists():
        outjson(path,known)
    print(json.dumps({"mode":current["modo"],"doi_encontrados_na_base":len(keys),"consultados":len(known),"estados":dict(__import__("collections").Counter(x["status"] for x in known.values()))},ensure_ascii=False))
if __name__=="__main__":
    main()
