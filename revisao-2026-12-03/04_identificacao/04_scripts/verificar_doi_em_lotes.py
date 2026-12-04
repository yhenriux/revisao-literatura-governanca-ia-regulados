"""Consulta exata de DOIs em lotes Crossref; não infere ausência de um lote."""
import sys, collections, urllib.parse, urllib.request, urllib.error, json, hashlib, time, os
from pathlib import Path
from datetime import datetime, timezone
sys.path.insert(0,str(Path('snapshot/04_identificacao/04_scripts').resolve()))
from reconciliar import read_csv,outjson,doi
base=Path('auditoria_unica_com_citacoes')
O={r['occurrence_id']:r['doi'] for r in read_csv(base/'04_registros_identificados.csv')}
weight=collections.Counter(O[r['occurrence_id']] for r in read_csv(Path('pares_unificados/04_pares_avaliados.csv')) if r['status']=='aguarda validação de DOI')
d=Path('auditoria_doi_formal'); cache=d/'doi_verificados.json'
raw=d/'respostas_doi';raw.mkdir(parents=True,exist_ok=True)
memo=d/'lotes_crossref.jsonl'; known=json.loads(cache.read_text())
done={k for k,v in known.items() if v['status'] in {'resolvido','não localizado em Crossref/DataCite'}}
prior_attempts=set()
if memo.exists():
 for l in memo.read_text().splitlines():
  x=json.loads(l)
  if x.get('http')==200:
   b=(raw/x['raw_file']).read_bytes()
   if hashlib.sha256(b).hexdigest()!=x['sha256']:raise ValueError('O bruto de um lote anterior não conferiu.')
   prior_attempts.update(x['requested'])
keys=sorted(set(O.values())-{''}-done-prior_attempts-{k for k in O.values() if ',' in k},key=lambda k:(-weight[k],k))
size=int(os.environ.get('DOI_BATCH_SIZE','30'))
if not 1<=size<=75: raise ValueError('O tamanho deve ficar entre 1 e 75.')
parts=[]; buf=[]
for k in keys:
 trial=buf+[k]
 if buf and (len(trial)>size or len(urllib.parse.urlencode({'filter':','.join('doi:'+x for x in trial)}))>5800):
  parts.append(buf);buf=[]
 buf.append(k)
if buf:parts.append(buf)
n=int(sys.argv[1]) if len(sys.argv)>1 else len(parts)
for part in parts[:n]:
 u='https://api.crossref.org/works?'+urllib.parse.urlencode({'filter':','.join('doi:'+k for k in part),'rows':len(part),'select':'DOI,title,relation,author,published,published-online,published-print,type,container-title'})
 req=urllib.request.Request(u,headers={'User-Agent':'CGCF bibliographic identity verification','Accept':'application/json'})
 ts=datetime.now(timezone.utc).isoformat()
 try:
  with urllib.request.urlopen(req,timeout=18) as h:b=h.read()
 except urllib.error.HTTPError as e:
  print('HTTP',e.code,'retry-after',e.headers.get('Retry-After',''),flush=True);break
 except (urllib.error.URLError,TimeoutError) as e:
  print(type(e).__name__,flush=True);break
 results=json.loads(b)['message']; items=results['items']; ids=[doi(x['DOI']) for x in items]
 if not set(ids)<=set(part) or len(ids)!=len(set(ids)) or results['total-results']!=len(ids):raise ValueError('Filtro exato ou cobertura do lote não comprovados.')
 hash_=hashlib.sha256(b).hexdigest();name='lote_crossref_'+hash_[:24]+'.json'
 (raw/name).write_bytes(b)
 trace=dict(provider='Crossref',url=u,utc=ts,sha256=hash_,raw_file=name,http=200)
 for k,x in zip(ids,items):
  title=next((t for t in x.get('title',[]) if t),'')
  if title:
   known[k]=dict(status='resolvido',provider='Crossref',title=title,url=u,relation=x.get('relation') or {},attempts=[trace])
 tmp=d/'doi_verificados.lote.tmp';outjson(tmp,known);tmp.replace(cache)
 with memo.open('a',encoding='utf-8') as f:
  f.write(json.dumps(dict(trace,requested=part,returned=ids),ensure_ascii=False)+'\n');f.flush()
 print(json.dumps(dict(consultados_no_lote=len(part),encontrados=len(ids),cache=len(known),prioritarios=len(set(known)&set(weight))),ensure_ascii=False),flush=True)
 time.sleep(1.15)
