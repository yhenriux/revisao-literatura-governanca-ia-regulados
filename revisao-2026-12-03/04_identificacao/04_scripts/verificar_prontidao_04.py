"""Testa a cobertura das verificações, sem confundir prontidão com elegibilidade."""
import csv,json,sys,hashlib
from pathlib import Path
from collections import Counter
base,checkpoint,worklist=map(Path,sys.argv[1:])
store=Path('auditoria_doi_formal/respostas_doi')
def rows(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
occ=rows(base/'04_registros_identificados.csv'); canon=rows(base/'04_registros_unicos.csv')
work=rows(worklist);m=json.loads(checkpoint.read_text())
all_dois={x['doi'] for x in occ if x['doi']}
sha_by_filename={}
for d in all_dois & m.keys():
 for attempt in m[d].get('attempts',[]):
  if not attempt.get('raw_file'):continue
  n=attempt['raw_file']
  if Path(n).name!=n:raise ValueError('Nome de bruto inconsistente.')
  if n not in sha_by_filename:sha_by_filename[n]=hashlib.sha256((store/n).read_bytes()).hexdigest()
  if sha_by_filename[n]!=attempt['sha256']:raise ValueError('Sha-256 inexato em resposta de DOI.')
assert len(work)==len(canon) and {r['record_id'] for r in work}=={r['record_id'] for r in canon}
assert all(not x.get('elegibility_decision') and not x['decisao_pesquisador'] and not x['motivo_pesquisador'] for x in work)
strong={'DOI e título confirmado','DOI confirmado por título principal, autoria, ano e veículo','DOI recuperado e confirmado'}
assert all(bool(r['doi_documentado'])==(r['status_doi'] in strong) for r in work)
left=all_dois-set(m)
states=Counter(x['status_doi'] for x in work)
not_visited=states['sem DOI; recuperação ainda não executada']
cases=sum(x['status']=='conferência pendente' for x in rows(base/'04_duplicatas.csv'))
result=dict(ocorrencias=len(occ),relatos=len(canon),dois_distintos=len(all_dois),dois_com_resultado=len(all_dois&set(m)),dois_sem_resultado=len(left),metadados_brutos_doi_verificados=len(sha_by_filename),relatos_sem_busca_de_doi=not_visited,pares_sem_disposicao=cases,estados=states,verificacao_final_possivel=not left and not not_visited and not cases)
print(json.dumps(result,ensure_ascii=False,indent=2))
