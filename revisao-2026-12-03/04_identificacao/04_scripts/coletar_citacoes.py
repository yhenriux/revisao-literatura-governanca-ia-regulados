"""Identificação complementar em uma geração, somente a partir de sementes verificadas."""
import argparse,csv,json,re,sys,time,urllib.parse
from pathlib import Path
from reconciliar import read_csv
from coletar import collect,fetch_file,normalize,save_json,raw,validate_git_snapshot,FIELDS

API="https://api.openalex.org/works"
WINDOW="from_publication_date:2020-01-01,to_publication_date:2026-12-03"
def query(filters,lim=100):
    return API+"?"+urllib.parse.urlencode({"filter":filters,"per_page":lim})
def seed_list(path):
    seeds=read_csv(path); ids=set()
    if not seeds:
        raise ValueError("Nenhuma semente com elegibilidade ou relevância contextual verificada.")
    for r in seeds:
        rid=r.get("record_id","");oid=r.get("openalex_id","").removeprefix("https://openalex.org/")
        if not re.fullmatch(r"[A-Za-z0-9_-]+",rid) or not re.fullmatch(r"W\d+",oid) or oid in ids or r.get("verificacao") not in {"incluido confirmado","revisao contextual verificada"} or not r.get("criterio"):
            raise ValueError("Semente inválida, duplicada ou sem verificação humana.")
        ids.add(oid);r["openalex_id"]=oid
    return seeds
def backward(key,oid,out,fetch=raw,pace=1.0):
    out.mkdir();log=[];rows=[];error=None;done=False;seen=set()
    base=API+"/"+oid
    try:
        origin=json.loads(fetch_file(fetch,base,out/"semente.json",log))
        if origin["id"].rsplit("/",1)[-1]!=oid:
            raise ValueError("O ID da semente devolvido diverge do solicitado.")
        refs=list(dict.fromkeys(v.rsplit("/",1)[-1] for v in origin["referenced_works"]))
        for block in range(0,len(refs),25):
            chunk=refs[block:block+25]
            url=query(WINDOW+",openalex_id:"+"|".join(chunk),25)
            j=json.loads(fetch_file(fetch,url,out/f"pagina_{block//25:05d}.json",log))
            if j["meta"]["count"]!=len(j["results"]):
                raise ValueError("Bloco retrospectivo incompleto.")
            for x in j["results"]:
                sid,data=normalize("OpenAlex",x,{})
                if sid in seen:
                    raise ValueError("ID retrospectivo repetido ou não solicitado.")
                if sid.rsplit("/",1)[-1] not in chunk:
                    raise ValueError("Retorno retrospectivo fora do bloco solicitado.")
                seen.add(sid)
                rows.append(dict(data,occurrence_id=f"{key}:{len(rows)+1:07d}",route=key,source="OpenAlex",source_id=sid,page=block//25+1,source_order=len(rows)+1,search_date=log[-1]["utc"]))
            time.sleep(pace)
        if not refs:
            # Preserve the provider's verified empty reference list; no artificial result row is created.
            save_json(out/"sem_referencias.json",{"seed":oid,"referenced_works":[]})
        done=True
    except Exception as e:
        error=str(e);raise
    finally:
        save_json(out/"manifesto.json",dict(route=key,source="OpenAlex",expected=len(rows) if done else None,retrieved=len(rows),complete=done,pilot=False,error=error,requests=log))
        with (out/"ocorrencias.csv").open("w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,FIELDS);w.writeheader();w.writerows(rows)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--sementes",type=Path,required=True);p.add_argument("--saida",type=Path,required=True);p.add_argument("--protocolo-commit",required=True)
    a=p.parse_args()
    registered=validate_git_snapshot(a.protocolo_commit)
    seeds=seed_list(a.sementes)
    a.saida.mkdir(parents=True,exist_ok=False)
    routes=[];work=[]
    for row in seeds:
        o=row["openalex_id"];rid=row["record_id"]
        for d,u,suf in [("retrospectiva",API+"/"+o,"ref"),("prospectiva",query(WINDOW+",cites:"+o),"cite")]:
            k="cit_"+o+"_"+suf
            routes.append(dict(route=k,source="OpenAlex",url=u,seed_id=rid,direction=d))
            work.append((k,o,d,u))
    save_json(a.saida/"execucao_citacoes.json",dict(modo="formal",seeds_verified=True,seeds=seeds,routes=routes,protocol=registered))
    failures={}
    for k,o,d,u in work:
        try:
            if d=="retrospectiva":backward(k,o,a.saida/k)
            else:collect(k,"OpenAlex",u,a.saida/k,pace=1.2)
        except (OSError,ValueError,RuntimeError,KeyError) as e:
            failures[k]=str(e)
        time.sleep(1)
    save_json(a.saida/"erros_execucao.json",failures)
    if failures:
        p.exit(1,"Há rotas de citações falhas; não anunciar reconciliação integral.\n")

if __name__=="__main__":
    main()
