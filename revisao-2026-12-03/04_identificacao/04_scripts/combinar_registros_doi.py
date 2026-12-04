"""Gera um checkpoint auditável sem reescrever os dossiês das agências."""
import sys,csv,hashlib,json
from pathlib import Path
from collections import Counter
p=Path('auditoria_doi_formal');raw=p/'respostas_doi'
target=Path(sys.argv[1])
def logs(n):
 f=p/n
 return [json.loads(l) for l in f.read_text().splitlines()] if f.exists() else []
def body(x):
 b=(raw/x['raw_file']).read_bytes()
 if hashlib.sha256(b).hexdigest()!=x['sha256']:raise ValueError('Hash divergente em conferência de DOI.')
 return json.loads(b)
def tr(x):
 return {k:x[k] for k in ('provider','url','utc','sha256','raw_file','http')}
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
cache=json.loads((p/'doi_verificados.json').read_text());found={}; crossed={}
for x in logs('lotes_crossref.jsonl'):
 z=body(x)['message']
 assert z['total-results']==len(z['items'])
 marked={r['DOI'].lower():r for r in z['items']}
 assert set(marked)==set(x['returned'])<=set(x['requested'])
 for k in x['requested']:
  if k not in marked:crossed[k]=tr(x)
  elif k not in cache:
   v=marked[k];title=next((s for s in v.get('title',[]) if s),'')
   cache[k]=dict(status='resolvido' if title else 'metadados sem título',title=title,provider='Crossref',url=x['url'],relation=v.get('relation') or {},attempts=[tr(x)])
for x in logs('lotes_datacite.jsonl'):
 z=body(x)
 assert z['meta']['total']==len(z['data'])
 marked={r['id'].lower():r['attributes'] for r in z['data']}
 assert set(marked)==set(x['returned'])<=set(x['requested'])
 for k in set(x['requested']):
  if k not in crossed or cache.get(k,{}).get('status')=='resolvido':continue
  if k in marked:
   v=marked[k];title=next((r['title'] for r in v.get('titles',[]) if r.get('title')),'');rels={}
   translations={'IsPreprintOf':'is-preprint-of','HasPreprint':'has-preprint','IsVersionOf':'is-version-of','HasVersion':'has-version','IsSupplementTo':'is-supplement-to','IsSupplementedBy':'is-supplemented-by'}
   for r in v.get('relatedIdentifiers',[]):
    y=translations.get(r.get('relationType'));i=r.get('relatedIdentifier','')
    if y and r.get('relatedIdentifierType')=='DOI' and i:rels.setdefault(y,[]).append({'id':i,'id-type':'doi'})
   cache[k]=dict(status='resolvido' if title else 'metadados sem título',title=title,provider='DataCite',url=x['url'],relation=rels,attempts=[crossed[k],tr(x)])
  elif cache.get(k,{}).get('status')!='não localizado em Crossref/DataCite':
   cache[k]=dict(status='não localizado em Crossref/DataCite',title='',provider='',url='',attempts=[crossed[k],tr(x)])
write(target,cache)
print(json.dumps(dict(total=len(cache),estados=Counter(v['status'] for v in cache.values())),ensure_ascii=False))
