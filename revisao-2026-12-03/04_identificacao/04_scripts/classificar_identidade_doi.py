"""Distingue DOI retornado de DOI ligado inequivocamente ao relato."""
import sys,json,csv
from pathlib import Path
from collections import Counter
from difflib import SequenceMatcher
sys.path.insert(0,str(Path('snapshot/04_identificacao/04_scripts').resolve()))
from reconciliar import fold,read_csv
b,c,o=map(Path,sys.argv[1:]); cache=json.loads(c.read_text())
rows=read_csv(b/'04_registros_unicos.csv'); stats=Counter()
with o.open('w',encoding='utf-8-sig',newline='') as f:
 w=csv.writer(f);w.writerow(['record_id','doi','estado_identidade','similaridade_titulo','origem','sha256'])
 for r in rows:
  d=r['doi'];a=cache.get(d,{}); source_title=fold(r['title']);ref=fold(a.get('title'))
  sim=SequenceMatcher(None,source_title,ref).ratio() if source_title and ref else None
  if not d:s='sem DOI nas fontes'
  elif not a:s='declarado; ainda não consultado'
  elif a.get('status')!='resolvido':s=a.get('status','inconclusivo')
  elif sim==1:s='DOI e título confirmado'
  elif sim is None:s='sem título comparável'
  elif sim>=0.90:s='título próximo; requer conferência'
  else:s='título divergente; não confirmar'
  stats[s]+=1
  h=next((x.get('sha256','') for x in a.get('attempts',[]) if x.get('sha256')),'')
  w.writerow([r['record_id'],d,s,'' if sim is None else round(sim,4),a.get('provider',''),h])
print(json.dumps(stats,ensure_ascii=False))
