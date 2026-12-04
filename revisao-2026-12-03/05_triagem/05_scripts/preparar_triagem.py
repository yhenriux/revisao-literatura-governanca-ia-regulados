"""Importa o snapshot aceito e separa decisões de triagem de pistas léxicas."""
from pathlib import Path
from collections import Counter
from html import unescape
import argparse,csv,hashlib,json,re,unicodedata
RULE='S05-CAL-01'
SNAPSHOT='ca99d97014141a4190b83c1a6b3eb7d204b4b565'
SEED='CGCF-S05-2026-12-03-CAL-01'
def rs(p): 
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def csvout(p,fields,rows):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
def write(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def norm(s):return ' '.join(re.sub(r'<[^>]+>',' ',unescape(s or '')).split())
def fold(s):return ''.join(c for c in unicodedata.normalize('NFKD',norm(s).casefold()) if not unicodedata.combining(c))
def absent(s):return fold(s).strip('.[]() ') in {'','no abstract','abstract unavailable','abstract not available','sem resumo','resumo indisponivel','sin resumen','no abstract available','n/a'}
def shape(s):
 if not s:return ''
 s=str(s)
 return "'"+s if s.lstrip()[:1] in {'=','+','-','@','\t','\r'} else s
terms={k:re.compile(v,re.I) for k,v in {
 'llm':r'\b(llms?|large language models?|modelos? (grandes? )?de linguagem|modelos? (grandes? )?de lenguaje|gpt(?:[- ]?\d)?|chatgpt|generative ai|ia generativa|genai|llama|claude|gemini)\b',
 'conversa':r'\b(chatbots?|conversati\w+|conversacio\w+|dialog(?:ue|o)\w*|virtual assistant\w*|asistent\w* virtual\w*|assistent\w* virtua\w*|patient[- ]facing chatbot)\b',
 'governanca':r'\b(govern\w+|accountab\w+|audit\w+|oversight|safeguard\w*|privacy|privacidade|privacidad|regulat\w+|regula\w+|compliance|supervis\w+|model risk|consent\w*|governance|gestao de risco|seguranca|safety)\b',
 'saude':r'\b(health(?:care)?|clinical|patient\w*|medic\w+|hospital\w*|saude|salud|clinica\w*)\b',
 'financas':r'\b(bank\w*|banc\w*|finance|financial|financ\w*|credit\w*|fintech)\b',
 'seguros':r'\b(insur\w+|seguros?|underwrit\w*)\b',
 'setor_publico':r'\b(governments?|governmental|public sector|public administration|public services|administracao publica|administracion publica|servicos publicos|e-government)\b'}.items()}
def detect(r):
 t=fold(r['title']+' '+(r['abstract'] if not absent(r['abstract']) else ''))
 hits={k:m.search(t) for k,m in terms.items()}
 flags=[k for k,m in hits.items() if m]; contexts=[k for k in ('saude','financas','seguros','setor_publico') if hits[k]]
 if absent(r['abstract']) or not r['doi_documentado']: label='fronteira'
 elif all(hits[k] for k in ('llm','conversa','governanca')) and contexts:label='provavel'
 elif sum(bool(hits[k]) for k in ('llm','conversa','governanca'))<=1:label='improvavel'
 else:label='fronteira'
 return label,flags,contexts,{k:m.group(0) for k,m in hits.items() if m}
def key(r):return hashlib.sha256((SEED+'|'+r['record_id']).encode()).hexdigest()
def sample(rows,features):
 chosen=[]
 for stratum in ('provavel','fronteira','improvavel'):
  pool=sorted((r for r in rows if features[r['record_id']][0]==stratum),key=key)
  needs=[lambda r,k=k:k in features[r['record_id']][2] for k in ('saude','financas','seguros','setor_publico')]
  if stratum=='fronteira':needs=[lambda r:absent(r['abstract']),lambda r:not r['doi_documentado'],lambda r:absent(r['abstract']),lambda r:not r['doi_documentado']]+needs
  selection=[]
  for test in needs:
   item=next((r for r in pool if r not in selection and test(r)),None)
   if item:selection.append(item)
  for item in pool:
   if len(selection)==10:break
   if item not in selection:selection.append(item)
  assert len(selection)==10, stratum
  chosen.extend(selection)
 return sorted(chosen,key=key)
DEC=['screening_decision','criterion_id','decision_rationale','reviewer_id','decision_date','ai_assistance','verification_status']
META=['record_id','title','abstract','publication_year','doi_documentado','record_url','journal','authors','document_type','source_databases','status_doi','estado_resumo','fila_origem']
DECISIONS=['potencialmente_elegivel','excluido','incerto','metadados_insuficientes']
def run(infile,prisma,out):
 p=json.loads(prisma.read_text());rows=rs(infile);assert len(rows)==p['registros_unicos']==5316
 ids={r['record_id'] for r in rows};assert len(ids)==len(rows) and '' not in ids
 assert all(not r['decisao_pesquisador'] and not r['eligibility_decision'] for r in rows)
 assert sum(bool(r['doi_documentado']) for r in rows)==p['relatos_com_doi_confirmado']
 assert sum(not r['doi_documentado'] for r in rows)==p['relatos_com_alerta_doi']
 assert all(p[k] is None for k in ('triados','incluidos','excluidos_titulo_resumo'))
 assert all(len(r['abstract'])<=32767 for r in rows), 'Resumo supera célula de planilha; manter no CSV e sinalizar'
 out.mkdir(parents=True,exist_ok=False)
 ft={r['record_id']:detect(r) for r in rows};picked=sample(rows,ft)
 pids={r['record_id']:i for i,r in enumerate(picked,1)}
 def projected(r):
  m={k:shape(r.get(k,'')) for k in META}
  m.update({k:'' for k in DEC},estado_resumo='ausente' if absent(r['abstract']) else 'presente',fila_origem='DOI confirmado' if r['doi_documentado'] else 'alerta DOI', verification_status='pendente')
  return m
 csvout(out/'05_triagem_todos_registros.csv',META+DEC,[projected(r) for r in rows])
 csvout(out/'05_triagem_piloto.csv',['piloto_id']+META+DEC,[dict(projected(r),piloto_id=f'CAL-{pids[r["record_id"]]:02}') for r in picked])
 aux=[]
 for r in picked:
  label,flags,contexts,evidence=ft[r['record_id']]
  aux.append(dict(piloto_id=f'CAL-{pids[r["record_id"]]:02}',record_id=r['record_id'],estrato=label,marcadores='; '.join(flags),setores='; '.join(contexts),evidencia_lexica=json.dumps(evidence,ensure_ascii=False),estado_ferramenta='marcadores executados; nenhuma sugestão é uma decisão'))
 csvout(out/'05_calibracao_marcas_reservadas.csv',list(aux[0]),aux)
 for f in ['05_registros_excluidos.csv','05_registros_elegibilidade.csv','05_casos_inconclusivos.csv']:
  csvout(out/f, ['record_id']+DEC,[])
 p.update(estado='Etapa 05 aberta; revisão humana não iniciada',registrados_para_triagem=len(rows),triados=0,excluidos_titulo_resumo=0,encaminhados_texto_integral=0,metadados_pendentes_de_decisao=0,sem_decisao=len(rows),piloto_decisoes_registradas=0)
 write(out/'05_prisma_atualizado.json',p)
 a=dict(base_sha256=sha(infile),contagens_etapa04_sha256=sha(prisma),git_aceite=SNAPSHOT,registros=len(rows),ids_unicos=len(ids),sem_titulo=sum(not norm(r['title']) for r in rows),sem_resumo=sum(absent(r['abstract']) for r in rows),alerta_doi=sum(not r['doi_documentado'] for r in rows),resumo_ausente_e_alerta_doi=sum(absent(r['abstract']) and not r['doi_documentado'] for r in rows),regra=RULE,semente=SEED,estratos_populacao=Counter(x[0] for x in ft.values()),estratos_piloto=Counter(ft[r['record_id']][0] for r in picked),piloto_sem_resumo=sum(absent(r['abstract']) for r in picked),piloto_alerta_doi=sum(not r['doi_documentado'] for r in picked),execucao='Marcadores lexicais determinísticos. IA auxiliou a preparar manual e código, não tomou decisões.',decisoes_humanas=0)
 write(out/'05_mapa_integridade_e_calibracao.json',a);print(json.dumps(a,ensure_ascii=False))
if __name__=='__main__':
 p=argparse.ArgumentParser()
 for arg in ('entrada','prisma','saida'):p.add_argument('--'+arg,type=Path,required=True)
 a=p.parse_args();run(a.entrada,a.prisma,a.saida)
