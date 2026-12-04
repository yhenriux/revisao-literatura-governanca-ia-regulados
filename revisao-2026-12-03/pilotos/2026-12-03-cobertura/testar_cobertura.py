import csv,json,time,re,datetime,http.client,urllib.request,urllib.parse,urllib.error
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
BASE=Path(__file__).with_name("resultados"); BASE.mkdir(exist_ok=True)
OA="https://api.openalex.org/works"; EP="https://www.ebi.ac.uk/europepmc/webservices/rest/search"
DATE="from_publication_date:2020-01-01,to_publication_date:2026-12-03"
CON='(chatbot OR chatbots OR conversational OR "virtual assistant" OR "question answering" OR "AI assistant")'
expanded={
 "openalex_financas_governanca": CON+' AND (banking OR "financial institutions" OR "financial services" OR insurance OR insurer OR insurtech) AND (governance OR "model risk management" OR "human oversight" OR audit OR accountability OR "regulatory compliance")',
 "openalex_seguros_avaliacao": CON+' AND (insurance OR insurer OR underwriting OR insurtech) AND (evaluation OR validation OR "human fallback" OR "human-agent access" OR "policy recommendation" OR "claims processing")',
 "openalex_servicos_publicos": CON+' AND (government OR municipal OR "public sector" OR "public services" OR "public procurement" OR "e-government") AND (evaluation OR governance OR accountability OR safeguards OR "public value" OR "government transparency" OR "regulatory compliance")',
}
controls={
 "B01": ["10.1057/s41261-026-00371-9","finanças","desenvolvimento: comparador bancário perdido","candidato"],
 "B02": ["10.1057/s41261-026-00320-6","finanças","controle de fronteira; governança bancária, não prova interface","fronteira"],
 "B03": ["10.1016/j.frl.2026.110440","finanças","controle de fronteira; codificação de divulgações, não interface","fronteira"],
 "I01": ["10.1038/s41598-025-31038-6","seguros","validação: protótipo e avaliação de seguro-saúde, nexo a verificar","candidato"],
 "I02": ["10.1016/j.simpa.2026.100844","seguros","validação: software conversacional de seguros; avaliação e nexo a verificar","candidato"],
 "I03": ["10.1108/ijbm-03-2025-0225","seguros","fronteira: fallback humano, LLM não estabelecido","fronteira"],
 "G01": ["10.1109/access.2025.3635530","serviços públicos","validação: sistema governamental e avaliação; mecanismo a verificar","candidato"],
 "G02": ["10.1108/tg-04-2026-0204","serviços públicos","fronteira: framework para chatbots governamentais; LLM não estabelecido","fronteira"],
 "G03": ["10.1016/j.giq.2024.101985","serviços públicos","fronteira: experimento de design municipal, LLM não estabelecido","fronteira"],
 "G04": ["10.18653/v1/2025.emnlp-main.1788","serviços públicos","fronteira: pipeline de roteamento, não assume diálogo","fronteira"],
 "H01": ["10.2196/101912","saúde","desenvolvimento: segurança clínica recuperada no PubMed, perdida no Europe PMC","candidato"],
 "H02": ["10.2196/69006","saúde","fronteira: revisão secundária HAICEF","fronteira"],
}
def req(k,host,args):
 url=host+"?"+urllib.parse.urlencode(args)
 r={"id":k,"url":url,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
 for j in range(2):
  try:
   rq=urllib.request.Request(url,headers={"User-Agent":"CGCF academic bibliographic validation, no formal run","Accept":"application/json"})
   with urllib.request.urlopen(rq,timeout=15) as f:r["http"]=f.status; x=json.load(f)
   r.pop("error",None);return r,x
  except urllib.error.HTTPError as e:
   r.update(http=e.code,error=str(e))
   if e.code not in (429,500,502,503,504):break
   wait=e.headers.get("Retry-After","")
   if wait.isdigit() and int(wait)>15:break
   time.sleep(max(4,int(wait) if wait.isdigit() else 0))
  except Exception as e:r["error"]=str(e)
 return r,None
def trim(x):
 inv=x.get("abstract_inverted_index") or {}
 words=" ".join(t for _,t in sorted((j,t) for t,positions in inv.items() for j in positions))
 return {"id":x.get("id"),"doi":(x.get("doi") or "").lower().removeprefix("https://doi.org/"),"title":x.get("title"),"type":x.get("type"),"year":x.get("publication_year"),"abstract":words,"ref":len(x.get("referenced_works") or [])}
def ask_oa(k,q=None,ds=None,lim=12,ex=None):
 args={"per_page":lim,"select":"id,doi,title,type,publication_year,abstract_inverted_index,referenced_works"}
 args["filter"]=DATE+(","+ex if ex else "")+(",doi:"+"|".join(ds) if ds else "")
 if q:args["search.title_and_abstract"]=q
 r,x=req(k,OA,args)
 if x:r.update(total=x["meta"]["count"],items=[trim(a) for a in x["results"]])
 (BASE/(k+".json")).write_text(json.dumps(r,ensure_ascii=False,indent=2)+"\n")
 print(k,r.get("http"),r.get("total"),r.get("error",""),flush=True)
 time.sleep(1.7);return r
def openalex():
 ds=[v[0] for v in controls.values() if v[1]!="saúde"]
 ask_oa("indexacao",ds=ds)
 old=json.loads((Path(__file__).resolve().parents[2]/"03_coleta"/"03_strings_busca.json").read_text(encoding="utf-8"))["rotas"]
 for q in old:
  if q["fonte"]=="OpenAlex" and q.get("grupo")!="emenda_A03":ask_oa("anterior_"+q["id"],q["consulta"],ds=ds)
 for k,q in expanded.items():
  ask_oa(k+"_controles",q,ds=ds)
  ask_oa(k+"_amostra",q,lim=10)
 ask_oa("citacoes_financas",lim=6,ex="cites:W7224995067")
def europe():
 q='(TITLE_ABS:"patient-facing" OR TITLE_ABS:"clinical AI" OR TITLE_ABS:patient OR TITLE_ABS:healthcare) AND (TITLE_ABS:chatbot OR TITLE_ABS:conversational OR TITLE_ABS:"virtual assistant") AND (TITLE_ABS:"red teaming" OR TITLE_ABS:"safety evaluation" OR TITLE_ABS:guardrails OR TITLE_ABS:escalation) AND FIRST_PDATE:[2020-01-01 TO 2026-12-03]'
 for k,qq in [("europe_pmc_seguranca_amostra",q),("europe_pmc_seguranca_controles","("+q+") AND (DOI:10.2196/101912 OR DOI:10.2196/69006)")]:
  r,x=req(k,EP,{"query":qq,"format":"json","pageSize":10,"resultType":"core","cursorMark":"*"})
  if x:r.update(total=x["hitCount"],items=[{"id":a["id"],"doi":(a.get("doi") or "").lower(),"title":a.get("title"),"type":a.get("pubTypeList",{}).get("pubType"),"abstract":a.get("abstractText"),"year":a.get("pubYear")} for a in x["resultList"]["result"]])
  (BASE/(k+".json")).write_text(json.dumps(r,ensure_ascii=False,indent=2)+"\n")
  print(k,r.get("http"),r.get("total"),r.get("error",""),flush=True);time.sleep(1.5)
if __name__=="__main__":
 (BASE/"desenho.json").write_text(json.dumps({"openalex":expanded,"controles":controls},ensure_ascii=False,indent=2)+"\n")
 with ThreadPoolExecutor(max_workers=2) as ex:
  list(ex.map(lambda f:f(),[openalex,europe]))
