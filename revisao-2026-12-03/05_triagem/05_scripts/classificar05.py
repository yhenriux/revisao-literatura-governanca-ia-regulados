"""Prioriza leitura, não implementa revisão humana ou decisão formal.
Sem classificador semântico treinado. As propostas exclusivas dependem de
tipo documental confirmado no catálogo, não de ausência de termos.
"""
import csv,hashlib,json,re,sys
from collections import Counter
from datetime import datetime,timezone
from pathlib import Path
from recuperar05 import read,write,clean,js,sha
from conciliar_identidades05 import run as identities

patterns={
 'llm':r'\b(?:large language models?|large[- ]scale language models?|LLMs?|GPT[-– ]?[345]\w*|ChatGPT|Claude|DeepSeek|Gemini|LLaMA|modelos? de linguagem de grande porte|modelos? de lenguaje de gran tama[ñn]o)\b',
 'interaction':r'\b(?:chatbots?|conversati\w+|chat[- ]based|dialogu?e|virtual assistants?|question.answering|human.ai interaction|patient.facing|assistentes? virtuais|intera[cç][ãa]o|di[aá]logo)\b',
 'governance':r'\b(?:audit\w*|regulat\w+|governan\w*|accountab\w*|supervis\w+|safety|compliance|risk assessment|risk management|oversight|safeguards?|guardrails?|transparen\w+|bias|fairness|privacy|evaluation|avalia[cç][aã]o|riesgo|privacidad)\b',
 'regime':r'\b(?:GDPR|HIPAA|LGPD|AI Act|MiFID|FCA|FDA|NICE|ANVISA|BACEN|Basel|duty of care|regulatory requirements?|data protection laws?|consumer protection|medical device regulations?|regulatory compliance|regulatory frameworks?|clinical guidelines?|patient safety legislation|prote[cç][ãa]o de dados|protecci[oó]n de datos|exig[eê]ncias regulat[oó]rias)\b',
 'evaluation':r'\b(?:evaluat\w+|test\w*|benchmark\w*|experiment\w*|interviews?|surveys?|case stud\w+|validat\w+|field stud\w+|observational|assessment|avalia[cç][aã]o|evaluaci[oó]n)\b',
 'health':r'\b(?:health\w*|clinical|patients?|hospital\w*|medical|sa[úu]de|salud)\b',
 'finance':r'\b(?:financ\w+|bank\w*|credit|banc[oa]\w*|pagamento\w*|payments?)\b',
 'insurance':r'\b(?:insur\w+|underwriting|seguros?|sinistro\w*)\b',
 'public':r'\b(?:government\w*|public (?:administration|sector|services?)|e-government|judicial|governmental|setor p[úu]blico|administra[cç][ãa]o p[úu]blica|administraci[oó]n p[úu]blica)\b',
 'version':r'\b(?:published (?:in|version)|version of record|peer.reviewed version|full paper|vers[ãa]o publicada)\b'
}
rx={k:re.compile(v,re.I) for k,v in patterns.items()}
types={
 'dataset':{'dataset'},
 'book':{'book','monograph'},
 'book-chapter':{'book-chapter'},
 'dissertation':{'dissertation'},
 'peer-review':{'peer-review'},
 'journal-issue':{'paratext','journal-issue'}
}
labels={'llm':'LLM','interaction':'interação conversacional','governance':'mecanismo ou avaliação de governança','regime':'nexo regulatório'}
slots=('llm','interaction','governance','regime')

def excerpts(title,a):
 segments=[('título',title)]+[('resumo',s) for s in re.split(r'(?<=[.!?])\s+|\n+',a) if s]
 out={}
 for key,pat in rx.items():
  for loc,s in segments:
   m=pat.search(s)
   if m:
    f=max(0,m.start()-95); t=min(len(s),m.end()+120)
    out[key]={'campo':loc,'trecho':s[f:t],'marcador':m.group()}
    break
 return out

def classify(r,now):
 t,a=clean(r['title']),clean(r['abstract'])
 x=excerpts(t,a); cat=r['type_confirmed'];orig=r['document_type'].lower()
 secondary=bool(re.search(r'\b(preprint|review|study-registration|editorial|letter|book.chapter|conference.abstract)\b',orig,re.I))
 strong_secondary=bool(re.search(r'\b(?:this (?:systematic|scoping|narrative) review|this (?:study )?protocol|this (?:book )?chapter|we conducted a (?:systematic|scoping) review)\b',a,re.I))
 conference_series=bool(re.search(r'lecture notes in|proceedings|ana(is|les) |conference|symposium|actas',r.get('journal',''),re.I))
 flags=[];sec=[k for k in ('health','finance','insurance','public') if k in x]
 found=[labels[k] for k in slots if k in x]; missing=[labels[k] for k in slots if k not in x]
 cohere=bool(rx['governance'].search(a) and any(rx['governance'].search(s) and rx['regime'].search(s) for s in re.split(r'(?<=[.!?])\s+',a)))
 criterion=''
 if not t or not a or not r['doi_documentado']:
  gaps=[n for v,n in ((t,'título'),(a,'resumo'),(r['doi_documentado'],'DOI confirmado')) if not v]
  status='metadados_insuficientes';why='Falta '+', '.join(gaps)+'. Preservar até recuperar ou adjudicar; nenhum critério de exclusão inferido.'
  flags.extend('lacuna:'+g for g in gaps)
 elif cat in types and orig in types[cat] and 'version' not in x and not conference_series:
  status='exclusao_proposta';criterion='CE-05'
  why=f'O catálogo DOI registra o tipo {cat} e a fonte de identificação registra {r["document_type"]}. Confirmar que o relato não é artigo de periódico nem trabalho completo em anais, ou que não há vínculo a versão distinta elegível.'
  flags.append('confirmar_tipo_e_versao')
 elif all(k in x for k in slots) and cohere:
  status='potencialmente_elegivel'
  why='Há indícios textuais de LLM, interação, governança e regime; a governança e o regime aparecem juntos em trecho do resumo. Confirmar que os quatro elementos descrevem o mesmo objeto, não apenas o contexto.'
 else:
  status='incerto'
  why=('Marcadores encontrados: '+', '.join(found)+'. ' if found else 'Não foram localizados marcadores inequívocos nas regras usadas. ')+('É preciso verificar '+', '.join(missing)+'. ' if missing else '')+'A leitura humana deve conferir o papel material do LLM, o nexo e o tipo de evidência; ausência de termo não é exclusão.'
 if cat and orig!=cat:
  # A marca é apenas sinal para conferência; muitas classificações diferem entre catálogos.
  flags.append('rótulos_catalográficos_distintos')
 if status=='potencialmente_elegivel' and ('evaluation' not in x or len(sec)==0 or secondary or strong_secondary):
  flags.append('prioridade_confirmar_tipo_de_evidencia')
  status='incerto'
  why+=' A segunda passagem sinalizou avaliação, setor ou tipo de publicação não suficientemente claro para priorizar; o caso foi preservado.'
 if secondary or strong_secondary:flags.append('verificar_tipo_contextual_e_versao')
 if conference_series and cat=='book-chapter':flags.append('investigar_capitulo_em_anais')
 if status!='exclusao_proposta' and 'version' in x: flags.append('possivel_relato_relacionado')
 if r['publication_year'].isdigit() and not 2020<=int(r['publication_year'])<=2026:flags.append('verificar_primeira_publicacao_fora_da_janela')
 rqs=[rq for flag,rq in (('governance','RQ1'),('regime','RQ3'),('evaluation','RQ4')) if flag in x]
 exempl={k:v for k,v in x.items() if k in slots or k=='evaluation'}
 if not exempl:exempl={'inicio':{'campo':'título ou resumo','trecho':(t or a)[:210]}}
 return dict(record_id=r['record_id'],title=t,doi=r['doi_documentado'],abstract=a,document_type=r['document_type'],publication_year=r['publication_year'],source_databases=r['source_databases'],record_url=r['record_url'],status_doi=r['status_doi'],suggested_decision=status,criterion_suggested=criterion,suggested_rationale=why,evidence_json=json.dumps(exempl,ensure_ascii=False),catalog_type=cat,catalog_evidence=r['type_source'],sector_hints=';'.join(sec),rq_hints=';'.join(rqs),quality_flags=';'.join(flags),proposal_author='triagem computacional por regras (script elaborado com assistência de IA)',proposal_date=now,screening_decision='',criterion_id='',decision_rationale='',reviewer_id='',decision_date='',ai_assistance='sim, suporte ao desenvolvimento das regras; piloto qualitativo separado',verification_status='pendente_pesquisador')

def run(p,cal):
 base=read(p/'05_base_metadados_consolidada.csv')
 pilot=read(cal/'05_triagem_piloto.csv');pilotids={r['record_id'] for r in pilot}
 orig_prisma=json.loads((cal/'05_prisma_atualizado.json').read_text())
 now=datetime.now(timezone.utc).isoformat()
 aliases=identities(base,p)
 rows=[classify(r,now) for r in base]
 for r in rows:
  r['canonical_record_id']=aliases.get(r['record_id'],r['record_id'])
  if r['record_id'] in aliases:
   r.update(suggested_decision='duplicata_administrativa', criterion_suggested='',suggested_rationale='Mesmo relato bibliográfico; decisão formal apenas no ID canônico.',verification_status='vinculado_a_canonico')
 allids={r['record_id'] for r in rows}
 assert len(allids)==len(rows)==5316 and pilotids<=allids and len(pilotids)==30
 assert orig_prisma['identificados_bases']+orig_prisma['identificados_citacoes']-orig_prisma['duplicatas_removidas']==len(rows)
 cats=Counter(r['suggested_decision'] for r in rows)
 assert sum(cats.values())==len(rows)
 assert len({r['doi'] for r in rows if r['doi']})==sum(bool(r['doi']) for r in rows if r['record_id'] not in aliases)
 assert not (pilotids & set(aliases)), 'A amostra cega inclui aliases; preservar e registrar impacto antes de continuar.'
 for r in rows:
  assert r['evidence_json'] and not r['screening_decision'] and not r['reviewer_id']
  if r['suggested_decision']=='exclusao_proposta':assert r['catalog_type'] and r['catalog_evidence'] and r['criterion_suggested']=='CE-05' and r['doi']
 blind=[]
 for r in rows:
  if r['record_id'] in pilotids:
   r=dict(r)
   for k in ('suggested_decision','criterion_suggested','suggested_rationale','evidence_json','catalog_type','catalog_evidence','sector_hints','rq_hints','quality_flags','proposal_author','proposal_date'):r[k]=''
   r['verification_status']='piloto_cego_pendente'
  blind.append(r)
 write(p/'05_triagem_todos_registros.csv',blind)
 write(p/'05_propostas_reservadas_calibracao.csv',[r for r in rows if r['record_id'] in pilotids])
 excl=[r for r in blind if r['suggested_decision']=='exclusao_proposta']
 write(p/'05_validacao_exclusoes.csv',excl,[*rows[0]])
 suspect=[r for r in blind if r['suggested_decision']=='metadados_insuficientes']
 write(p/'05_casos_inconclusivos.csv',suspect,[*rows[0]])
 f=['record_id','screening_decision','criterion_id','decision_rationale','reviewer_id','decision_date','ai_assistance','verification_status']
 for file in ('05_registros_excluidos.csv','05_registros_elegibilidade.csv'):write(p/file,[],f)
 qa=[]
 for r in blind:
  if r['record_id'] in pilotids:continue
  h=sha(('CGCF-QA-05-2026-12-04:'+r['record_id']).encode())
  qa.append(dict(record_id=r['record_id'],sources=r['source_databases'],sector_hints=r['sector_hints'],decision_hint=r['suggested_decision'],flags=r['quality_flags'],hash_selection=h,review_status='amostra para leitura humana; verificações automáticas de estrutura executadas'))
 # Desenho estratificado: selecionar até 3 casos por categoria x origem x setor.
 selected={}
 subs=('OpenAlex','Europe PMC','PubMed','DOAJ','citação')
 for d in sorted(set(cats)-{'duplicata_administrativa'}):
  for s in subs+('qualquer',):
   for sector in ('health','finance','insurance','public','qualquer'):
    gr=[r for r in qa if r['decision_hint']==d and (s=='qualquer' or s.lower() in r['sources'].lower()) and (sector=='qualquer' or sector in r['sector_hints'].split(';'))]
    for r in sorted(gr,key=lambda z:z['hash_selection'])[:3]:selected[r['record_id']]=r
 actual=Counter(r['suggested_decision'] or 'piloto_cego' for r in blind)
 notes_path=Path(__file__).parent/'notas_qa.csv'
 notes={r['record_id']:r['avaliacao_assistida_amostral'] for r in read(notes_path)} if notes_path.exists() else {}
 assert not (set(notes)&pilotids)
 for row in selected.values():row['nota_leitura_assistida']=''
 for item in qa:
  if item['record_id'] in notes:
   item['nota_leitura_assistida']=notes[item['record_id']]
   item['review_status']='leitura amostral assistida; pendente confirmação do pesquisador'
   selected[item['record_id']]=item
 write(p/'05_auditoria_qualidade.csv',list(selected.values()))
 orig_prisma['reconciliacao_pre_triagem']={'ids_recebidos_etapa04':len(rows),'grupos_doi':len(set(aliases.values())),'ajuste_duplicatas':len(aliases),'duplicatas_totais_ajustadas':orig_prisma['duplicatas_removidas']+len(aliases),'ids_canonicos':len(rows)-len(aliases),'canônicos_com_doi':len({r['doi'] for r in rows if r['doi']}),'escopo':'IDs originais preservados; nenhum excluído por elegibilidade'}
 assert orig_prisma['ocorrencias_consolidadas']-orig_prisma['reconciliacao_pre_triagem']['duplicatas_totais_ajustadas']==len(rows)-len(aliases)
 orig_prisma.update(registros_unicos=len(rows)-len(aliases),registrados_para_triagem=len(rows)-len(aliases),
  relatos_com_doi_confirmado=len({r['doi'] for r in rows if r['doi']}),
  relatos_com_alerta_doi=sum(not r['doi'] for r in rows),duplicatas_removidas=orig_prisma['duplicatas_removidas']+len(aliases))
 orig_prisma.update(estado='Etapa 05 aberta; enriquecimento e priorização concluídos; triagem formal não iniciada',sem_decisao=len(rows)-len(aliases),piloto_decisoes_registradas=0)
 orig_prisma['fila_computacional_nao_prisma']=dict(actual)|{'total_processados':len(rows),'amostra_qa_selecionada':len(selected),'leitura_qualitativa_assistida_amostral':len(notes)}
 orig_prisma['enriquecimento_etapa05']=json.loads((p/'05_metadados_contagens.json').read_text())
 js(p/'05_prisma_atualizado.json',orig_prisma)
 print(json.dumps(orig_prisma['fila_computacional_nao_prisma'],ensure_ascii=False),flush=True)

if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
