"""Confere no DataCite os DOIs não devolvidos em lotes Crossref."""
import sys,collections,json,hashlib,time,urllib.parse,urllib.request,urllib.error
from datetime import datetime,timezone
from pathlib import Path
p=Path('auditoria_doi_formal')
out=p/'lotes_datacite.jsonl';raw=p/'respostas_doi'
a=[json.loads(x) for x in (p/'lotes_crossref.jsonl').read_bytes().splitlines() if x]
cache=json.loads((p/'doi_verificados.json').read_text());done=set()
if out.exists():
 for l in out.read_text().splitlines():
  j=json.loads(l);done.update(j['requested'])
keys=list(dict.fromkeys(k for x in a for k in x['requested'] if k not in x['returned'] and k not in done and cache.get(k,{}).get('status')!='resolvido'))
parts=[keys[i:i+40] for i in range(0,len(keys),40)]
for part in parts:
 if not part:continue
 query='doi:('+' OR '.join(json.dumps(k) for k in part)+')'
 url='https://api.datacite.org/dois?'+urllib.parse.urlencode({'query':query,'page[size]':len(part)})
 req=urllib.request.Request(url,headers={'User-Agent':'CGCF bibliographic identity verification','Accept':'application/json'})
 try:
  with urllib.request.urlopen(req,timeout=25) as h:b=h.read()
 except (urllib.error.URLError,TimeoutError) as e:
  print('falha temporária',type(e).__name__,getattr(e,'code',None),flush=True);break
 z=json.loads(b);ids=[x['id'].lower() for x in z['data']]
 if not set(ids)<=set(part) or len(ids)!=len(set(ids)) or z['meta']['total']!=len(ids):raise ValueError('Resultado DataCite não reconciliado.')
 digest=hashlib.sha256(b).hexdigest();fn='lote_datacite_'+digest[:24]+'.json';(raw/fn).write_bytes(b)
 data=dict(provider='DataCite',url=url,utc=datetime.now(timezone.utc).isoformat(),sha256=digest,raw_file=fn,http=200,requested=part,returned=ids)
 with out.open('a',encoding='utf-8') as f:f.write(json.dumps(data,ensure_ascii=False)+'\n')
 print(dict(pedidos=len(part),retornados=len(ids)),flush=True);time.sleep(1.2)
