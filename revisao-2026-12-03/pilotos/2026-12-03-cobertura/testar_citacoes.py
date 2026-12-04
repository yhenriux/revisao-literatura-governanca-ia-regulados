import json,datetime,time,urllib.request,urllib.parse
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
root=Path(__file__).with_name("resultados"); root.mkdir(exist_ok=True); core="https://api.openalex.org/works"
seeds={"banca":"W7224995067","seguros":"W4416979063","servicos_publicos":"W4416429151"}
cut="from_publication_date:2020-01-01,to_publication_date:2026-12-03"
def fetch(url):
 req=urllib.request.Request(url,headers={"User-Agent":"CGCF bibliographic reference validation","Accept":"application/json"})
 with urllib.request.urlopen(req,timeout=12) as r:return json.load(r)
def step(s, direction, url):
 row={"seed":s,"direction":direction,"url":url,"utc":datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  j=fetch(url)
  if direction=="metadata":row["ref_ids"]=j.get("referenced_works",[])
  else:
   row["reported_total"]=j["meta"]["count"]
   row["items"]=[{k:x.get(k) for k in ("id","doi","title","publication_year","type")} for x in j["results"]]
 except Exception as e:row["error"]=str(e)
 dest=root/f"cite_{s}_{direction}.json";dest.write_text(json.dumps(row,ensure_ascii=False,indent=2)+"\n")
 print(s,direction,row.get("reported_total"),row.get("error"),flush=True)
 return row
def run():
 for s,w in seeds.items():
  source=step(s,"metadata",core+"/"+w+"?select=id,referenced_works")
  ids=[x.rsplit("/",1)[-1] for x in source.get("ref_ids",[])][:6]
  time.sleep(1.7)
  if ids:
   args={"filter":cut+",openalex_id:"+"|".join(ids),"per_page":6,"select":"id,doi,title,publication_year,type"}
   step(s,"referencias",core+"?"+urllib.parse.urlencode(args))
  time.sleep(1.7)
  args={"filter":cut+",cites:"+w,"per_page":6,"select":"id,doi,title,publication_year,type"}
  step(s,"citacoes",core+"?"+urllib.parse.urlencode(args));time.sleep(1.7)
if __name__=="__main__":run()
