"""Valida decisões humanas; não cria decisão nem promove piloto ao fluxo formal."""
import argparse,csv,json
from datetime import date
from pathlib import Path
from collections import Counter
from preparar_triagem import rs,csvout,DEC,DECISIONS
def validate(master, rows, require_all):
    eligible={r['record_id'] for r in master}; seen=set(); valid=[]
    for r in rows:
        rid=r['record_id']
        if rid in seen or rid not in eligible: raise ValueError(f'ID não esperado ou repetido: {rid}')
        seen.add(rid); s=r.get('screening_decision','').strip()
        if not s: continue
        if s not in DECISIONS: raise ValueError(f'{rid}: categoria inválida')
        if s=='excluido' and r.get('criterion_id','') not in {'CE-01','CE-02','CE-03','CE-04','CE-05','CE-06'}:
            raise ValueError(f'{rid}: exclusão exige um código CE principal')
        if not r.get('reviewer_id','').strip() or not r.get('decision_rationale','').strip():raise ValueError(f'{rid}: responsável e justificativa obrigatórios')
        dt=r.get('decision_date','')
        if date.fromisoformat(dt).isoformat()!=dt:raise ValueError(f'{rid}: data inválida')
        valid.append({k:r.get(k,'') for k in ['record_id']+DEC}|{'verification_status':'registrada pelo pesquisador'})
    if require_all and len(valid)!=len(eligible):raise ValueError('A calibração exige as 30 decisões humanas antes de comparar.')
    return valid
def run_pilot(master,infile,suggestions,out):
    ans=validate(rs(master),rs(infile),True)
    ai={r['record_id']:r for r in rs(suggestions)}
    if set(ai)!={r['record_id'] for r in ans}:raise ValueError('Propostas não cobrem os mesmos IDs.')
    out.mkdir(parents=True,exist_ok=False)
    counts=Counter();diff=[]
    for r in ans:
        a=ai[r['record_id']]; human=r['screening_decision']; proposed=a['proposta']
        if human!=proposed:
            flag='risco_falso_negativo' if proposed=='excluido' and human!='excluido' else 'classificacao_divergente'
        elif human=='excluido' and r['criterion_id']!=a['criterio']:flag='motivo_divergente'
        else:flag='mesma_categoria'
        counts[flag]+=1
        diff.append(dict(piloto_id=a['piloto_id'],record_id=r['record_id'],proposta=proposed,decisao=human,criterio_sugerido=a['criterio'],criterio_humano=r['criterion_id'],comparacao=flag))
    csvout(out/'05_divergencias_piloto.csv',list(diff[0]),diff)
    (out/'05_comparacao_piloto.json').write_text(json.dumps(dict(decisoes=len(ans),comparacao=counts,entra_no_prisma=False),ensure_ascii=False,indent=2))
def run_formal(master,infile,prisma,out):
    full=rs(master); supplied=rs(infile)
    aliases={x['record_id']:x['canonical_record_id'] for x in full if x.get('canonical_record_id') and x['canonical_record_id']!=x['record_id']}
    if any(x.get('screening_decision','').strip() and x['record_id'] in aliases for x in supplied):
        raise ValueError('Registrar decisão apenas no ID canônico, não na duplicata administrativa.')
    m=[x for x in full if x['record_id'] not in aliases]
    r=validate(m,[x for x in supplied if x['record_id'] not in aliases],False); out.mkdir(parents=True,exist_ok=False)
    f=['record_id']+DEC; idx={x['record_id']:x for x in r}
    for filename,values in [('05_registros_excluidos.csv',{'excluido'}),('05_registros_elegibilidade.csv',{'potencialmente_elegivel','incerto'}),('05_casos_inconclusivos.csv',{'incerto','metadados_insuficientes'})]:
        csvout(out/filename,f,[x for x in r if x['screening_decision'] in values])
    fields=list(full[0]); csvout(out/'05_triagem_todos_registros.csv',fields,[x|idx.get(x['record_id'],{}) for x in full])
    c=Counter(x['screening_decision'] for x in r);p=json.loads(prisma.read_text());assert p['registros_unicos']==len(m)
    forwarded=c['incerto']+c['potencialmente_elegivel'];closed=forwarded+c['excluido'];none=len(m)-len(r)
    assert len(m)==closed+c['metadados_insuficientes']+none
    p.update(triados=closed,excluidos_titulo_resumo=c['excluido'],encaminhados_texto_integral=forwarded,metadados_pendentes_de_decisao=c['metadados_insuficientes'],sem_decisao=none,triagem_concluida=(closed==len(m)),incluidos=None)
    (out/'05_prisma_atualizado.json').write_text(json.dumps(p,ensure_ascii=False,indent=2))
if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('modo',choices=['piloto','formal'])
    for k in ('base','decisoes','referencia','saida'):a.add_argument(k,type=Path)
    x=a.parse_args();(run_pilot if x.modo=='piloto' else run_formal)(x.base,x.decisoes,x.referencia,x.saida)
