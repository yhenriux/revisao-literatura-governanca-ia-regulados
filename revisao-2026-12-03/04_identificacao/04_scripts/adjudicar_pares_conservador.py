"""Fecha tecnicamente cada hipótese sem confundir ausência de prova com exclusão."""
import csv,json,sys
from pathlib import Path
from collections import Counter,defaultdict
from urllib.parse import urlsplit
sys.path.insert(0,str(Path('snapshot/04_identificacao/04_scripts').resolve()))
from reconciliar import read_csv,fold
base,pairs,checkpoint,output=map(Path,sys.argv[1:])
doi_audit=json.loads(checkpoint.read_text())
occ={r['occurrence_id']:r for r in read_csv(base/'04_registros_identificados.csv')}
claims=defaultdict(list)
for a in doi_audit:
 obj=doi_audit[a]
 for rel,items in (obj.get('relation') or {}).items():
  if rel not in {'is-preprint-of','has-preprint','is-version-of','has-version','is-manuscript-of','has-manuscript','is-supplement-to','is-supplemented-by'}:continue
  for x in items:
   if x.get('id-type','').lower()=='doi':
    b=x.get('id','').lower().removeprefix('https://doi.org/')
    if a!=b and b:claims[frozenset((a,b))].append(rel)
def url_identity(url):
 u=urlsplit(url)
 return (u.hostname or '').removeprefix('www.'),u.path.rstrip('/').lower()
stat=Counter()
with output.open('w',encoding='utf-8-sig',newline='') as h:
 fields=['occurrence_id','candidate_occurrence_id','status','reason','actor','evidence']
 w=csv.DictWriter(h,fieldnames=fields);w.writeheader()
 for r in read_csv(pairs):
  a,b=(occ[r[k]] for k in fields[:2]); d1,d2=a['doi'],b['doi']
  sa,sb=fold(a['title']),fold(b['title'])
  link=claims.get(frozenset((d1,d2)),[]) if d1 and d2 and d1!=d2 else []
  status='sem_fusao_evidencia_insuficiente'; why='Identidade do relato não demonstrada com segurança; conservar ambos.'
  if link:
   status='relatos_mesmo_estudo';why='Relação de versão ou complemento declarada: '+', '.join(sorted(set(link)))+'. Conservar ambos os relatos.'
  elif d1 and d2 and d1!=d2:
   why='DOIs distintos sem vínculo documental inequívoco; não fundir nem inferir que são estudos independentes.'
  elif 'identificadores fortes em conflito' in r['source_rule']:
   why='Identificadores fortes incompatíveis; preservar ambos, sem decidir qual metadado está errado.'
  elif d1 and d1==d2:
   v=doi_audit.get(d1,{})
   st=v.get('status','não consultado')
   why=('Mesmo DOI declarado, com título incompatível entre fontes ou com catálogo; preservar ambos.' if st=='resolvido' else 'Mesmo DOI declarado, mas identidade não confirmada no catálogo; preservar ambos.')
  elif r['status']=='correspondência forte':
   hostpath=url_identity(a['record_url'])
   if hostpath==url_identity(b['record_url']) and all(hostpath) and sa and sa==sb:
    status='mesmo_registro';why='Título, autoria, ano, veículo e URL bibliográfica canônica idênticos, sem conflito de identificadores.'
   else:why='Metadados concordantes sem identificador ou endereço comum comprovado; preservar os dois relatos.'
  stat[status]+=1
  w.writerow({k:r[k] for k in fields[:2]}|dict(status=status,reason=why,actor='regra documentada de adjudicação bibliográfica',evidence=f"{a['record_id']} + {b['record_id']}; {r['match_fields']}; {r['source_rule']}"))
print(json.dumps(stat,ensure_ascii=False))
