"""Busca suplementar de DOI ausente por título na API pública Europe PMC."""
import csv,json,urllib.parse,urllib.request,urllib.error,time,sys,hashlib
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
from recuperar_doi_ausente import author_ok,fold,doi
src,out=map(Path,sys.argv[1:3])
out.mkdir(parents=True,exist_ok=True); raw=out/'respostas';raw.mkdir(exist_ok=True)
f=out/'recuperacao.jsonl'; statuses={}
if f.exists():
 for l in f.read_text().splitlines():
  g=json.loads(l)
  if g.get('http')==200:
   if hashlib.sha256((raw/g['raw_file']).read_bytes()).hexdigest()!=g['sha256']:raise ValueError('Bruto de recuperação DOI alterado.')
   for r in g['resultados']:statuses[r['record_id']]=r['status']
with src.open(encoding='utf-8-sig',newline='') as h:allrows=list(csv.DictReader(h))
def normalized_search(s):
 return ' '.join(s.replace('"',' ').replace('\\',' ').replace('\n',' ').split())
rows=[r for r in allrows if not r['doi'] and r['record_id'] not in statuses and r['title'] and r['publication_year'] and r['authors']]
index=0
with f.open('a',encoding='utf-8') as log:
 while index<len(rows):
  size=4
  while True:
   batch=rows[index:index+size]
   query=' OR '.join('TITLE:"'+normalized_search(r['title'])+'"' for r in batch)
   url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urllib.parse.urlencode({'query':'('+query+') AND HAS_DOI:Y','format':'json','resultType':'core','pageSize':200})
   if len(url)<6800 or size==1:break
   size//=2
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'CGCF DOI metadata verification','Accept':'application/json'})
   with urllib.request.urlopen(req,timeout=35) as net:b=net.read()
  except (urllib.error.URLError,TimeoutError) as e:
   print('falha temporária',type(e).__name__,getattr(e,'code',None),flush=True)
   break
  z=json.loads(b);hits=z['resultList']['result']
  if z['hitCount']!=len(hits):
   print('Bloco não reconciliado; requer consulta restrita',len(batch),z['hitCount'],flush=True);break
  res=[]
  for r in batch:
   winners={doi(x.get('doi')) for x in hits if fold(x.get('title'))==fold(r['title']) and str(x.get('pubYear'))==str(r['publication_year']) and author_ok(r['authors'],x.get('authorString')) and doi(x.get('doi'))}
   state='DOI confirmado por título, autor e ano' if len(winners)==1 else 'DOIs concorrentes' if winners else 'sem correspondência segura na consulta delimitada'
   res.append(dict(record_id=r['record_id'],status=state,doi=next(iter(winners)) if len(winners)==1 else '',candidatos=sorted(winners)));statuses[r['record_id']]=state
  digest=hashlib.sha256(b).hexdigest();name=digest[:24]+'.json';(raw/name).write_bytes(b)
  log.write(json.dumps(dict(utc=datetime.now(timezone.utc).isoformat(),http=200,consulta=url,sha256=digest,raw_file=name,resultados=res),ensure_ascii=False)+'\n');log.flush()
  index+=len(batch)
  print(dict(novos=index,total=len(rows),status=dict(Counter(statuses.values()))),flush=True);time.sleep(1.1)
