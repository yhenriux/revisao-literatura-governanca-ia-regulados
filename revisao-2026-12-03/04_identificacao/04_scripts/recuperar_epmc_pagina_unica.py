from pathlib import Path
import argparse,datetime,sys,json,time,urllib.request,urllib.error,http.client
parser=argparse.ArgumentParser()
parser.add_argument('--workspace',type=Path,required=True)
root=parser.parse_args().workspace.resolve()
sys.path.insert(0,str(root/"snapshot/03_coleta"))
from coletar import collect,pin,save_json
def fetch(url):
 for i in range(2):
  try:
   req=urllib.request.Request(url,headers={"User-Agent":"CGCF academic protocol recovery exact query","Accept":"application/json"})
   with urllib.request.urlopen(req,timeout=55) as r:return r.read()
  except (TimeoutError,urllib.error.URLError,http.client.RemoteDisconnected):
   if i:raise
   time.sleep(5)
k,s,u=next(x for x in pin() if x[0]=="europe_pmc_nucleo")
stamp=datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
work=root/"recuperacao_epmc_pagina_unica";work.mkdir(exist_ok=True)
out=work/stamp
collect(k,s,u,out,fetch=fetch,size=1000)
file=out/"manifesto.json"; m=json.loads(file.read_text())
if len(m["requests"])!=1 or not m["complete"] or m["expected"]!=m["retrieved"]:
 raise RuntimeError("A página única não foi reconciliada.")
m["operational_retrieval"]={"method":"europe_pmc_single_page","page_size":1000,"reason":"cursor anterior devolveu o mesmo ID em páginas diferentes em duas tentativas; expressão e filtros preservados","records_same_query":True}
save_json(file,m)
original=root/"busca_formal"/k
if original.exists():original.rename(work/("original_preservado_"+stamp))
out.rename(original)
print("EUROPE PMC INTEGRAL",m["retrieved"],flush=True)
