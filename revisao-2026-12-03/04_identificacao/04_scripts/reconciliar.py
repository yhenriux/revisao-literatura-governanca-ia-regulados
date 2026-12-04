"""Audita a coleta sem transformar amostras ou revisão ambígua em PRISMA formal."""
import argparse,csv,hashlib,json,re,shutil,sys
from collections import defaultdict,Counter
from datetime import datetime,timezone
from difflib import SequenceMatcher
from html import unescape
from itertools import combinations
from pathlib import Path
from urllib.parse import parse_qsl,urlsplit

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"03_coleta"))
from coletar import pin,route_config,page
from preparar_fila import doi,pmid,fold,safe

RUN_ID="zv3ar"
OCC="occurrence_id record_id search_id source_database search_date source_id doi title authors publication_year journal abstract keywords document_type duplicate_status canonical_record_id record_url metadata_status raw_file raw_sha256".split()
UNIQUE="record_id occurrence_id doi pmid title authors publication_year journal abstract keywords document_type record_url metadata_status occurrence_count source_databases eligibility_decision".split()
DUPS="occurrence_id candidate_occurrence_id canonical_record_id status reason actor evidence".split()
INCONS="occurrence_id source_database field issue status detail".split()
SEARCH="search_id source_database source_kind seed_id direction interface query_executed filters_json endpoint dates_utc reported recovered pages complete".split()
REQUEST="search_id source_database role endpoint exact_url request_utc raw_file bytes sha256".split()

def sha(b):
    return hashlib.sha256(b).hexdigest()
def titulo_fold(value):
    decoded=unescape(value or "")
    # Remove apenas marcação bibliográfica inline; o texto original segue nos CSVs.
    simple=re.sub(r"</?(?:(?:jats|mml):[A-Za-z0-9_-]+|i|b|em|strong|sup|sub)(?:\s+[^<>]*)?/?>","",decoded,flags=re.I)
    return fold(simple)
def load(p):
    return json.loads(p.read_text(encoding="utf-8"))
def outjson(p,x):
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
def read_csv(p):
    with p.open(encoding="utf-8-sig",newline="") as f:
        return list(csv.DictReader(f))
def outcsv(p,fields,rows):
    with p.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fields); w.writeheader()
        w.writerows({k:safe(r.get(k,"")) for k in fields} for r in rows)

def ingest(root, allow_test=False, citation_dir=None):
    run=load(root/"execucao.json");test=run.get("mode")=="piloto"
    if test!=allow_test or run.get("mode") not in {"formal","piloto"}:
        raise ValueError("Somente dados formais por padrão; use --teste exclusivamente para piloto.")
    required={k:(s,u) for k,s,u in pin()}
    if set(run.get("routes",[]))!=set(required) or len(run["routes"])!=len(required):
        raise ValueError("O manifesto não corresponde a todas as rotas esperadas.")
    if not test:
        snapshot=run.get("protocol") or {}
        if not re.fullmatch(r"[0-9a-f]{40}",snapshot.get("commit","")) or not snapshot.get("verified_at_utc") or snapshot.get("sha256_strings")!=sha(route_config().read_bytes()):
            raise ValueError("Manifesto formal sem commit público válido e vinculado ao exato conjunto de consultas.")
    jobs=[(root,k,s,u,"bases","","") for k,(s,u) in required.items()]
    if citation_dir:
        cite=load(citation_dir/"execucao_citacoes.json")
        if cite.get("modo")!=run["mode"] or not cite.get("seeds_verified") or not cite.get("routes") or len({c.get("route") for c in cite["routes"]})!=len(cite["routes"]):
            raise ValueError("Busca por citações sem sementes verificadas ou sem rotas válidas.")
        seed_directions=defaultdict(set)
        for c in cite["routes"]:
            k,s,u,seed,direction=(c.get(f) for f in ("route","source","url","seed_id","direction"))
            if not k or not re.fullmatch(r"cit_[a-zA-Z0-9_-]+",k) or not s or not u or not seed or direction not in {"retrospectiva","prospectiva"}:
                raise ValueError("Rota de citações sem origem, direção ou fonte.")
            seed_directions[seed].add(direction)
            jobs.append((citation_dir,k,s,u,"citações",seed,direction))
        if any(d!={"retrospectiva","prospectiva"} for d in seed_directions.values()):
            raise ValueError("Há semente sem cobertura auditada das duas direções.")
    seen=set(); allrows=[];stamps=[];raws=[];audit=[];ops=[]
    for parent,k,s,u,kind,seed,direction in jobs:
        d=parent/k
        m=load(d/"manifesto.json")
        rows=read_csv(d/"ocorrencias.csv")
        if m["route"]!=k or m["source"]!=s or m.get("error") or m["retrieved"]!=len(rows) or m.get("pilot") is not test:
            raise ValueError("Manifesto divergente: "+k)
        if not test and (m.get("complete") is not True or m["expected"]!=m["retrieved"]):
            raise ValueError("Rota formal parcial: "+k)
        ledger={}; listing=[]
        for req in m.get("requests",[]):
            n=req.get("arquivo","")
            if not n or Path(n).name!=n or n in ledger:
                raise ValueError("Nome original inseguro ou repetido: "+k)
            raw=d/n
            b=raw.read_bytes()
            if sha(b)!=req.get("sha256"):
                raise ValueError("SHA-256 não confere: "+k+"/"+n)
            if not req.get("utc") or not req.get("url"):
                raise ValueError("Requisição sem data ou consulta: "+k)
            rel=k+"/"+n
            ledger[n]=(rel,req["sha256"],req["utc"])
            raws.append((raw,rel,req["sha256"],len(b)))
            is_page=n.startswith("pagina_")
            if is_page:
                listing.append(req)
            up=urlsplit(req["url"])
            ops.append(dict(search_id=k,source_database=s,role="identificação" if is_page else "metadados",endpoint=up.scheme+"://"+up.netloc+up.path,exact_url=req["url"],request_utc=req["utc"],raw_file=rel,bytes=len(b),sha256=req["sha256"]))
        if not listing:
            if kind=="citações" and direction=="retrospectiva" and not rows and "semente.json" in ledger and load(d/"semente.json").get("referenced_works")==[]:
                listing=[m["requests"][0]]
            else:
                raise ValueError("Rota sem requisição de identificação verificada: "+k)
        if kind=="bases":
            mode=m.get("operational_retrieval")
            override=None
            if mode:
                if test or s!="Europe PMC" or k!="europe_pmc_nucleo" or mode.get("method")!="europe_pmc_single_page" or mode.get("page_size")!=1000 or not mode.get("records_same_query") or len(listing)!=1 or m["expected"]>1000:
                    raise ValueError("Ajuste de transporte não autorizado: "+k)
                override=1000
            cursor=None
            for step, req in enumerate(listing):
                if req["arquivo"]!=f"pagina_{step:05d}.json" or (s=="Europe PMC" and step and not cursor):
                    raise ValueError("Sequência de páginas ou cursor inválido: "+k)
                pp=urlsplit(req["url"]); expected=urlsplit(page(u,s,step,cursor=cursor,size=3 if test else override))
                if (pp.scheme,pp.netloc,pp.path,sorted(parse_qsl(pp.query)))!=(expected.scheme,expected.netloc,expected.path,sorted(parse_qsl(expected.query))):
                    raise ValueError("Consulta diverge da configurada: "+k+"/"+req["arquivo"])
                if s=="Europe PMC":
                    cursor=load(d/req["arquivo"]).get("nextCursorMark")
        pages=defaultdict(list)
        for a in rows:
            key=a["occurrence_id"]
            if key in seen or a["route"]!=k or a["source"]!=s or not a["source_id"]:
                raise ValueError("Ocorrência repetida ou sem proveniência: "+key)
            seen.add(key)
            n=f"pagina_{int(a['page'])-1:05d}.json"
            if n not in ledger:
                raise ValueError("Ocorrência sem arquivo de origem: "+key)
            rel,dig,date=ledger[n]
            if a.get("search_date") and a["search_date"]!=date:
                raise ValueError("Data de ocorrência não coincide com o bruto: "+key)
            augmented=dict(a,source_kind=kind,search_date=date,raw_file=rel,raw_sha256=dig)
            pages[n].append(augmented)
            allrows.append(augmented)
        from coletar import split_page
        for req in listing:
            n=req["arquivo"]
            if n=="semente.json":
                continue
            total, ritems, _=split_page(s,load(d/n))
            if (kind=="bases" or direction=="prospectiva") and total!=m["expected"]:
                raise ValueError("Total no bruto diverge do manifesto: "+k)
            if direction=="retrospectiva" and total!=len(ritems):
                raise ValueError("Bloco retrospectivo parcial: "+k)
            ids=[r if s=="PubMed" else (r["source"]+":"+r["id"] if s=="Europe PMC" else r["id"]) for r in ritems]
            if ids!=[x["source_id"] for x in pages[n]]:
                raise ValueError("IDs normalizados divergem da ordem ou conteúdo bruto: "+k+"/"+n)
            if s=="Europe PMC":
                for row, raw_item in zip(pages[n],ritems):
                    types=(raw_item.get("pubTypeList") or {}).get("pubType",[])
                    if not row.get("publication_type") and types:
                        row["publication_type"]="; ".join(t for t in types if isinstance(t,str))
        params=dict(parse_qsl(urlsplit(listing[0]["url"]).query))
        endpoint=urlsplit(listing[0]["url"])
        expr=params.get("term") or params.get("query") or params.get("search.title_and_abstract")
        if not expr and s=="DOAJ":
            from urllib.parse import unquote
            expr=unquote(endpoint.path.split("/articles/",1)[1])
        audit.append(dict(search_id=k,source_database=s,source_kind=kind,seed_id=seed,direction=direction,interface="API pública",query_executed=expr or listing[0]["url"],filters_json=json.dumps(params,ensure_ascii=False,sort_keys=True),endpoint=endpoint.scheme+"://"+endpoint.netloc+endpoint.path,dates_utc="; ".join(x["utc"] for x in listing),reported=m["expected"],recovered=len(rows),pages=len(listing),complete=m["complete"]))
    if sum(q["recovered"] for q in audit)!=len(allrows):
        raise AssertionError("Identificação não reconciliada.")
    return test,allrows,audit,ops,raws

def name_tokens(a):
    part=(a or "").split(";",1)[0].split(",",1)[0]
    return set(fold(part).split())

def normalized(rows, doi_audit, manual):
    rows=sorted(rows,key=lambda x:(x.get("source_kind")!="bases",x["occurrence_id"]))
    n=len(rows); where={r["occurrence_id"]:i for i,r in enumerate(rows)}
    groups=list(range(n)); ds=[{doi(r.get("doi"))}-{""} for r in rows]; ps=[{pmid(r.get("pmid"))}-{""} for r in rows]
    titles=[titulo_fold(r.get("title")) for r in rows]; dup=[]; meta=[]; pending={}
    def find(i):
        while groups[i]!=i:
            groups[i]=groups[groups[i]];i=groups[i]
        return i
    def note(i,field,issue,state,detail=""):
        r=rows[i]
        meta.append(dict(occurrence_id=r["occurrence_id"],source_database=r["source"],field=field,issue=issue,status=state,detail=detail))
    def candidate(i,j,reason):
        if find(i)==find(j):
            return
        pair=tuple(sorted((rows[i]["occurrence_id"],rows[j]["occurrence_id"])))
        pending.setdefault(pair,set()).add(reason)
    def merge(i,j,why,actor,evidence="",override=False):
        x,y=find(i),find(j)
        if x==y:
            return
        dd,pp=ds[x]|ds[y],ps[x]|ps[y]
        if not override and (len(dd)>1 or len(pp)>1):
            candidate(i,j,"identificadores fortes em conflito");return
        a,b=sorted((x,y));groups[b]=a;ds[a]=dd;ps[a]=pp
        dup.append(dict(occurrence_id=rows[b]["occurrence_id"],candidate_occurrence_id=rows[a]["occurrence_id"],status="mesmo_registro",reason=why,actor=actor,evidence=evidence))
    for i,r in enumerate(rows):
        key=next(iter(ds[i]),"")
        for fld in ["title","authors","year","journal","abstract","keywords","publication_type","url"]:
            if not r.get(fld):
                note(i,fld,"ausente na fonte","conferir")
        if not key:
            note(i,"doi","DOI ausente" if not r.get("doi") else "DOI com sintaxe inválida","sem DOI validável")
        else:
            ver=doi_audit.get(key,{})
            st=ver.get("status","não consultado")
            target=titulo_fold(ver.get("title"))
            match=SequenceMatcher(None,titles[i],target).ratio() if titles[i] and target else None
            if st=="resolvido" and match is not None and match<0.75:
                note(i,"doi","título diverge do registro DOI","conferir identidade",ver.get("url",""))
            elif st!="resolvido" or match is None:
                note(i,"doi","resolução ou correspondência não confirmada",st,ver.get("url",""))
    def keyed(values):
        buckets=defaultdict(list)
        for i,v in enumerate(values):
            if v:
                buckets[v].append(i)
        return buckets
    for group in keyed([(r["source"],r["source_id"]) for r in rows]).values():
        for i in group[1:]:
            merge(group[0],i,"mesmo identificador nativo da base","regra",rows[i]["source_id"])
    for scheme,vals in [("doi",[doi(r.get("doi")) for r in rows]),("pmid",[pmid(r.get("pmid")) for r in rows])]:
        for key,members in keyed(vals).items():
            for i,j in combinations(members,2):
                if find(i)==find(j):
                    continue
                if scheme=="doi":
                    reference=doi_audit.get(key,{})
                    if reference.get("status")!="resolvido" or not titulo_fold(reference.get("title")):
                        candidate(i,j,"DOI comum sem título confirmado no registro de DOI");continue
                if not titles[i] or not titles[j] or titles[i]!=titles[j]:
                    candidate(i,j,scheme.upper()+" comum, título ausente ou divergente");continue
                if scheme=="doi" and any(x["occurrence_id"] in {rows[i]["occurrence_id"],rows[j]["occurrence_id"]} and x["issue"]=="título diverge do registro DOI" for x in meta):
                    candidate(i,j,"DOI resolve para título divergente");continue
                merge(i,j,scheme.upper()+" comum e título normalizado idêntico","regra",key)
    for group in keyed([(t,r.get("year","")) if t else None for t,r in zip(titles,rows)]).values():
        for i,j in combinations(group,2):
            candidate(i,j,"título e ano coincidentes; verificar autores e variantes")
    by_author=defaultdict(list)
    for i,r in enumerate(rows):
        for token in name_tokens(r.get("authors")):
            if len(token)>=4 and r.get("year") and titles[i]:
                by_author[(token,r["year"])].append(i)
    looked=set()
    for group in by_author.values():
        for i,j in combinations(group,2):
            if (i,j) in looked or find(i)==find(j):
                continue
            looked.add((i,j))
            a,b=titles[i],titles[j]
            if min(len(a),len(b))/max(len(a),len(b))>=0.80 and SequenceMatcher(None,a,b).ratio()>=0.87:
                candidate(i,j,"título próximo, primeiro autor compatível e ano coincidente")
    resolved=set(); linked=[]
    for x in manual:
        a,b=x["occurrence_id"],x["candidate_occurrence_id"]
        pair=tuple(sorted((a,b)))
        outcome=x.get("status")
        if pair in resolved or a==b or a not in where or b not in where or outcome not in {"mesmo_registro","relatos_mesmo_estudo","distintos","sem_fusao_evidencia_insuficiente"} or not x.get("reason") or not x.get("actor") or not x.get("evidence"):
            raise ValueError("Decisão manual inválida ou não rastreável.")
        resolved.add(pair)
        i,j=where[a],where[b]
        if outcome!="mesmo_registro" and find(i)==find(j):
            raise ValueError("Decisão manual contradiz agrupamento já feito; adjudicar antes de publicar.")
        if outcome=="mesmo_registro":
            merge(i,j,x["reason"],x["actor"],x["evidence"],override=True)
        else:
            linked.append(dict(x))
    for x in linked:
        if find(where[x["occurrence_id"]])==find(where[x["candidate_occurrence_id"]]):
            raise ValueError("Decisões manuais transitivas fundiram relatos declarados distintos.")
    for pair,reasons in sorted(pending.items()):
        if pair not in resolved and find(where[pair[0]])!=find(where[pair[1]]):
            dup.append(dict(occurrence_id=pair[0],candidate_occurrence_id=pair[1],status="conferência pendente",reason="; ".join(sorted(reasons)),actor="",evidence=""))
    dup.extend(linked)
    by=defaultdict(list)
    for i in range(n):
        by[find(i)].append(i)
    issues=defaultdict(set)
    for x in meta:
        issues[x["occurrence_id"]].add(x["field"]+": "+x["status"])
    canonical={g:"REG-"+sha(rows[g]["occurrence_id"].encode())[:16] for g in by}
    unique=[];occ=[]
    def fields(r):
        return dict(doi=doi(r.get("doi")),pmid=pmid(r.get("pmid")),title=r.get("title"),authors=r.get("authors"),publication_year=r.get("year"),journal=r.get("journal"),abstract=r.get("abstract"),keywords=r.get("keywords"),document_type=r.get("publication_type"),record_url=r.get("url"))
    for g,members in by.items():
        r=rows[g];v=fields(r)
        for k in v:
            if not v[k]:
                v[k]=next((fields(rows[i])[k] for i in members if fields(rows[i])[k]),"")
        rid=canonical[g]
        unique.append(dict(v,record_id=rid,occurrence_id=r["occurrence_id"],occurrence_count=len(members),source_databases="; ".join(sorted({rows[i]["source"] for i in members})),metadata_status="conferir" if any(issues[rows[i]["occurrence_id"]] for i in members) else "sem alertas",eligibility_decision=""))
        for i in members:
            x=rows[i]; k=x["occurrence_id"]
            occ.append(dict(fields(x),occurrence_id=k,record_id=rid,canonical_record_id=rid,search_id=x["route"],source_database=x["source"],source_id=x["source_id"],search_date=x["search_date"],raw_file=x["raw_file"],raw_sha256=x["raw_sha256"],duplicate_status="canônico provisório" if i==g else "duplicata registrada",metadata_status="; ".join(sorted(issues[k])) or "sem alertas"))
    for x in dup:
        a=x["occurrence_id"]
        x["canonical_record_id"]=canonical[find(where[a])] if x["status"]=="mesmo_registro" else ""
    return occ,unique,dup,meta

def reconcile(root,out,allow_test=False,citation_dir=None,doi_file=None,decisions=None):
    test,rows,audit,ops,raws=ingest(root,allow_test,citation_dir)
    doi_audit=load(doi_file) if doi_file else {}
    manual=read_csv(decisions) if decisions else []
    occ,unique,dup,issues=normalized(rows,doi_audit,manual)
    decisions_fused=sum(x["status"]=="mesmo_registro" for x in dup)
    unresolved=sum(x["status"]=="conferência pendente" for x in dup)
    if len(occ)!=len(unique)+decisions_fused or len({x["canonical_record_id"] for x in occ})!=len(unique):
        raise AssertionError("Fluxo não reproduzível por ocorrência.")
    total_db=sum(a["recovered"] for a in audit if a["source_kind"]=="bases")
    total_cites=sum(a["recovered"] for a in audit if a["source_kind"]=="citações")
    cnt=dict(estado="teste, não PRISMA" if test else "identificação preliminar",formal=not test,
             identificados_bases=total_db,identificados_citacoes=total_cites if citation_dir else None,
             ocorrencias_consolidadas=len(occ),duplicatas_removidas=decisions_fused,registros_unicos_provisorios=len(unique),
             pares_pendentes=unresolved,por_rota={a["search_id"]:a["recovered"] for a in audit},
             ocorrencias_sem_doi=sum(not r["doi"] for r in occ),
             triados=None,excluidos_titulo_resumo=None,textos_procurados=None,textos_nao_obtidos=None,textos_avaliados=None,incluidos=None)
    out.mkdir(parents=True,exist_ok=False)
    rawout=out/"04_raw_search_results"
    manifest={}
    for source,rel,digest,nbytes in raws:
        dest=rawout/rel;dest.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(source,dest)
        if sha(dest.read_bytes())!=digest:
            raise IOError("Cópia de bruto alterada: "+rel)
        manifest[rel]=dict(sha256=digest,bytes=nbytes)
    for fn,cols,rs in [("04_auditoria_buscas.csv",SEARCH,audit),("04_requisicoes.csv",REQUEST,ops),("04_registros_identificados.csv",OCC,occ),("04_registros_unicos.csv",UNIQUE,unique),("04_duplicatas.csv",DUPS,dup),("04_inconsistencias_metadados.csv",INCONS,issues)]:
        outcsv(out/fn,cols,rs)
    outjson(out/"04_manifesto_sha256.json",manifest);outjson(out/"04_prisma_contagens.json",cnt)
    label="TESTE, NÃO PRISMA" if test else "IDENTIFICAÇÃO PRELIMINAR"
    cites=str(total_cites) if citation_dir else "pendente"
    (out/"04_prisma_inicial.mmd").write_text(f'flowchart TD\n    A["{label}: bases = {total_db}"] --> C["Ocorrências conciliadas = {len(occ)}"]\n    B["Citações: {cites}"] -.-> C\n    C --> D["Duplicações registradas = {decisions_fused}"]\n    C --> E["Relatos únicos provisórios = {len(unique)}"]\n    E --> F["Triagem ainda não contabilizada"]\n',encoding="utf-8")
    (out/"04_relatorio_reconciliacao.md").write_text(f'# Auditoria da identificação\n\n**Estado:** {label}. Ocorrências: {len(occ)}. Duplicatas removidas com decisão rastreável: {decisions_fused}. Relatos provisoriamente únicos: {len(unique)}. Pares pendentes: {unresolved}. Citações: {cites}. Alertas bibliográficos: {len(issues)}.\n\nEquação verificada: {len(occ)} = {decisions_fused} + {len(unique)}. Campos posteriores à identificação não foram estimados. Registros sem DOI não foram excluídos; proveniência permanece disponível por ID. Relatos distintos de um estudo não são removidos como duplicatas. Estes dados não devem ser publicados no GitHub sem avaliação de direitos e escopo.\n',encoding="utf-8")
    return cnt

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--entrada",type=Path,required=True);p.add_argument("--saida",type=Path,required=True)
    p.add_argument("--doi-auditoria",type=Path);p.add_argument("--decisoes",type=Path);p.add_argument("--citacoes",type=Path)
    p.add_argument("--teste",action="store_true")
    args=p.parse_args()
    print(json.dumps(reconcile(args.entrada,args.saida,args.teste,args.citacoes,args.doi_auditoria,args.decisoes),ensure_ascii=False))

