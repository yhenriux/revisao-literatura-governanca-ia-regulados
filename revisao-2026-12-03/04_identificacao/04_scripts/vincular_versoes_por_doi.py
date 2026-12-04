"""Representa relações de versão declaradas no registro DOI, sem fundir relatos."""
import csv,json,sys
from collections import defaultdict,Counter
from pathlib import Path
base,cache,out=map(Path,sys.argv[1:])
rel=json.loads(cache.read_text()); bydoi=defaultdict(set)
with (base/'04_registros_identificados.csv').open(encoding='utf-8-sig') as f:
 for r in csv.DictReader(f):
  if r['doi']: bydoi[r['doi']].add(r['record_id'])
allowed={'is-preprint-of','has-preprint','is-version-of','has-version','is-identical-to','is-manuscript-of','has-manuscript','is-translation-of','has-translation','is-supplement-to','is-supplemented-by'}
seen=set(); counts=Counter()
with out.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['doi_origem','record_id_origem','relacao_depositada','doi_alvo','record_id_alvo','fonte','sha256','tratamento'])
 for doi,obj in rel.items():
  if doi not in bydoi:continue
  for kind,vs in (obj.get('relation') or {}).items():
   if kind not in allowed:continue
   for v in vs:
    if v.get('id-type','').casefold()!='doi':continue
    target=v.get('id','').casefold().removeprefix('https://doi.org/')
    if not target or doi==target:continue
    for a in sorted(bydoi[doi]):
     for b in sorted(bydoi.get(target,set()) or {''}):
      if (a,b,kind,target) in seen:continue
      seen.add((a,b,kind,target));counts['alvo na base' if b else 'alvo fora da base']+=1
      h=next((x.get('sha256','') for x in obj.get('attempts',[]) if x.get('sha256')),'')
      w.writerow([doi,a,kind,target,b,obj['provider'],h,'preservar relatos; conferir vínculo e elegibilidade'])
print(json.dumps(counts,ensure_ascii=False))
