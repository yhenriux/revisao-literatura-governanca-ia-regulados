"""Busca DOI ausente com reconciliação local e consulta bibliográfica limitada."""
from pathlib import Path
from collections import defaultdict,Counter
import re,csv,sys,json,time,hashlib,urllib.parse,urllib.request,urllib.error
base=Path(__file__).resolve().parent
sys.path.insert(0,str(base/'snapshot/03_coleta'))
from preparar_fila import fold,doi
def loadcsv(path):
 with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def first(a):return set(fold(re.split(r';|,(?=\s+[A-Z][a-z]+\s+[A-Z])',a or '')[0]).split())
def author_ok(a,b):return any(len(t)>=3 for t in first(a)&first(b))
def years(m):
 return {str(m[k]['date-parts'][0][0]) for k in ['issued','published','published-online','published-print'] if m.get(k) and m[k].get('date-parts') and m[k]['date-parts'][0]}
def run(src,out,local_only):
 out.mkdir(parents=True,exist_ok=True); raw=out/'respostas';raw.mkdir(exist_ok=True)
 rows=loadcsv(src); idx=defaultdict(list)
 rows.sort(key=lambda r:(not any(x in r['document_type'].lower() for x in ('article','conference','review')), r['record_id']))
 for r in rows:
  if r['doi'] and r['title'] and r['publication_year']:idx[(fold(r['title']),r['publication_year'])].append(r)
 externally_confirmed=set()
 for d in ('recuperacao_epmc_doi','recuperacao_datacite_doi'):
  ep=base/d/'recuperacao.jsonl'
  if ep.exists():
   for l in ep.read_text().splitlines():
    for x in json.loads(l)['resultados']:
     if x['status']=='DOI confirmado por título, autor e ano':externally_confirmed.add(x['record_id'])
 log=out/'recuperacao.jsonl'; known={r['record_id']:r for r in map(json.loads,log.read_text().splitlines())} if log.exists() else {}
 with log.open('a',encoding='utf-8') as f:
  for r in rows:
   if r['doi'] or r['record_id'] in externally_confirmed or (r['record_id'] in known and known[r['record_id']]['status']!='erro temporário'):continue
   title=r['title']; year=r['publication_year']; au=r['authors']; norm=fold(title)
   note={'record_id':r['record_id'],'doi':'','status':'não pesquisável com identidade segura'}
   matches={x['doi']:x['record_id'] for x in idx[(norm,year)] if author_ok(au,x['authors'])}
   if len(matches)==1:
    value,other=next(iter(matches.items()));note.update(doi=value,correspondencia=other,status='DOI candidato por outro relato da base')
   elif local_only:continue
   elif norm and len(norm)>=18 and au and year.isdigit():
    q=urllib.parse.urlencode({'query.bibliographic':title+' '+au.split(';')[0]+' '+year,'rows':5,'select':'DOI,title,author,published,published-online,published-print,issued,container-title,type'})
    note['consulta']='https://api.crossref.org/works?'+q
    try:
     time.sleep(1.15)
     req=urllib.request.Request(note['consulta'],headers={'User-Agent':'CGCF bibliographic identity verification','Accept':'application/json'})
     with urllib.request.urlopen(req,timeout=9) as h:b=h.read()
     sha=hashlib.sha256(b).hexdigest(); filename=r['record_id']+'.json';(raw/filename).write_bytes(b)
     note.update(raw_file=filename,sha256=sha)
     found=set()
     for m in json.loads(b)['message']['items']:
      a=(m.get('author') or [{}])[0].get('family','')
      if fold((m.get('title') or [''])[0])==norm and year in years(m) and author_ok(au,a) and doi(m.get('DOI')):
       found.add(doi(m['DOI']))
     if len(found)==1:note.update(status='DOI confirmado por título, autor e ano',doi=next(iter(found)))
     elif len(found)>1:note.update(status='DOIs concorrentes',candidatos=sorted(found))
     else:note['status']='sem correspondência segura na busca delimitada'
    except (OSError,ValueError,KeyError) as e:
     note.update(status='erro temporário',erro=type(e).__name__,http=getattr(e,'code',None))
     if getattr(e,'code',None)==429:
      f.write(json.dumps(note,ensure_ascii=False)+'\n');f.flush();break
   f.write(json.dumps(note,ensure_ascii=False)+'\n');f.flush()
   known[r['record_id']]=note
 print(Counter(n['status'] for n in known.values()))
if __name__=='__main__':
 run(Path(sys.argv[1]),Path(sys.argv[2]),'--local' in sys.argv[3:])
