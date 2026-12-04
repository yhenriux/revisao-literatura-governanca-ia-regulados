"""Distingue DOI retornado de DOI ligado inequivocamente ao relato."""
import sys,json,csv,re
from pathlib import Path
from collections import Counter
from difflib import SequenceMatcher
sys.path.insert(0,str(Path('snapshot/04_identificacao/04_scripts').resolve()))
from reconciliar import titulo_fold,read_csv
b,c,o=map(Path,sys.argv[1:]); cache=json.loads(c.read_text())
rows=read_csv(b/'04_registros_unicos.csv'); stats=Counter()
store=Path('auditoria_doi_formal/respostas_doi'); memo={}
def metadata(doi, result):
 for e in result.get('attempts',[]):
  n=e.get('raw_file','')
  if not n or Path(n).name!=n or not (store/n).exists():continue
  if n not in memo:
   d=json.loads((store/n).read_bytes());payload=d.get('message',d.get('data',{}))
   if isinstance(payload,dict) and 'items' in payload:items=payload['items']
   elif isinstance(payload,list):items=payload
   elif isinstance(payload,dict):items=[payload]
   else:items=[]
   memo[n]={(x.get('DOI') or x.get('id') or '').lower():x for x in items}
  x=memo[n].get(doi)
  if x:return x
 return {}
def main_title(s):
 return titulo_fold(re.split(r'[:：]|\s+[–—]\s+',s or '',maxsplit=1)[0])
def verified_short_title(row,catalog,entry):
 if entry.get('provider')!='Crossref' or main_title(row['title'])!=main_title(entry.get('title')):return False
 if len(main_title(row['title']).split())<4:return False
 if bool(re.search(r'[:：]|\s+[–—]\s+',row['title']))==bool(re.search(r'[:：]|\s+[–—]\s+',entry.get('title',''))):return False
 v=metadata(row['doi'],entry)
 family=titulo_fold((v.get('author') or [{}])[0].get('family'))
 first=titulo_fold((row.get('authors') or '').split(';')[0])
 if len(family)<3 or not re.search(r'(?<!\w)'+re.escape(family)+r'(?!\w)',first):return False
 years={str(v[k]['date-parts'][0][0]) for k in ('published','published-online','published-print','issued') if v.get(k) and v[k].get('date-parts') and v[k]['date-parts'][0]}
 journal=titulo_fold(row.get('journal'));journals={titulo_fold(s) for s in v.get('container-title',[])}
 return row['publication_year'] in years and bool(journal) and journal in journals
with o.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['record_id','doi','estado_identidade','similaridade_titulo','origem','sha256'])
 for r in rows:
  d=r['doi'];a=cache.get(d,{}); source_title=titulo_fold(r['title']);ref=titulo_fold(a.get('title'))
  sim=SequenceMatcher(None,source_title,ref).ratio() if source_title and ref else None
  if not d:s='sem DOI nas fontes'
  elif not a:s='declarado; ainda não consultado'
  elif a.get('status')!='resolvido':s=a.get('status','inconclusivo')
  elif sim==1:s='DOI e título confirmado'
  elif verified_short_title(r,ref,a):s='DOI confirmado por título principal, autoria, ano e veículo'
  elif sim is None:s='sem título comparável'
  elif sim>=0.90:s='título próximo; requer conferência'
  else:s='título divergente; não confirmar'
  stats[s]+=1
  h=next((x.get('sha256','') for x in a.get('attempts',[]) if x.get('sha256')),'')
  w.writerow([r['record_id'],d,s,'' if sim is None else round(sim,4),a.get('provider',''),h])
print(json.dumps(stats,ensure_ascii=False))
