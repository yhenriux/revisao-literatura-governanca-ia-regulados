"""Reconciliar duplicatas preexistentes detectadas pelo DOI pós-enriquecimento.
IDs antigos continuam no inventário. Deduplicação não é exclusão por elegibilidade.
"""
from collections import defaultdict
from pathlib import Path
from recuperar05 import read,write,norm
import sys,json

def run(base,p):
 groups=json.loads((p/'adjudicacao_identidades.json').read_text(encoding='utf-8'))
 d=defaultdict(set); idx={r['record_id']:r for r in base}
 for r in base:
  if r['doi_documentado']:d[r['doi_documentado']].add(r['record_id'])
 observed={k:v for k,v in d.items() if len(v)>1}
 expected={k:{leader,*other} for k,(leader,other,reason) in groups.items()}
 assert observed==expected, 'As colisões mudaram; não propagar sem nova conferência.'
 dup=[]
 for doi,(leader,others,reason) in groups.items():
  for sub in others:
   a,b=idx[sub],idx[leader]
   assert a['publication_year']==b['publication_year'] and (norm(a['title'])==norm(b['title']) or (norm(a['title'].split(':')[0])==norm(b['title'].split(':')[0]) and bool(reason)))
   dup.append(dict(alias_record_id=sub,canonical_record_id=leader,doi=doi,reason=reason,disposition='duplicata administrativa antes da triagem; não é exclusão',alias_occurrences=a['occurrence_count'],alias_sources=a['source_databases'],canonical_sources=b['source_databases']))
 write(p/'05_reconciliacao_identidades.csv',dup)
 return {x['alias_record_id']:x['canonical_record_id'] for x in dup}

if __name__=='__main__':run(read(Path(sys.argv[1])),Path(sys.argv[2]))
