"""Consolida identidades fortes, preserva ocorrências e prepara revisão humana."""
import argparse
import csv
import json
import re
import unicodedata
import urllib.parse
from collections import defaultdict
from itertools import combinations
from pathlib import Path
from coletar import pin, save_json

def doi(s):
    s=urllib.parse.unquote((s or "").strip()).lower()
    s=re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", s)
    return s if re.fullmatch(r"10\.\d{4,9}/\S+",s) else ""

def pmid(s):
    s=(s or "").strip()
    return s if s.isdigit() else ""

def fold(s):
    s=unicodedata.normalize("NFKD",s or "").casefold()
    return " ".join(re.findall(r"[^\W_]+","".join(c for c in s if not unicodedata.combining(c))))

def safe(s):
    return "'"+s if isinstance(s,str) and s.lstrip()[:1] in {"=","+", "-", "@", "\t","\r"} else s

def consolidate(rows):
    rows=sorted(rows,key=lambda x:x["occurrence_id"])
    keys=[x["occurrence_id"] for x in rows]
    if len(set(keys))!=len(keys):
        raise ValueError("IDs de ocorrência repetidos.")
    di=[doi(r.get("doi")) for r in rows]; pi=[pmid(r.get("pmid")) for r in rows]
    root=list(range(len(rows))); dset=[{x} if x else set() for x in di]; pset=[{x} if x else set() for x in pi]
    conflicts=[]
    def find(i):
        while root[i]!=i:
            root[i]=root[root[i]];i=root[i]
        return i
    def union(a,b,k):
        a,b=find(a),find(b)
        if a==b:
            return
        dd,pp=dset[a]|dset[b],pset[a]|pset[b]
        if len(dd)>1 or len(pp)>1:
            conflicts.append((a,b,"conflito entre identificadores ("+k+")"))
            return
        i,j=sorted((a,b));root[j]=i;dset[i]=dd;pset[i]=pp
    for seq,k in ((di,"DOI"),(pi,"PMID")):
        groups=defaultdict(list)
        for i,x in enumerate(seq):
            if x:
                groups[x].append(i)
        for group in groups.values():
            for i,j in zip(group,group[1:]):
                union(i,j,k)
    by=defaultdict(list)
    for i in range(len(rows)):
        by[find(i)].append(i)
    ids={k:f"REL-{i+1:06d}" for i,k in enumerate(by)}
    reports=[]; links=[]; look=defaultdict(set)
    for k, members in by.items():
        record=dict(report_id=ids[k],doi=next(iter(dset[k]),""),pmid=next(iter(pset[k]),""))
        vals=[rows[i] for i in members]
        # Keep the richest bibliographic fields without hiding the original in occurrences.
        for field in ("title","authors","abstract","url"):
            record[field]=max((r.get(field) or "" for r in vals),key=len)
        record["year"]=next((r.get("year") for r in vals if r.get("year")),"")
        record["publication_types"]=" | ".join(sorted({r["publication_type"] for r in vals if r.get("publication_type")}))
        record["sources"]=" | ".join(sorted({r["source"] for r in vals}))
        record["occurrences"]=len(vals)
        for field in ("suggested_decision","suggested_criterion","suggested_reason","human_title_abstract_decision","human_title_abstract_date","full_text_locator","full_text_retrieval_status","human_full_text_decision","human_full_text_reason","human_full_text_date","human_notes"):
            record[field]=""
        reports.append(record)
        for r in vals:
            links.append(dict(report_id=ids[k],occurrence_id=r["occurrence_id"],source=r["source"],route=r["route"],source_id=r["source_id"]))
            t=fold(r.get("title"))
            if t and r.get("year"):
                look[(t,r["year"])].add(ids[k])
    cand={(min(ids[find(a)],ids[find(b)]),max(ids[find(a)],ids[find(b)]),reason) for a,b,reason in conflicts if find(a)!=find(b)}
    for related in look.values():
        cand.update((a,b,"título normalizado e ano iguais; conferência humana") for a,b in combinations(sorted(related),2))
    return reports,links,[dict(report_id_1=a,report_id_2=b,reason=c,human_merge_decision="") for a,b,c in sorted(cand)]

def read_run(indir, allow_pilot=False):
    run=json.loads((indir/"execucao.json").read_text())
    mode=run["mode"]
    if mode not in {"piloto","formal"}:
        raise RuntimeError("Modo de execução inválido.")
    if mode!="formal" and not allow_pilot:
        raise RuntimeError("Piloto não pode alimentar a fila formal.")
    required={p[0] for p in pin()}
    if set(run["routes"])!=required or (mode=="formal" and not run.get("protocol")):
        raise RuntimeError("Execução não corresponde às rotas fixadas ou não tem protocolo público conferido.")
    data=[]
    for route in sorted(required):
        d=indir/route
        m=json.loads((d/"manifesto.json").read_text())
        with (d/"ocorrencias.csv").open(encoding="utf-8",newline="") as f:
            rows=list(csv.DictReader(f))
        if m.get("error") or len(rows)!=m["retrieved"] or any(x["route"]!=route for x in rows):
            raise RuntimeError(f"Ocorrências não reconciliadas: {route}.")
        if mode=="formal" and (not m["complete"] or m["pilot"] or m["retrieved"]!=m["expected"]):
            raise RuntimeError(f"Rota formal não concluída: {route}.")
        data.extend(rows)
    return mode,data

FILA="report_id doi pmid title authors abstract url year publication_types sources occurrences suggested_decision suggested_criterion suggested_reason human_title_abstract_decision human_title_abstract_date full_text_locator full_text_retrieval_status human_full_text_decision human_full_text_reason human_full_text_date human_notes".split()
LINKS="report_id occurrence_id source route source_id".split()
PARES="report_id_1 report_id_2 reason human_merge_decision".split()

def export(path,fields,rows):
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fields);w.writeheader()
        w.writerows({k:safe(v) for k,v in r.items()} for r in rows)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--in",dest="indir",required=True,type=Path)
    p.add_argument("--out",required=True,type=Path)
    p.add_argument("--somente-teste",action="store_true")
    a=p.parse_args()
    mode,data=read_run(a.indir,a.somente_teste)
    reports,links,pairs=consolidate(data)
    a.out.mkdir(parents=True,exist_ok=False)
    export(a.out/"fila_triagem.csv",FILA,reports)
    export(a.out/"vinculos_ocorrencias.csv",LINKS,links)
    export(a.out/"pares_para_conferencia.csv",PARES,pairs)
    save_json(a.out/"conferencia.json",dict(mode=mode,occurrences=len(links),candidate_reports=len(reports),duplicate_links=len(links)-len(reports),candidate_pairs=len(pairs),eligible_studies_not_counted=True,citation_search_not_in_this_queue=True))

if __name__=="__main__":
    main()
