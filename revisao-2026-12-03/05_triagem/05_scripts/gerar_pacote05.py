"""Relatórios derivados da matriz e pacote privado, sem dados nos arquivos públicos."""
import json,subprocess,sys,zipfile
from collections import Counter
from pathlib import Path
from recuperar05 import read,write,js,sha
from openpyxl import Workbook
from openpyxl.styles import Font,Alignment,PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

p,cal=map(Path,sys.argv[1:3])
out=p.parent/'publico';out.mkdir(exist_ok=True)
for file in ('05_prisma_atualizado.json','05_metadados_contagens.json'):(out/file).write_bytes((p/file).read_bytes())
data=json.loads((p/'05_prisma_atualizado.json').read_text());m=data['enriquecimento_etapa05'];c=data['fila_computacional_nao_prisma']; ajuste=data['reconciliacao_pre_triagem']; canon=ajuste['ids_canonicos']
old=read(cal/'05_checklist.csv');old=[dict(r) for r in old]
N=len(read(p/'05_auditoria_metadados.csv'));v=m['doi_documentado']['ausentes_depois'];rr=m['abstract']['recuperados'];tr=m['title']['recuperados']
e=c.get('exclusao_proposta',0)
old[1].update(estado='verificado',evidencia=f'Auditoria por ID e catálogo; {tr} títulos e {rr} resumos recuperados')
old[2].update(estado='verificado',evidencia=f'515 ausentes de origem; {515-rr} permanecem sem resumo')
old[11].update(estado='parcial',evidencia='5.316 relatos processados por regras; aplicação humana e leitura qualitativa integral pendentes')
old[12].update(estado='parcial',evidencia='Matriz de sinais e trechos; relevância científica não adjudicada')
old[14].update(estado='parcial',evidencia=f'{e} propostas não cegas fundamentadas por tipo bibliográfico; sem exclusões formais')
old[15].update(estado='parcial',evidencia='Propostas de priorização registradas, sem encaminhamento formal')
old[16].update(estado='parcial',evidencia='Dossiê de metadados e fila de recuperação; disposições formais pendentes')
old[18].update(estado='verificado',evidencia='Regras, evidências e autoria das sugestões separadas das decisões humanas')
old[20].update(estado='parcial',evidencia=f'Contagens, IDs, DOIs e pré-condições de exclusão checados; amostra de {c["amostra_qa_selecionada"]} para auditoria de conteúdo')
old[21].update(estado='parcial',evidencia='Verificações de conflito de DOI e tipo executadas; confronto com decisões humanas pendente')
old[22].update(estado='parcial',evidencia='Conciliação da identificação e filas computacionais; disposições humanas pendentes')
old[23].update(estado='parcial',evidencia='Fluxo PRISMA atualizado com contagens atuais; triagem formal ainda tem N=0')
write(out/'05_checklist_final.csv',old)
counts=Counter(r['estado'] for r in old)
s='\n'.join(f'- {k}: {v}' for k,v in counts.items())
fila='\n'.join(f'- {k.replace("_"," ")}: {v}' for k,v in c.items() if k not in ('total_processados','amostra_qa_selecionada','leitura_qualitativa_assistida_amostral'))
rec=m['consultas_por_registro']
report=f"""# Etapa 05 | Fechamento ainda pendente

**Escopo executado:** enriquecimento de metadados, priorização computacional integral e auditoria estrutural. Não equivale a leitura qualitativa completa, a triagem formal, nem a decisões verificadas de elegibilidade.

## Reconciliação

7.209 ocorrências de bases + 228 de citações = 7.437 ocorrências. Após as 2.121 remoções da Etapa 04 foram recebidos **5.316 IDs**. A auditoria de pré-triagem vinculou **13 IDs redundantes em 12 grupos de DOI**, conferindo título, autoria, ano e veículo e preservando cada ocorrência. O novo balanço é **7.437 - 2.134 = {format(canon, ',').replace(',', '.')} relatos canônicos** para decisão. As 13 remoções são duplicatas, não exclusões científicas. Não se reescreveu o snapshot de origem. **0 decisões formais, 0 exclusões e 0 encaminhamentos formais**. A Etapa 06 não foi liberada.

## Metadados

Foram examinadas {N} linhas com pelo menos um alerta inicial, abrangendo todos os 575 alertas de DOI. O procedimento cruza ocorrências da mesma publicação, retornos previamente preservados, respostas Europe PMC e lote PubMed pelo PMID. O DOI só é propagado com vínculo independente suficiente e sem já estar associado a outro relato da base.

| Campo | Ausentes na entrada | Recuperados | Ausentes ou sem confirmação agora |
|---|---:|---:|---:|
| Título | 3 | {tr} | {3-tr} |
| Resumo | 515 | {rr} | {515-rr} |
| DOI confirmado | 575 | {575-v} | {v} |

Europe PMC: {rec.get('consultas_recebidas',0)} avaliações por registro com resposta completa e {rec.get('consultas_falhas_ou_incompletas',0)} com falha ou incompletude; um registro pode corresponder a mais de uma consulta. Falha de consulta não implica ausência. PubMed inclui recursos de Bookshelf: quando recuperado pelo identificador, o título do recurso não o torna artigo primário elegível. Nenhuma identidade duvidosa foi forçada, e nenhuma linha foi perdida. Foram preservados dossiês por ID e hashes dos arquivos brutos consultados. Resumos originais e revisados não são redistribuídos no repositório público.

## Calibração, processamento e qualidade

Os 30 relatos da calibração continuam cegos. Passagem assistida inicial realizada; **0/30 avaliações humanas recebidas**. Não foi possível estimar erros, concluir a calibração ou alterar critérios com base nela. As regras das filas são provisórias até essa comparação.

As 5.316 linhas foram processadas por regras documentadas para sinalizar evidência textual, lacunas e tipos documentais. Propostas de exclusão exigem DOI confirmado e concordância de tipo entre catálogo e fonte, não ausência de palavras-chave. Indícios de LLM, governança, setor e regime não demonstram inclusão nem substituem análise de sentido do texto. A segunda passagem assistida examinou títulos e trechos de resumos de 12 relatos fora do piloto. A leitura mostrou que revisões secundárias e preprints podiam receber prioridade por força dos termos temáticos; a regra foi ajustada para preservar esses casos como incertos, e capítulos com possível vínculo a anais não recebem proposta de exclusão automática. A matriz guarda as 12 notas e uma amostra reprodutível mais ampla de {c["amostra_qa_selecionada"]} registros para auditoria. Foram verificados unicidade canônica, cobertura, pré-condições e partições. Não houve segundo avaliador independente.

**Fila de apoio (não é PRISMA):**
{fila}

## Checklist (24 controles)

{s}

A auditoria estrutural passou; a leitura científica e a verificação das exclusões continuam abertas. O pesquisador mantém as decisões formais. Para concluir, comparar primeiro as 30 decisões cegas com as sugestões reservadas, ajustar o manual se a comparação justificar, revisar as propostas por registro e resolver ou encaminhar os metadados pendentes. Só depois gerar as disposições formais e os encaminhamentos.

[Checklist](05_checklist_final.csv) · [Contagens](05_prisma_atualizado.json) · [Fluxo atual](05_prisma_flow.svg)
"""
(out/'05_relatorio_execucao.md').write_text(report,encoding='utf-8')
(out/'05_relatorio_calibracao.md').write_text("""# Calibração de títulos e resumos

Amostra intencional de 30 relatos, com 10 em cada estrato inicial. Houve passagem qualitativa assistida, sem efeito sobre a elegibilidade. Até o fechamento deste pacote não foi recebida nenhuma decisão humana do piloto.

Os rótulos do piloto foram omitidos dos materiais de leitura. Após receber as 30 primeiras avaliações humanas, comparar divergências de materialidade do LLM, nexo, tipo de publicação, justificativa e potencial exclusão indevida. Manter rastreio de ajustes nas instruções. Não extrapolar resultados da amostra para prevalência nem tratar comparação IA–pesquisador como concordância entre examinadores independentes.
""",encoding='utf-8')
dot=f"""digraph PRISMA {{
 graph [rankdir=TB, bgcolor="white", pad=.35, label="PRISMA 2020 | Identificação fechada; triagem aberta", labelloc=t, fontname="DejaVu Sans", fontsize=16];
 node [shape=box, style="rounded,filled", fillcolor="#eef5fb", color="#35516a", fontname="DejaVu Sans", fontsize=12, margin=".18,.12"];
 a [label="Bases bibliográficas\n7.209 ocorrências"]; b [label="Busca por citações\n228 ocorrências"];
 c [label="7.437 ocorrências identificadas"]; d [label="2.134 duplicatas removidas\n2.121 na Etapa 04 + 13 na auditoria pré-triagem"]; e [label="5.303 relatos canônicos\n5.316 IDs preservados no inventário"]; f [label="0 decisões formais de triagem\n5.303 aguardam disposição", fillcolor="#fff1d7"]; 
 g [label="0 excluídos formalmente\n0 encaminhados a texto integral", fillcolor="#fff1d7"];
 {{rank=same;a;b}};a->c;b->c;c->d;c->e;e->f;f->g;
}}"""
subprocess.run(['dot','-Tsvg','-o',str(out/'05_prisma_flow.svg')],input=dot,text=True,check=True)
w=Workbook();w.remove(w.active)
intro=w.create_sheet('Comece aqui');intro.append(['Etapa 05 | Lote único de avaliação']);intro.append(['Comece pelos 30 registros na aba Piloto cego. Grave as decisões sem consultar as sugestões da rodada.']);intro.append(['Devolva a planilha com o piloto preenchido. As sugestões não são decisões.']);intro.append(['“incerto” segue para leitura integral após confirmação; “metadados_insuficientes” preserva o relato.']);intro.append(['Para excluir, preencha um critério CE e o motivo com evidência. Use suas iniciais como reviewer_id e data AAAA-MM-DD.']);intro.append(['A aba Exclusoes propostas é um filtro da matriz. Faça as decisões formais só na aba Matriz, após calibração.']);intro.append(['Os 13 IDs marcados como duplicata administrativa conservam a origem. Avalie apenas seu ID canônico.']);intro.column_dimensions['A'].width=115
common=['record_id','canonical_record_id','title','doi','doi_documentado','abstract','publication_year','document_type','source_databases','record_url','screening_decision','criterion_id','decision_rationale','reviewer_id','decision_date','suggested_decision','criterion_suggested','suggested_rationale','verification_status','quality_flags']
for name,file in (('Piloto cego',cal/'05_triagem_piloto.csv'),('Matriz',p/'05_triagem_todos_registros.csv'),('Exclusoes propostas',p/'05_validacao_exclusoes.csv')):
 items=read(file); z=w.create_sheet(name)
 cols=[k for k in (['piloto_id','calibration_id','cal_id','pilot_id'] if name=='Piloto cego' else [])+common if items and k in items[0]]
 z.append(cols)
 for x in items:
  z.append([str(x.get(k,'') or '') for k in cols])
  for cell in z[z.max_row]:
   if cell.data_type=='f':cell.data_type='s'
   if cell.column in (cols.index(k)+1 for k in ('title','abstract','decision_rationale','suggested_rationale') if k in cols):cell.alignment=Alignment(wrap_text=True,vertical='top')
 for i,k in enumerate(cols,1):
  z.column_dimensions[get_column_letter(i)].width={'title':60,'abstract':95,'decision_rationale':47,'suggested_rationale':50,'record_url':35,'decision_date':18}.get(k,25)
  z.cell(1,i).font=Font(bold=True,color='FFFFFF');z.cell(1,i).fill=PatternFill('solid',fgColor='165368')
 z.freeze_panes='B2';z.auto_filter.ref=z.dimensions
 if 'screening_decision' in cols and name!='Exclusoes propostas':
  dv=DataValidation(type='list',formula1='"potencialmente_elegivel,excluido,incerto,metadados_insuficientes"',allow_blank=True,showErrorMessage=True)
  col=get_column_letter(cols.index('screening_decision')+1);z.add_data_validation(dv);dv.add(f'{col}2:{col}{z.max_row}')
w.save(p.parent/'05_lote_unico_validacao.xlsx')
share_files=(p/'05_triagem_todos_registros.csv',p/'05_validacao_exclusoes.csv',p/'05_casos_inconclusivos.csv',p/'05_auditoria_qualidade.csv',p/'05_auditoria_metadados.csv',p/'05_reconciliacao_identidades.csv',p/'adjudicacao_identidades.json',p/'05_registros_excluidos.csv',p/'05_registros_elegibilidade.csv',cal/'05_manual_triagem.md',cal/'05_triagem_piloto.csv',*sorted(out.glob('*')),p.parent/'classificar05.py',p.parent/'conciliar_identidades05.py',p.parent/'notas_qa.csv',p.parent/'recuperar05.py',p.parent/'gerar_pacote05.py',p/'epmc_buscas.jsonl', p/'epmc_buscas_primeira_passagem.jsonl', p/'recuperacao_alternativa/pubmed_recibo.json',p/'recuperacao_alternativa/pubmed_metadados.xml',*sorted((p/'respostas_epmc').glob('*.json')))
manifest={x.name:sha(x.read_bytes()) for x in share_files}
js(p/'05_manifesto_sha256.json',manifest)
with zipfile.ZipFile(p.parent/'05_pacote_auditavel.zip','w',zipfile.ZIP_DEFLATED,compresslevel=8) as archive:
 for f in (*share_files,p/'05_manifesto_sha256.json'):archive.write(f,f.name)
with zipfile.ZipFile(p.parent/'05_pacote_auditavel.zip') as z:
 assert z.testzip() is None
 assert all(sha(z.read(k))==v for k,v in manifest.items())
print(report)
