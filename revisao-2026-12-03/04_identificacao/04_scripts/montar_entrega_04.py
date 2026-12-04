"""Empacota a base privada auditada sem credenciais, brutos em volumes independentes."""
import csv,hashlib,json,sys,zipfile
from pathlib import Path
from collections import Counter
p,out=map(Path,sys.argv[1:]);out.mkdir(parents=True,exist_ok=False)
def J(f):return json.loads(f.read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
base=p/'base';qa=J(p/'prontidao.json');counts=J(base/'04_prisma_contagens.json')
v=J(p/'verificacao_estrutura.json');a=J(p/'resumo_adjudicacao.json')
assert qa['verificacao_final_possivel'] and qa['pares_sem_disposicao']==0 and qa['dois_sem_resultado']==0
assert qa['ocorrencias']==counts['ocorrencias_consolidadas']==v['ocorrencias']
assert qa['relatos']==v['unicos']==counts['registros_unicos_provisorios']
assert qa['ocorrencias']-qa['relatos']==counts['duplicatas_removidas']==v['duplicatas']
assert all(counts[k] is None for k in ['triados','incluidos','excluidos_titulo_resumo','textos_avaliados'])
with (base/'04_base_operacional_e_status_doi.csv').open(encoding='utf-8-sig',newline='') as f:
 r=csv.DictReader(f);fields=r.fieldnames; rows=list(r)
good=[r for r in rows if r['doi_documentado']];alerts=[r for r in rows if not r['doi_documentado']]
assert len(good)+len(alerts)==qa['relatos']
assert all(not r['decisao_pesquisador'] for r in rows)
def outcsv(name,data):
 with (out/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(data)
outcsv('04_fila_doi_confirmado.csv',good);outcsv('04_registros_com_alerta_de_doi.csv',alerts)
counts['estado']='identificação auditada e congelada; sem triagem'
counts['registros_unicos']=counts.pop('registros_unicos_provisorios');counts['relatos_com_doi_confirmado']=len(good);counts['relatos_com_alerta_doi']=len(alerts)
counts['protocolo_busca_commit']='43cfc7825456592dae265dfd4a529538d1e2987a'
(out/'04_prisma_contagens.json').write_text(json.dumps(counts,ensure_ascii=False,indent=2)+'\n')
flow=f'''flowchart TD
    A["Bases bibliográficas: {counts['identificados_bases']} ocorrências"] --> C["Identificação total: {qa['ocorrencias']}"]
    B["Busca por citações: {counts['identificados_citacoes']} ocorrências"] --> C
    C --> D["Duplicatas removidas: {v['duplicatas']}"]
    C --> E["Relatos bibliográficos únicos: {qa['relatos']}"]
    E --> F["Triagem: ainda não iniciada"]
'''
(out/'04_prisma_inicial.mmd').write_text(flow)
report=f"""# Etapa 04: identificação auditada e congelada

{qa['ocorrencias']} ocorrências = {v['duplicatas']} remoções por duplicação + {qa['relatos']} relatos únicos. Foram auditados {v['rotas']} fluxos e {v['brutos']} arquivos brutos de identificação. Todos os {qa['dois_distintos']} DOIs declarados receberam uma disposição bibliográfica, sem tratar DOI ausente ou divergente como exclusão automática. {len(good)} relatos têm DOI confirmado e {len(alerts)} permanecem no inventário com alerta. Foram registradas {a.get('relatos_mesmo_estudo',0)} decisões com vínculo de versão ou publicação relacionada; {a.get('sem_fusao_evidencia_insuficiente',0)} hipóteses foram encerradas conservadoramente sem fusão. Zero pares ficaram sem disposição. Não houve triagem nem decisão de elegibilidade.

`04_fila_doi_confirmado.csv` e `04_registros_com_alerta_de_doi.csv` são visões distintas da mesma base, não novos denominadores. Os 29 itens estão no checklist público. Recuperação de DOI ausente usou conferência de brutos, correspondência local e buscas delimitadas por título, autoria e ano em catálogos públicos, incluindo DataCite e verificações auxiliares em Crossref e Europe PMC. Correspondência inconclusiva não prova que o DOI inexiste. A revisão pode perder registros sem DOI verificável. O pesquisador toma e registra a decisão na fase seguinte.
"""
(out/'04_relatorio_reconciliacao.md').write_text(report)
root=p.parent
data=[]
for f in base.glob('*'):
 if f.is_file() and f.name not in {'04_prisma_contagens.json','04_prisma_inicial.mmd','04_relatorio_reconciliacao.md'}:data.append((f,f.name))
for n in ['04_prisma_contagens.json','04_prisma_inicial.mmd','04_relatorio_reconciliacao.md','04_fila_doi_confirmado.csv','04_registros_com_alerta_de_doi.csv']:
 data.append((out/n,n))
for f in p.glob('*.json'):data.append((f,'04_evidencia_auditoria/'+f.name))
for f in (p/'pares').glob('*.csv'):data.append((f,'04_evidencia_auditoria/'+f.name))
scripts=['verificar_base_unificada.py','verificar_doi_em_lotes.py','verificar_doi_datacite_em_lotes.py','combinar_registros_doi.py','adjudicar_pares_conservador.py','classificar_identidade_doi.py','vincular_versoes_por_doi.py','recuperar_doi_ausente.py','recuperar_doi_epmc.py','recuperar_doi_datacite.py','procurar_doi_nos_brutos.py','consolidar_recuperacao_multifonte.py','verificar_prontidao_04.py','auditar_recorte_04.sh','montar_entrega_04.py']
for n in scripts:data.append((root/n,'04_scripts/'+n))
for n in ('reconciliar.py','coletar_citacoes.py','verificar_dois.py'):
 data.append((root/'snapshot/04_identificacao/04_scripts'/n,'04_scripts/snapshot/04_identificacao/04_scripts/'+n))
for n in ('coletar.py','preparar_fila.py','03_strings_busca.json'):
 data.append((root/'snapshot/03_coleta'/n,'04_scripts/snapshot/03_coleta/'+n))
for folder in ('busca_formal','citacoes_contextuais_formais'):
 source=root/folder
 for f in source.rglob('*'):
  if f.is_file() and f.name in {'execucao.json','execucao_citacoes.json','manifesto.json','ocorrencias.csv','sem_referencias.json'}:
   data.append((f,'04_evidencia_auditoria/'+folder+'/'+str(f.relative_to(source))))
def archive(name,entries):
 fn=out/name
 with zipfile.ZipFile(fn,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
  for f,n in entries:z.write(f,n)
 with zipfile.ZipFile(fn) as z:
  assert z.testzip() is None and len(z.namelist())==len(set(z.namelist()))==len(entries)
 return fn.stat().st_size
archives={}
archives['Etapa_04_base_auditada.zip']=archive('Etapa_04_base_auditada.zip',data)
manifest=J(base/'04_manifesto_sha256.json'); groups=[];b=[];n=0
raw=base/'04_raw_search_results'
for name,m in sorted(manifest.items()):
 f=raw/name;payload=f.read_bytes();assert len(payload)==m['bytes'] and sha(payload)==m['sha256']
 if n+len(payload)>44*2**20 and b:groups.append(b);b=[];n=0
 b.append((f,'04_raw_search_results/'+name));n+=len(payload)
if b:groups.append(b)
for i,g in enumerate(groups,1):
 name=f'Etapa_04_brutos_{i:02d}.zip';archives[name]=archive(name,g)
catalog=J(p/'catalogo_doi.json'); rawdoi=root/'auditoria_doi_formal/respostas_doi'; refs={}
for v in catalog.values():
 for x in v.get('attempts',[]):
  n=x.get('raw_file')
  if n:
   assert Path(n).name==n;refs[n]=x['sha256']
for n,k in refs.items():assert sha((rawdoi/n).read_bytes())==k
files=[(rawdoi/n,'auditoria_doi_formal/respostas_doi/'+n) for n in sorted(refs)]
maps={r['sha256'] for r in rows if r.get('evidencia_status_doi_json') for r in json.loads(r['evidencia_status_doi_json']) if r.get('sha256')}
for folder in ['recuperacao_epmc_doi','recuperacao_datacite_doi','recuperacao_doi_ausente_unificada']:
 for f in sorted((root/folder/'respostas').glob('*.json')):
  if sha(f.read_bytes()) in maps:files.append((f,folder+'/respostas/'+f.name))
archives['Etapa_04_evidencia_Doi.zip']=archive('Etapa_04_evidencia_Doi.zip',files)
(out/'inventario_entrega.json').write_text(json.dumps({'arquivos_bytes':archives,'qtde_doi_confirmado':len(good),'qtde_alertas_doi':len(alerts),'sha256':{n:sha((out/n).read_bytes()) for n in archives}},indent=2,ensure_ascii=False)+'\n')
print(json.dumps(archives,ensure_ascii=False))
