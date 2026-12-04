"""Busca DOI ausente em títulos exatos no catálogo público DataCite."""
import csv,json,urllib.parse,urllib.request,urllib.error,time,sys,hashlib,re
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
from recuperar_doi_ausente import author_ok,fold,doi
src,out=map(Path,sys.argv[1:3]);out.mkdir(parents=True,exist_ok=True);raw=out/'respostas';raw.mkdir(exist_ok=True)
f=out/'recuperacao.jsonl'; known={}
if f.exists():
 for l in f.read_text().splitlines():
  g=json.loads(l)
  if hashlib.sha256((raw/g['raw_file']).read_bytes()).hexdigest()!=g['sha256']:raise ValueError('Bruto DataCite alterado.')
  for r in g['resultados']:known[r['record_id']]=r['status']
with src.open(encoding='utf-8-sig',newline='') as h:
 rows=[r for r in csv.DictReader(h) if not r['doi'] and r['record_id'] not in known and r['title'] and r['publication_year'].isdigit() and r['authors']]
i=0;size=12
with f.open('a',encoding='utf-8') as log:
 while i<len(rows):
  chunk=rows[i:i+size]
  q=' OR '.join('(titles.title.keyword:'+json.dumps(r['title'].strip().rstrip('.'),ensure_ascii=False)+' AND publicationYear:'+r['publication_year']+')' for r in chunk)
  u='https://api.datacite.org/dois?'+urllib.parse.urlencode({'query':q,'page[size]':100})
  try:
   req=urllib.request.Request(u,headers={'User-Agent':'CGCF bibliographic identity verification','Accept':'application/json'})
   with urllib.request.urlopen(req,timeout=25) as h:b=h.read()
  except (urllib.error.URLError,TimeoutError) as e:
   print('falha temporária',type(e).__name__,getattr(e,'code',None),flush=True);break
  z=json.loads(b)
  truncated=z['meta']['total']!=len(z['data'])
  if truncated:
   if len(chunk)>1:
    size=max(1,len(chunk)//2)
    print('Reducao para verificar bloco completo',size,flush=True);time.sleep(1.2);continue
   print('Consulta individual ampla, não usar como evidência negativa:',chunk[0]['record_id'],flush=True)
  size=min(12,max(2,size+1))
  items=[(doi(x['id']),x['attributes']) for x in z['data']]
  digest=hashlib.sha256(b).hexdigest();name=digest[:24]+'.json';(raw/name).write_bytes(b)
  res=[]
  for r in chunk:
   winners=set()
   for d,a in items:
    creator=(a.get('creators') or [{}])[0];family=creator.get('familyName') or creator.get('name','')
    if d and fold(r['title']) in {fold(x.get('title')) for x in a.get('titles',[])} and str(a.get('publicationYear'))==r['publication_year'] and author_ok(r['authors'],family):
     winners.add(d)
   state='consulta ampla; correspondência não adjudicada' if truncated else 'DOI confirmado por título, autor e ano' if len(winners)==1 else 'DOIs concorrentes' if winners else 'sem correspondência segura na consulta delimitada'
   res.append(dict(record_id=r['record_id'],status=state,doi=next(iter(winners)) if len(winners)==1 and not truncated else '',candidatos=sorted(winners)));known[r['record_id']]=state
  log.write(json.dumps(dict(utc=datetime.now(timezone.utc).isoformat(),http=200,consulta=u,sha256=digest,raw_file=name,resultados=res),ensure_ascii=False)+'\n');log.flush()
  i+=len(chunk);print(dict(novos=i,total=len(rows),status=dict(Counter(known.values()))),flush=True);time.sleep(1.2)
