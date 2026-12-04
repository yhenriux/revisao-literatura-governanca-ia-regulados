"""Localiza indícios de DOI nas URLs e nos campos alternativos do retorno original."""
import re,json,sys,csv,urllib.parse
from pathlib import Path
from collections import defaultdict,Counter
p=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=p/'04_raw_search_results'
def rd(n):
 with (p/f'04_{n}.csv').open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
rows={x['record_id']:x for x in rd('registros_unicos') if not x['doi']}
refs=defaultdict(list)
for r in rd('registros_identificados'):
 if r['record_id'] in rows:refs[r['raw_file']].append(r)
def find_doi(value):
 if not isinstance(value,str):return ''
 v=urllib.parse.unquote(value.strip())
 if '://' in v:
  u=urllib.parse.urlsplit(v)
  if u.hostname in {'doi.org','dx.doi.org','www.doi.org'}:v=u.path.lstrip('/')
  else:return ''
 return v.lower().strip() if re.fullmatch(r'10\.\d{4,9}/\S+',v) else ''
matches=defaultdict(set)
for fn,occ in refs.items():
 try:j=json.loads((raw/fn).read_bytes())
 except (OSError,ValueError):continue
 values=j.get('results') or (j.get('resultList') or {}).get('result') or []
 cleaned={str(x.get('id')):x for x in values if isinstance(x,dict)}
 for row in occ:
  i=row['source_id']; item=cleaned.get(i,cleaned.get(i.split(':')[-1],{}))
  arr=[row['record_url'],item.get('doi'),(item.get('ids') or {}).get('doi')]
  for loc in [item.get('primary_location'),item.get('best_oa_location'),*(item.get('locations') or [])]:
   if loc:arr.extend([loc.get('landing_page_url'),loc.get('pdf_url')])
  for v in arr:
   d=find_doi(v)
   if d:matches[row['record_id']].add((d,fn,row['raw_sha256']))
result=[]
for rid,m in matches.items():
 for d,fn,h in sorted(m):result.append(dict(record_id=rid,doi=d,raw_file=fn,sha256=h,estado='indício; verificar DOI e título'))
out.write_text(json.dumps(result,indent=2,ensure_ascii=False))
print(dict(registros_sem_doi=len(rows),indicios=len(result),registros_com_indicios=len(matches)))
