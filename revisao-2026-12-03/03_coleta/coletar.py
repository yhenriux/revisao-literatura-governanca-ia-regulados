"""Baixa ocorrências da estratégia fixada. Piloto e formal têm saídas separadas."""
import argparse
import csv
import datetime as dt
import hashlib
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PUBLIC_ROOT = "https://raw.githubusercontent.com/yhenriux/revisao-literatura-governanca-ia-regulados"
SNAPSHOT_FILES = ("03_coleta/03_strings_busca.json","02_protocolo/02_protocolo_rsl.md","02_protocolo/03_estrategia_busca.md","02_protocolo/02_registro_alteracoes.csv","03_coleta/coletar.py")
ROUTES = {"OpenAlex":"openalex", "PubMed":"pubmed", "Europe PMC":"europe_pmc", "DOAJ":"doaj"}

def route_config():
    return Path(__file__).with_name("03_strings_busca.json")

def pin():
    config = json.loads(route_config().read_text(encoding="utf-8"))
    return [(x["id"], x["fonte"], x["url_literal_exploratoria"]) for x in config["rotas"]]

def utc():
    return dt.datetime.now(dt.timezone.utc).isoformat()

def raw(url, attempts=3):
    for i in range(attempts):
        try:
            req = urllib.request.Request(url, headers={"User-Agent":"CGCF systematic review reproducible metadata collection","Accept":"application/json"})
            with urllib.request.urlopen(req, timeout=30) as response:
                return response.read()
        except urllib.error.HTTPError as e:
            if e.code not in {429,500,502,503,504} or i+1 == attempts:
                raise
            v = e.headers.get("Retry-After","")
            if v.isdigit() and int(v) > 120:
                raise
            time.sleep(max(int(v) if v.isdigit() else 0, 5 * (i+1)))
        except (TimeoutError, urllib.error.URLError):
            if i+1 == attempts:
                raise
            time.sleep(3 * (i+1))

def validate_git_snapshot(commit, fetch=raw, project=ROOT):
    """Valida artefatos do protocolo no commit público antes de consultar as bases."""
    if not re.fullmatch(r"[0-9a-f]{40}",commit or ""):
        raise RuntimeError("A coleta formal exige o SHA completo do commit público do protocolo.")
    evidence={}
    for rel in SNAPSHOT_FILES:
        local=(project/rel).read_bytes()
        url=f"{PUBLIC_ROOT}/{commit}/revisao-2026-12-03/{rel}"
        if fetch(url)!=local:
            raise RuntimeError("Artefato local diferente do commit público: "+rel)
        evidence[rel]={"url":url,"sha256":hashlib.sha256(local).hexdigest()}
    return dict(commit=commit,verified_at_utc=utc(),artifacts=evidence,
                sha256_strings=evidence[SNAPSHOT_FILES[0]]["sha256"],
                osf_not_required_at_collection_start=True)

def page(url, source, step, cursor=None, size=None):
    parts = urllib.parse.urlsplit(url)
    p = dict(urllib.parse.parse_qsl(parts.query, keep_blank_values=True))
    if source == "OpenAlex":
        p.update(per_page=size or 100, page=step+1)
        p.pop("cursor",None)
    elif source == "PubMed":
        p.update(retmax=size or 200, retstart=step*(size or 200))
    elif source == "Europe PMC":
        p.update(pageSize=size or 100, cursorMark=cursor or "*", resultType="core")
    elif source == "DOAJ":
        p.update(page=step+1, pageSize=size or 100)
    else:
        raise ValueError(source)
    return urllib.parse.urlunsplit(parts._replace(query=urllib.parse.urlencode(p)))

def split_page(source, j):
    if source == "OpenAlex":
        return j["meta"]["count"], j["results"], None
    if source == "PubMed":
        z=j["esearchresult"]
        if z.get("errorlist") or z.get("warninglist"):
            raise ValueError("PubMed reportou erro/aviso de interpretação: " + str(z.get("errorlist") or z.get("warninglist")))
        return int(z["count"]), z["idlist"], None
    if source == "Europe PMC":
        return j["hitCount"], j["resultList"]["result"], j.get("nextCursorMark")
    if source == "DOAJ":
        return j["total"], j["results"], None
    raise ValueError(source)

def save_json(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n", encoding="utf-8")

def fetch_file(fetch, url, output, log):
    fetched_at = utc()
    try:
        b = fetch(url)
    except Exception as e:
        log.append({"url":url,"utc":fetched_at,"erro":str(e)})
        raise
    output.write_bytes(b)
    log.append({"url":url,"utc":fetched_at,"arquivo":output.name,"sha256":hashlib.sha256(b).hexdigest()})
    return b

def abstract_oa(x):
    inv=x.get("abstract_inverted_index") or {}
    return " ".join(t for _,t in sorted((n,t) for t,pos in inv.items() for n in pos))

def get_pubmed(ids, directory, fetch, log, step):
    # Summaries and EFetch XML from the official API, never scrape the website.
    if not ids:
        return {}
    from xml.etree import ElementTree as ET
    uri = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?"
    url=uri+urllib.parse.urlencode({"db":"pubmed","id":",".join(ids),"retmode":"xml"})
    tree=ET.fromstring(fetch_file(fetch,url,directory / f"metadados_{step:05d}.xml",log))
    out={}
    def txt(e):
        return "".join(e.itertext()).strip() if e is not None else ""
    for a in tree:
        cite=a.find("MedlineCitation") if a.tag=="PubmedArticle" else a.find("BookDocument")
        if cite is None:
            continue
        pmid=txt(cite.find("PMID"))
        art=cite.find("Article")
        if art is None:
            art=cite
        doi=next((txt(e) for e in a.findall(".//ArticleId") if e.get("IdType")=="doi"),"")
        names=[txt(n.find("CollectiveName")) or " ".join(v for v in [txt(n.find("ForeName")),txt(n.find("LastName"))] if v) for n in art.findall(".//AuthorList/Author")]
        year=next((m.group() for e in art.findall(".//PubDate") if (m:=re.search(r"\b\d{4}\b",txt(e)))),"")
        abst=" ".join(("[" + e.get("Label") + "] " if e.get("Label") else "")+txt(e) for e in art.findall(".//Abstract/AbstractText"))
        out[pmid]={"journal":txt(art.find("Journal/Title")) or txt(art.find("BookTitle")),"keywords":"; ".join(txt(k) for k in cite.findall(".//KeywordList/Keyword")),"doi":doi,"pmid":pmid,"title":txt(art.find("ArticleTitle")),"authors":"; ".join(names),"year":year,"abstract":abst,"url":f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/","publication_type":"; ".join(txt(e) for e in art.findall(".//PublicationType"))}
    if set(ids)!=set(out):
        raise RuntimeError("Metadados PubMed não reconciliados com ESearch.")
    return out

def normalize(source, x, pm):
    if source=="PubMed":
        return x, pm[x]
    if source=="Europe PMC":
        key=x["source"]+":"+x["id"]
        return key,dict(journal=(((x.get("journalInfo") or {}).get("journal") or {}).get("title") or x.get("journalTitle")),keywords="; ".join((x.get("keywordList") or {}).get("keyword",[])),doi=x.get("doi"),pmid=x.get("pmid"),title=x.get("title"),abstract=x.get("abstractText"),year=x.get("pubYear"),authors=x.get("authorString"),url=f"https://europepmc.org/article/{x['source']}/{x['id']}",publication_type=x.get("pubType"))
    if source=="OpenAlex":
        p=x.get("primary_location") or {}
        pmid=((x.get("ids") or {}).get("pmid") or "").rstrip("/").split("/")[-1]
        return x["id"],dict(journal=(p.get("source") or {}).get("display_name"),keywords="; ".join(y.get("display_name","") for y in (x.get("keywords") or [])),doi=x.get("doi"),pmid=pmid,title=x.get("title"),abstract=abstract_oa(x),year=x.get("publication_year"),authors="; ".join(y.get("author",{}).get("display_name","") for y in (x.get("authorships") or [])),publication_type=x.get("type"),url=p.get("landing_page_url") or x.get("doi") or x["id"])
    d=x.get("bibjson") or {}
    doi=next((e.get("id") for e in d.get("identifier",[]) if e.get("type")=="doi"), None)
    link=next((e.get("url") for e in d.get("link",[]) if e.get("url")), None)
    return x["id"],dict(journal=(d.get("journal") or {}).get("title"),keywords="; ".join(d.get("keywords") or []),doi=doi,pmid="",title=d.get("title"),abstract=d.get("abstract"),year=d.get("year"),authors="; ".join(e.get("name","") for e in d.get("author",[])),publication_type="DOAJ article",url=link or f"https://doaj.org/article/{x['id']}")

FIELDS=["occurrence_id","route","source","source_id","page","source_order","doi","pmid","title","abstract","year","authors","publication_type","url","journal","keywords","search_date"]

def collect(route, source, frozen, directory, cap=None, fetch=raw, pace=1.0, size=None):
    directory.mkdir()
    log=[]; expected=None; seen=set(); result=[]; cursor=None; completed=False; notes=None
    try:
        for step in range(cap if cap is not None else 10000):
            url=page(frozen,source,step,cursor,size)
            data=json.loads(fetch_file(fetch,url,directory/f"pagina_{step:05d}.json",log))
            page_received_at=log[-1]["utc"]
            total, xs, nxt=split_page(source,data)
            if expected is None:
                expected=total
            elif expected != total:
                raise RuntimeError("Total reportado mudou entre páginas; reconciliar antes da triagem.")
            if cap is None and total>10000 and source in {"PubMed","OpenAlex"}:
                raise RuntimeError("Rota acima do limite de 10.000; particionar sem sobreposição antes da coleta completa.")
            pm=get_pubmed(xs,directory,fetch,log,step) if source=="PubMed" else {}
            for x in xs:
                k,row=normalize(source,x,pm)
                if k in seen:
                    raise RuntimeError(f"Identificador repetido entre páginas da mesma rota: {k}")
                seen.add(k)
                result.append(dict(row,occurrence_id=f"{route}:{len(result)+1:07d}",route=route,source=source,source_id=k,page=step+1,source_order=len(result)+1,search_date=page_received_at))
            if len(result)==expected:
                completed=True
                break
            if len(result)>expected or not xs:
                raise RuntimeError("Paginação não cobre o total reportado.")
            if source=="Europe PMC" and (not nxt or nxt==cursor):
                raise RuntimeError("Cursor ausente ou repetido antes do total.")
            cursor=nxt
            time.sleep(pace)
        if not completed and cap is None:
            raise RuntimeError("Coleta interrompida antes de reconciliar todos os IDs.")
    except Exception as e:
        notes=str(e)
        raise
    finally:
        save_json(directory/"manifesto.json",dict(route=route,source=source,expected=expected,retrieved=len(result),complete=completed,pilot=cap is not None,error=notes,requests=log))
        with (directory/"ocorrencias.csv").open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,FIELDS);w.writeheader();w.writerows(result)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("mode",choices=("piloto","formal"))
    ap.add_argument("--out",required=True,type=Path)
    ap.add_argument("--pages",type=int,default=2)
    ap.add_argument("--protocolo-commit")
    args=ap.parse_args()
    if args.mode=="piloto" and not 1<=args.pages<=3:
        ap.error("Piloto admite uma a três páginas por rota.")
    snapshot=validate_git_snapshot(args.protocolo_commit) if args.mode=="formal" else None
    args.out.mkdir(parents=True,exist_ok=False)
    routes=pin()
    run=dict(mode=args.mode,protocol=snapshot,started=utc(),routes=[p[0] for p in routes])
    save_json(args.out/"execucao.json",run)
    from concurrent.futures import ThreadPoolExecutor
    grouped={s:[r for r in routes if r[1]==s] for _,s,_ in routes}
    def retrieve(group):
        errors={}
        for key,source,url in group:
            try:
                collect(key,source,url,args.out/key,cap=(args.pages if args.mode=="piloto" else None), size=(3 if args.mode=="piloto" else None))
            except (RuntimeError, ValueError, KeyError, urllib.error.URLError, TimeoutError) as e:
                errors[key]=str(e)
            time.sleep(1.5)
        return errors
    failures={}
    with ThreadPoolExecutor(max_workers=4) as pool:
        for e in pool.map(retrieve,grouped.values()):
            failures.update(e)
    save_json(args.out/"execucao.json",dict(run,finished=utc(),failures=failures))
    if failures:
        ap.exit(1, f"Rotas com erro, preservadas no manifesto: {list(failures)}\n")

if __name__=="__main__":
    main()
