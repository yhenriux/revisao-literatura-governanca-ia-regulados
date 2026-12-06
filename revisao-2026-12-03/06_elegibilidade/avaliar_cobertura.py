"""Reconciliar a cobertura da recuperação sem divulgar IDs individuais."""
import argparse,csv,json
from pathlib import Path
from collections import defaultdict,Counter
from urllib.parse import urlsplit
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('diretorio',nargs='?',default='privado')
v=Path(ap.parse_args().diretorio)
def read(f):
    with (v/f).open(encoding='utf-8-sig',newline='') as h:
        return list(csv.DictReader(h,delimiter=';'))
docs=read('06_fila_documentos.csv')
routes=defaultdict(set)
attempts=defaultdict(list)
for r in read('06_rotas_texto_integral.csv'):
    routes[r['document_id']].add(r['url'])
for a in read('06_auditoria_recuperacao.csv'):
    attempts[a['document_id']].append(a)
def hosts(rs):
    return sorted({urlsplit(u).hostname or '' for u in rs})
assert len(docs)==len({d['document_id'] for d in docs})
table=[]
counts=Counter()
allowed_read={r['document_id'] for r in read('06_busca_dirigida.csv') if r['situacao_final']=='leitura_integral_publica_sem_copia'} if (v/'06_busca_dirigida.csv').exists() else set()
for d in docs:
    k=d['document_id']
    history=attempts[k]
    tried={a['url'] for a in history}|{a['url_final'] for a in history}
    fresh=routes[k]-tried
    if d['estado_recuperacao']=='recuperado_conferido': decision='texto_recuperado_conferido'
    elif k in allowed_read: decision='leitura_integral_publica_sem_copia'
    elif fresh: decision='ha_indicio_catalogado_nao_testado'
    elif not routes[k] and not history: decision='descoberta_de_rota_pendente'
    else: decision='sem_nova_rota_catalogada_auditoria_pendente'
    counts[decision]+=1
    table.append(dict(document_id=k,grupo=d['classificacao_pos_auditoria'],estado_cobertura=decision,rotas_catalogadas=len(routes[k]),rotas_catalogadas_sem_teste=len(fresh),tentativas=len(history),destinos_catalogados='|'.join(hosts(routes[k])),destinos_tentados='|'.join(hosts(tried)),estados_http='|'.join(sorted({r['http_status'] for r in history})),nao_recuperado_definitivo='não adjudicado'))
assert sum(counts.values())==len(docs)
with (v/'06_cobertura_por_documento.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(table[0]),delimiter=';');w.writeheader();w.writerows(table)
summary=dict(fila=len(docs),situacao=dict(counts),escopo='Contagem de URLs catalogadas, não de cópias acessíveis. Não implica esgotamento ou exclusão.')
(v/'06_cobertura_agregada.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(summary,ensure_ascii=False))
