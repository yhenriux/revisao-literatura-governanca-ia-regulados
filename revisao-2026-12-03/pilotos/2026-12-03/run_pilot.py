from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import json,csv,time
LLM='("large language model" OR "large language models" OR LLM OR "generative AI")'
CHAT='(chatbot OR chatbots OR "conversational agent" OR "conversational AI" OR "conversational system" OR "dialogue system")'
GOV='(governance OR accountability OR auditability OR auditing OR "human oversight" OR compliance OR "incident response" OR guardrails)'
Q={
'OA1':('https://api.openalex.org/works',dict({'search.title_and_abstract':f'{LLM} AND {CHAT} AND {GOV}'},filter='from_publication_date:2020-01-01,to_publication_date:2026-12-03',per_page=25,select='id,doi,display_name,publication_year,type,primary_location')),
'OA2':('https://api.openalex.org/works',dict({'search.title_and_abstract':f'{LLM} AND {GOV} AND (banking OR finance OR healthcare OR insurance OR government OR "public administration")'},filter='from_publication_date:2020-01-01,to_publication_date:2026-12-03',per_page=25,select='id,doi,display_name,publication_year,type,primary_location')),
'PM1':('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',dict(db='pubmed',retmode='json',retmax=25,term='("large language model"[tiab] OR "large language models"[tiab] OR LLM[tiab] OR "generative AI"[tiab]) AND (chatbot[tiab] OR chatbots[tiab] OR "conversational agent"[tiab]) AND (governance[tiab] OR accountability[tiab] OR audit[tiab] OR "human oversight"[tiab] OR guardrails[tiab]) AND (2020/01/01:2026/12/03[dp])')),
'CR1':('https://api.crossref.org/works/10.2196/69006',{}),
'SS1':('https://api.semanticscholar.org/graph/v1/paper/search',dict(query='large language models conversational chatbot governance human oversight',limit=15,fields='title,year,externalIds,url')),
}
def fetch(item):
 key,(base,p)=item
 url=base+('?' + urlencode(p) if p else '')
 log=dict(query_id=key,url=url,executed_utc=datetime.now(timezone.utc).isoformat(),purpose='pilot',status=None,total_reported=None,retrieved=0,error=None)
 rows=[]
 try:
  with urlopen(Request(url,headers={'Accept':'application/json'}),timeout=12) as x:
   log['status']=x.status
   data=x.read()
  Path(key+'.json').write_bytes(data)
  j=json.loads(data)
  if key.startswith('OA'):
   log['total_reported']=j['meta']['count']; logs=j['results']
   rows=[(key,x.get('id'),x.get('doi'),x.get('publication_year'),x.get('display_name')) for x in logs]
  elif key.startswith('PM'):
   j=j['esearchresult'];log['total_reported']=int(j['count'])
   rows=[(key,x,'','', '') for x in j['idlist']]
  elif key.startswith('CR'):
   j=j['message']; rows=[(key,j.get('DOI'),j.get('DOI'),j.get('published',{}).get('date-parts',[[None]])[0][0],(j.get('title') or [''])[0])]
  elif key.startswith('SS'):
   log['total_reported']=j.get('total');rows=[(key,x.get('paperId'),(x.get('externalIds') or {}).get('DOI'),x.get('year'),x.get('title')) for x in j.get('data',[])]
  log['retrieved']=len(rows)
 except HTTPError as e:
  log['status']=e.code; log['error']=e.read(1500).decode(errors='replace'); Path(key+'.error.json').write_text(json.dumps(log,ensure_ascii=False))
 except Exception as e:
  log['error']=str(e); Path(key+'.error.json').write_text(json.dumps(log,ensure_ascii=False))
 return log, rows
output=[]
for key,args in Q.items():
 output.append(fetch((key,args)))
 if key.startswith("OA"): time.sleep(1.2)
Path('log_piloto.json').write_text(json.dumps([x[0] for x in output],ensure_ascii=False,indent=2))
with open('amostra_piloto.csv','w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['query_id','source_id','doi','year','title'])
 for log,rows in output:
  print(json.dumps(log,ensure_ascii=False))
  for x in rows: w.writerow(x)
  for row in rows[:3]: print(row)
