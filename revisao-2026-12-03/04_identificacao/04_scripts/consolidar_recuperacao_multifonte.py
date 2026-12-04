"""Integra evidências de recuperação de DOI e mantém decisões de seleção em branco."""
import csv,json,sys,hashlib
from pathlib import Path
from collections import Counter,defaultdict
base0,basef,identity,output=map(Path,sys.argv[1:5])
def csvin(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def logs(p):
 return [json.loads(x) for x in p.read_text().splitlines()] if p.exists() else []
initial={x['record_id']:x for x in csvin(base0/'04_registros_unicos.csv')}
start={k:x['occurrence_id'] for k,x in initial.items()}
ident={x['record_id']:x for x in csvin(identity)}
current={x['occurrence_id']:x['record_id'] for x in csvin(basef/'04_registros_identificados.csv')}; ev=defaultdict(list)
def add(r,entry,source,rawdir):
 a=r.get('record_id');new=current.get(start.get(a,''))
 if not new:return
 if entry.get('raw_file'):
  b=(rawdir/entry['raw_file']).read_bytes()
  if hashlib.sha256(b).hexdigest()!=entry.get('sha256'):raise ValueError('Hash da verificação bibliográfica não confere.')
 ev[new].append(dict(agencia=source,status=r['status'],doi=r.get('doi',''),consulta=entry.get('consulta',''),sha256=entry.get('sha256',''),data=entry.get('utc','')))
for d,p in [('recuperacao_epmc_doi','Europe PMC'),('recuperacao_datacite_doi','DataCite')]:
 root=Path(d)
 for o in logs(root/'recuperacao.jsonl'):
  for r in o['resultados']:add(r,o,p,root/'respostas')
cross=Path('recuperacao_doi_ausente_unificada')
for r in logs(cross/'recuperacao.jsonl'):
 if r['status']=='DOI candidato por outro relato da base':
  lookup=current.get(start.get(r.get('correspondencia'),''))
  proof=ident.get(lookup,{})
  if proof.get('estado_identidade')=='DOI e título confirmado' and proof.get('doi')==r.get('doi'):
   source=dict(r,status='DOI confirmado por título, autor e ano')
   add(source,r,'correspondência na base + DOI e título confirmado',cross/'respostas')
   if current.get(start.get(r['record_id'],'')):
    ev[current[start[r['record_id']]]][-1].update(sha256=proof['sha256'],relato_confirmado=lookup)
   continue
 add(r,r,'Crossref',cross/'respostas')
rows=csvin(basef/'04_registros_unicos.csv');stats=Counter()
with output.open('w',encoding='utf-8-sig',newline='') as h:
 cols=list(rows[0])+['doi_documentado','status_doi','fonte_validacao_doi','evidencia_status_doi_json','decisao_pesquisador','motivo_pesquisador']
 w=csv.DictWriter(h,fieldnames=cols);w.writeheader()
 for r in rows:
  rid=r['record_id'];i=ident[rid]; e=ev[rid]
  recovered={a['doi'] for a in e if a['status']=='DOI confirmado por título, autor e ano' and a['doi']}
  d=r['doi']; state=i['estado_identidade'];origin=i['origem']
  if d and recovered and recovered!={d}:state='evidências de DOI em conflito; não confirmar'
  elif not d and len(recovered)==1:
   d=next(iter(recovered));state='DOI recuperado e confirmado';origin='; '.join(sorted({a['agencia'] for a in e if a['doi']==d and a['status']=='DOI confirmado por título, autor e ano'}))
  elif not d and len(recovered)>1:state='DOIs concorrentes; não confirmar'
  elif not d and e:
   finished=[x for x in e if x['status'].startswith('sem correspondência')]
   state='sem DOI confirmado após busca delimitada' if finished else 'DOI ainda não confirmado; evidência insuficiente'
  elif not d and not e and not all(r.get(k) for k in ['title','authors','publication_year']):state='sem DOI e sem metadados mínimos para comparação'
  elif not d and not e:state='sem DOI; recuperação ainda não executada'
  stats[state]+=1
  w.writerow(r|dict(doi_documentado=d if state in ('DOI e título confirmado','DOI confirmado por título principal, autoria, ano e veículo','DOI recuperado e confirmado') else '',status_doi=state,fonte_validacao_doi=origin,evidencia_status_doi_json=json.dumps(e,ensure_ascii=False),decisao_pesquisador='',motivo_pesquisador=''))
print(json.dumps(stats,ensure_ascii=False))
