"""Prepare review tasks and validate explicit eligibility decisions on a frozen cut.

This is an offline companion to the recovery pipeline. It never approves a
candidate and never edits recovery, PRISMA, or final-corpus files in place.
"""
import argparse, collections, csv, datetime as dt, hashlib, json, re
from pathlib import Path
from urllib.parse import urlsplit

CRITERIA=("CI-01","CI-02","CI-03","CI-04","CI-05","CI-06")
EXCLUSION=("CE-04","CE-01","CE-02","CE-03","CE-06","CE-05")
TRAILS=("empirico","engenharia_avaliada","conceitual_fundamentado")
APPROVAL="DECISOES_DO_PESQUISADOR"
TASK=["document_id","record_id","doi","titulo","ano","prioridade","estado","arquivo_relativo","sha256","url_leitura"]
DEC=["document_id","doi","decisao","trilha","study_id","relacao","motivo_principal","motivos_adicionais","localizador","justificativa","rq","contexto","verificacao_integridade","responsavel","data_decisao",*CRITERIA]

def check(value,message):
    if not value:raise ValueError(message)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f,delimiter=";"))
def write(p,fields,rows):
    tmp=p.with_suffix(p.suffix+".tmp")
    with tmp.open("w",encoding="utf-8-sig",newline="") as f:
        w=csv.DictWriter(f,fields,delimiter=";",extrasaction="ignore");w.writeheader();w.writerows(rows)
    tmp.replace(p)
def write_json(p,x):
    t=p.with_suffix(p.suffix+".tmp");t.write_text(json.dumps(x,ensure_ascii=False,indent=2)+"\n");t.replace(p)
def doi(s):return s.strip().lower()
def doi_valid(s):return bool(re.fullmatch(r"10\.\d{4,9}/[^\s]+",s))
def urls(value):
    return [u for u in (x.strip() for x in re.split(r"\s*\|\s*|\r?\n",value)) if
        urlsplit(u).scheme=="https" and urlsplit(u).hostname and not (urlsplit(u).username or urlsplit(u).password)]
def prepare(source, out, cut):
    check(re.fullmatch(r"\d{8}T\d{12}",cut),"identificador de corte inválido")
    check(source.resolve()!=out.resolve(),"a saída deve ficar fora da origem")
    q=source/"06_fila_documentos.csv"; qrows=read(q)
    check(len(qrows)==len({r["document_id"] for r in qrows}),"document_id repetido")
    qa_path=source/"06_qa_recuperacao.json";qa=json.loads(qa_path.read_text())
    check(qa.get("consistencia_validada") is True and qa["total_verificado"]==len(qrows),
          "o corte não tem auditoria válida para esta fila")
    reads=collections.defaultdict(list)
    for r in read(source/"06_busca_dirigida.csv"):
        if r["situacao_final"]=="leitura_integral_publica_sem_copia":reads[r["document_id"]].append(r)
    public={r["document_id"] for r in read(source/"06_cobertura_por_documento.csv")
            if r["estado_cobertura"]=="leitura_integral_publica_sem_copia"}
    tasks=[]
    for r in qrows:
        did=r["document_id"]; d=doi(r["doi"])
        file=hashv=link=""
        if r["estado_recuperacao"]=="recuperado_conferido":
            file=r["arquivo"]
            check(file and Path(file).name==file and file.startswith(did+"."),f"{did}: arquivo incorreto")
            f=source/"06_fulltext"/file
            hashv=r["sha256"]
            check(f.is_file() and sha(f)==hashv,f"{did}: SHA-256 não confere")
            check(doi(r["doi_conferido"])==d and doi_valid(d),f"{did}: DOI do texto não confere")
            file=f"06_fulltext/{file}"; status="texto_verificado"
        elif did in public:
            located=sorted({u for access in reads[did] if doi(access["doi"])==d
                            for u in urls(access["url_localizada"])})
            check(located,f"{did}: acesso ou DOI não demonstrado")
            link=" | ".join(located);status="leitura_publica_verificar"
        else:status="aguardando_recuperacao"
        tasks.append(dict(document_id=did,record_id=r["record_id"],doi=d,titulo=r["title"],ano=r["publication_year"],
             prioridade=r["classificacao_pos_auditoria"],estado=status,arquivo_relativo=file,sha256=hashv,url_leitura=link))
    counts=dict(collections.Counter(x["estado"] for x in tasks))
    check(counts.get("texto_verificado",0)==qa["textos_hash_conferido"] and
          counts.get("leitura_publica_verificar",0)==len(public),"contagens não correspondem ao corte")
    tasks.sort(key=lambda x:(x["estado"]=="aguardando_recuperacao",x["prioridade"]!="potencialmente_elegivel",x["document_id"]))
    out.mkdir(parents=True,exist_ok=True)
    check(not (out/"manifesto.json").exists(),"corte já preparado; use um novo diretório para outro corte")
    write(out/"fila.csv",TASK,tasks)
    avail=[t for t in tasks if t["estado"]!="aguardando_recuperacao"]
    write(out/"decisoes_modelo.csv",DEC,[dict(document_id=x["document_id"],doi=x["doi"]) for x in avail])
    write(out/"propostas_modelo.csv",["document_id","doi","recomendacao_assistida","incerteza","modelo","verificado_em",*CRITERIA],
          [dict(document_id=x["document_id"],doi=x["doi"]) for x in avail])
    audit=dict(corte=cut,sha256_fila_origem=sha(q),sha256_fila=sha(out/"fila.csv"),
          sha256_auditoria=sha(qa_path),sha256_busca_dirigida=sha(source/"06_busca_dirigida.csv"),
          sha256_cobertura=sha(source/"06_cobertura_por_documento.csv"),
          relatos=len(tasks),estados=counts,decisoes=0)
    write_json(out/"manifesto.json",audit)
    return audit

def validated(fila,decisions):
    seen=set();included=collections.defaultdict(list);applied=[]
    for r in decisions:
        if not r["decisao"].strip():continue
        did=r["document_id"]; t=fila.get(did); label=r["decisao"].strip().lower()
        check(did not in seen,f"{did}: decisão duplicada")
        check(t and doi(r["doi"])==t["doi"],f"{did}: registro/DOI não corresponde ao corte")
        check(t["estado"]!="aguardando_recuperacao",f"{did}: não decidir sem texto integral")
        check(label in {"incluir","excluir","pendente","contexto"},f"{did}: decisão inválida")
        date=dt.date.fromisoformat(r["data_decisao"])
        check(date<=dt.date.today(),f"{did}: data de decisão futura")
        check(r["responsavel"].strip() and r["responsavel"].strip().lower() not in
              {"dot","codex","chatgpt","ia","gpt","assistente"} and r["justificativa"].strip() and
              r["localizador"].strip(),f"{did}: falta responsável humano, localizador ou justificativa")
        if label=="incluir":
            check(doi_valid(t["doi"]) and r["trilha"] in TRAILS and all(r[c].strip() for c in CRITERIA),
                  f"{did}: DOI, trilha ou evidências CI-01 a CI-06 incompletas")
            check(re.fullmatch(r"EST-[A-Z0-9][A-Z0-9_-]{1,64}",r["study_id"]) and r["relacao"] in {"principal","complementar"},
                  f"{did}: identificar estudo e relação do relato")
            check(r["contexto"].strip() and re.fullmatch(r"RQ[1-6](?:\s*[,|]\s*RQ[1-6])*",r["rq"]) and
                  r["verificacao_integridade"].strip(),f"{did}: contexto, RQ e verificação de integridade obrigatórios")
            check(not r["motivo_principal"].strip(),f"{did}: inclusão com motivo de exclusão")
            included[r["study_id"]].append(r)
        else:
            check(not r["study_id"].strip(),f"{did}: não atribuir ID de inclusão")
        if label=="excluir":
            extra=[s.strip() for s in re.split(r"[|,]",r["motivos_adicionais"]) if s.strip()]
            codes=[r["motivo_principal"],*extra]
            check(all(c in EXCLUSION for c in codes) and len(codes)==len(set(codes)) and
                  EXCLUSION.index(codes[0])==min(EXCLUSION.index(c) for c in codes),
                  f"{did}: aplicar a hierarquia de exclusões do protocolo")
        if label=="contexto":check(r["motivo_principal"]=="TR-01",f"{did}: registrar TR-01")
        seen.add(did); applied.append(dict(r,decisao=label))
    for study,rr in included.items():
        check(sum(r["relacao"]=="principal" for r in rr)==1,f"{study}: exatamente um relato principal")
        check(len({r["trilha"] for r in rr})==1,f"{study}: trilhas inconsistentes")
    return applied,included

def apply(work,decisions,out,authorization=None):
    manifest=json.loads((work/"manifesto.json").read_text())
    check(sha(work/"fila.csv")==manifest["sha256_fila"],"fila modificada após o corte")
    q=read(work/"fila.csv"); check(len(q)==manifest["relatos"],"contagem da fila diverge")
    ap,inc=validated({t["document_id"]:t for t in q},read(decisions))
    counts=dict(collections.Counter(r["decisao"] for r in ap))
    statuses=collections.Counter(x["estado"] for x in q)
    audit=dict(corte=manifest["corte"],sha256_decisoes=sha(decisions),relatos_total=len(q),
         relatos_sem_decisao=len(q)-len(ap),relatos_aguardando_recuperacao=statuses["aguardando_recuperacao"],
         decisoes=counts,estudos_por_trilha=dict(collections.Counter(
           next(r["trilha"] for r in rr if r["relacao"]=="principal") for rr in inc.values())),
         modo="exportacao_aprovada" if authorization==APPROVAL else "simulacao_sem_gravacao",
         advertencia="Contagens deste corte, não PRISMA consolidado; relatório não substitui decisão humana.")
    if authorization!=APPROVAL:return audit
    check(ap,"nenhuma decisão para exportar")
    check(not out.exists(),"use uma pasta de saída nova; não sobrescreva resultados")
    out.mkdir(parents=True)
    write(out/"06_elegibilidade_decisoes.csv",DEC,ap)
    write(out/"06_relacao_estudos_documentos.csv",["study_id","document_id","relacao","localizador"],
          [r for rr in inc.values() for r in rr])
    write(out/"06_corpus_aprovado_no_corte.csv",["study_id","document_id","doi","trilha","contexto","rq","responsavel"],
          [r for rr in inc.values() for r in rr if r["relacao"]=="principal"])
    write(out/"06_exclusoes_justificadas.csv",DEC,[r for r in ap if r["decisao"]=="excluir"])
    write_json(out/"06_contagens_corte.json",audit)
    return audit

def main():
    p=argparse.ArgumentParser(description=__doc__); commands=p.add_subparsers(dest="cmd",required=True)
    a=commands.add_parser("preparar")
    a.add_argument("--origem",type=Path,required=True);a.add_argument("--saida",type=Path,required=True);a.add_argument("--corte",required=True)
    b=commands.add_parser("aplicar")
    for name in ("trabalho","decisoes","saida"):b.add_argument("--"+name,type=Path,required=True)
    b.add_argument("--confirmacao",choices=[APPROVAL],help="Somente após decisão explícita do pesquisador neste lote.")
    v=p.parse_args()
    try:
        result=prepare(v.origem,v.saida,v.corte) if v.cmd=="preparar" else apply(v.trabalho,v.decisoes,v.saida,v.confirmacao)
    except (ValueError,KeyError,OSError) as e:p.error(str(e))
    print(json.dumps(result,ensure_ascii=False,indent=2))
if __name__=="__main__":main()
