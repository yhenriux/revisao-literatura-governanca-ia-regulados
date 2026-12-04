import csv,hashlib,json,re,sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit,parse_qs
p=Path(sys.argv[1])
def read(name):
 with (p/f'04_{name}.csv').open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(b):return hashlib.sha256(b).hexdigest()
source,occ,unique,dups,probes,issues=map(read,['auditoria_buscas','registros_identificados','registros_unicos','duplicatas','requisicoes','inconsistencias_metadados'])
m=json.loads((p/'04_manifesto_sha256.json').read_text())
ids={x['occurrence_id']:x for x in occ}; canon={x['record_id']:x for x in unique}; searches={x['search_id']:x for x in source}
assert len(ids)==len(occ) and len(canon)==len(unique) and len(searches)==len(source)
must='occurrence_id record_id search_id source_database search_date doi title authors publication_year journal abstract keywords document_type duplicate_status canonical_record_id record_url metadata_status'.split()
assert set(must)<=set(occ[0])
raw=p/'04_raw_search_results'
assert {str(x.relative_to(raw)) for x in raw.rglob('*') if x.is_file()}==set(m)
for fn,v in m.items():
 b=(raw/fn).read_bytes()
 assert sha(b)==v['sha256'] and len(b)==v['bytes']
by_file={x['raw_file']:x for x in probes};assert set(by_file)==set(m) and len(by_file)==len(probes)
for r in probes:
 assert r['request_utc'] and r['exact_url'] and r['endpoint'] and r['sha256']==m[r['raw_file']]['sha256'] and int(r['bytes'])==m[r['raw_file']]['bytes']
for r in occ:
 q=by_file[r['raw_file']]; s=searches[r['search_id']]
 assert q['search_id']==r['search_id'] and q['source_database']==s['source_database']==r['source_database'] and q['request_utc']==r['search_date'] and q['sha256']==r['raw_sha256']
 assert r['record_id']==r['canonical_record_id'] and r['record_id'] in canon
by_search=Counter(r['search_id'] for r in occ);by_canon=Counter(r['record_id'] for r in occ)
assert all(int(s['reported'])==int(s['recovered'])==by_search[s['search_id']] and s['complete'].lower()=='true' for s in source)
assert all(int(r['occurrence_count'])==by_canon[r['record_id']] and ids[r['occurrence_id']]['record_id']==r['record_id'] for r in unique)
retained={r['occurrence_id'] for r in unique}
merged=[d for d in dups if d['status']=='mesmo_registro']
assert {r['occurrence_id'] for r in merged}==set(ids)-retained and len(merged)==len(occ)-len(unique)
for d in merged:
 assert d['actor'] and d['reason'] and d['evidence'] and ids[d['occurrence_id']]['record_id']==ids[d['candidate_occurrence_id']]['record_id']==d['canonical_record_id']
for d in dups:
 if d['status']!='mesmo_registro':
  assert d['occurrence_id'] in ids and d['candidate_occurrence_id'] in ids
  assert ids[d['occurrence_id']]['record_id']!=ids[d['candidate_occurrence_id']]['record_id']
  if d['status']!='conferência pendente':assert d['actor'] and d['reason'] and d['evidence']
for i in issues:assert i['occurrence_id'] in ids
for s in source:
 if s['source_kind']!='citações':continue
 k=s['search_id'];oid=k.split('_')[1]
 assert s['seed_id'] and s['direction'] in {'retrospectiva','prospectiva'} and re.fullmatch(r'W\d+',oid)
 rr=[x for x in probes if x['search_id']==k]; rel=Counter()
 if s['direction']=='retrospectiva':
  seed=json.loads((raw/k/'semente.json').read_bytes());assert seed['id'].endswith('/'+oid)
  refs={r.rsplit('/',1)[-1] for r in seed['referenced_works']}
 for q in rr:
  if q['raw_file'].endswith('/semente.json'):continue
  filters=dict(y.split(':',1) for y in parse_qs(urlsplit(q['exact_url']).query)['filter'][0].split(','))
  assert filters['from_publication_date']=='2020-01-01' and filters['to_publication_date']=='2026-12-03'
  doc=json.loads((raw/q['raw_file']).read_bytes()); real={x['id'].rsplit('/',1)[-1] for x in doc['results']}
  if s['direction']=='retrospectiva':assert real<=set(filters['openalex_id'].split('|'))<=refs
  else:
   assert filters['cites']==oid
   assert all('https://openalex.org/'+oid in x['referenced_works'] for x in doc['results'])
  rel.update(real)
 assert sum(rel.values())==len(rel)==by_search[k]
print(json.dumps(dict(rotas=len(source),brutos=len(m),ocorrencias=len(occ),duplicatas=len(merged),unicos=len(unique),casos_pendentes=sum(x['status']=='conferência pendente' for x in dups),casos_preservados=sum(x['status'] not in ('mesmo_registro','conferência pendente') for x in dups),campos=len(must)),ensure_ascii=False))
