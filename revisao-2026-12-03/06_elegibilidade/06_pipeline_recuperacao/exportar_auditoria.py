"""Exporta matriz privada herdada e indicadores agregados sem misturar contagens ou elegibilidade."""
import argparse,csv,hashlib,json,re,sqlite3
from collections import Counter,defaultdict
from pathlib import Path
from urllib.parse import urlsplit
def load(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=';'))
def write(p,records,fields=None):
    if not fields and records: fields=list(records[0])
    if not fields:raise ValueError(p)
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields,delimiter=';',extrasaction='ignore');w.writeheader();w.writerows(records)
def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--indice-publicado',type=Path);v=a.parse_args()
    p=v.raiz/'privado';pub=v.raiz/'publico'
    docs=load(p/'06_fila_documentos.csv');cov={x['document_id']:x for x in load(p/'06_cobertura_por_documento.csv')}
    calls=load(p/'06_auditoria_recuperacao.csv');by_doc=defaultdict(list)
    for c in calls:by_doc[c['document_id']].append(c)
    direct=defaultdict(list)
    for c in load(p/'06_busca_dirigida.csv'):
        if c['situacao_final']=='leitura_integral_publica_sem_copia':direct[c['document_id']].append(c['url_localizada'])
    assert len(cov)==len(docs)==4610
    ind={}
    if v.indice_publicado:
        with v.indice_publicado.open(encoding='utf-8-sig',newline='') as f:ind={r['sha256']:r for r in csv.DictReader(f)}
    final={}
    for f in ('06_documentos_nao_recuperados.csv',):
        for row in load(p/f):final[row['document_id']]=row
    matrix=[]
    manifest=[]
    for d in docs:
        did=d['document_id']; file=d['arquivo']; sha=d['sha256']; s=cov[did]; c=by_doc[did]; h=ind.get(sha,{})
        if file:
            b=(p/'06_fulltext'/file).read_bytes(); actual=hashlib.sha256(b).hexdigest();assert actual==sha
            manifest.append(dict(document_id=did,arquivo=file,bytes=len(b),sha256=sha))
        matrix.append(dict(record_id=d['record_id'],report_id=did,doi=d['doi'],titulo=d['title'],autores=d['authors'],ano=d['publication_year'],
          prioridade=d['classificacao_pos_auditoria'],fonte_bibliografica=d['source_databases'],status_acesso=s['estado_cobertura'],
          ultima_tentativa=max([x['executado_utc'] for x in c],default=''),fontes_consultadas='|'.join(sorted({x['fonte'] for x in c})),
          referencia_auditoria='06_auditoria_recuperacao.csv / '+did,total_tentativas=len(c),rotas_catalogadas=s['rotas_catalogadas'],rotas_catalogadas_sem_teste=s['rotas_catalogadas_sem_teste'],
          urls_leitura='|'.join(sorted(set(direct[did]))),versao=d['versao'],formato=Path(file).suffix[1:] if file else '',licenca=h.get('licenca',d['licenca']),
          validacao='identidade e integridade verificadas' if file else 'sem cópia validada',arquivo_privado=file,
          redistribuicao='depositado' if h else 'sem depósito verificado neste índice',arquivo_no_github=h.get('pacote',''),arquivo_osf='',sha256=sha,
          disposicao_final='cópia verificada' if file else 'leitura integral verificada' if s['estado_cobertura']=='leitura_integral_publica_sem_copia' else 'indisponibilidade documentada' if did in final else 'aberto'))
    fields=list(matrix[0])
    write(p/'06_matriz_recuperacao.csv',matrix,fields)
    write(p/'06_documentos_recuperados.csv',[r for r in matrix if r['arquivo_privado']],fields)
    write(p/'06_documentos_leitura_publica.csv',[r for r in matrix if r['disposicao_final']=='leitura integral verificada'],fields)
    write(p/'06_versoes_alternativas.csv',[r for r in matrix if re.search('preprint|arxiv|manuscrito|aceito|accepted',r['versao'],re.I)],fields)
    write(p/'06_licencas_documentos.csv',[r for r in matrix if r['arquivo_privado']],['report_id','doi','versao','licenca','redistribuicao','arquivo_no_github','sha256'])
    (p/'06_manifesto_sha256.json').write_text(json.dumps(manifest,indent=2))
    pvt=sqlite3.connect(p/'06_operacao.sqlite')
    rounds=pvt.execute('SELECT started,finished,checked,copies FROM run ORDER BY started').fetchall()
    stats=defaultdict(Counter)
    for c in calls:
        k=(c['fonte'],urlsplit(c['url_final']).hostname or '')
        stats[k]['tentativas']+=1;stats[k]['copias']+=int(c['resultado']=='recuperado_conferido')
        stats[k]['temporarios']+=int(c['http_status'] in {'202','408','425','429','500','502','503','504','TimeoutError','URLError','IncompleteRead','RemoteDisconnected'})
    result=[dict(fonte=k[0],dominio=k[1],tentativas=s['tentativas'],copias=s['copias'],temporarios=s['temporarios'],taxa=round(s['copias']/s['tentativas'],4)) for k,s in sorted(stats.items())]
    write(p/'06_produtividade_fontes.csv',result)
    org=Counter(r['priority'] if 'priority' in r else r['prioridade'] for r in matrix if r['disposicao_final']=='aberto')
    reserve=load(p/'06_reserva_etapa05.csv')
    rs=defaultdict(Counter)
    for row in reserve:
        rs[row['estado']]['registros']+=1
        rs[row['estado']]['com_doi_informado_na_matriz']+=bool(row['doi'])
    public=dict(reserva_etapa05_sem_movimentacao={k:dict(vv) for k,vv in rs.items()},relatos=len(matrix),copias=len(manifest),depositadas=sum(r['redistribuicao']=='depositado' for r in matrix),somente_leitura=sum(r['disposicao_final']=='leitura integral verificada' for r in matrix),tentativas=len(calls),pendencias_por_prioridade=dict(org),estado_operacional=dict(pvt.execute('SELECT state,count(*) FROM route GROUP BY state')),janelas_historicas_pipeline=[dict(inicio=a,fim=b,checados=c,copias=d) for a,b,c,d in rounds],nota='Uma tentativa não significa acesso. Métricas operacionais não determinam elegibilidade nem encerramento.')
    (pub/'06_operacao_pipeline.json').write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(public,ensure_ascii=False))
if __name__=='__main__':main()
