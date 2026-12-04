"""Confere individualmente DOIs sem resultado em lote, inclusive no DataCite."""
from pathlib import Path
import json,sys,time
sys.path.insert(0,str(Path('snapshot/04_identificacao/04_scripts').resolve()))
from reconciliar import outjson
from verificar_dois import check_one
p=Path('auditoria_doi_formal');cache=p/'doi_verificados.json'
known=json.loads(cache.read_text())
rows=[json.loads(x) for x in (p/'lotes_crossref.jsonl').read_text().splitlines()]
missing=list(dict.fromkeys(k for row in rows for k in row['requested'] if k not in row['returned']))
for k in missing:
 if k in known and known[k]['status'] in {'resolvido','não localizado em Crossref/DataCite'}:continue
 known[k]=check_one(k,p/'respostas_doi',pace=1.15)
 t=p/'doi_verificados.ind.tmp';outjson(t,known);t.replace(cache)
 if known[k].get('shutdown') or known[k]['status']=='limite temporário da API':break
print(len(missing),len(known),flush=True)
