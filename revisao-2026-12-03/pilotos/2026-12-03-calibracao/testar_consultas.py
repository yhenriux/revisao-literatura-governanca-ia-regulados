import datetime,json,http.client,urllib.request,urllib.parse,urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
D0='2020-01-01'; D1='2026-12-03'
K=[
 ('LLM','"large language model"','"large language models"','"generative AI"','ChatGPT','GPT-4'),
 ('chatbot','chatbots','"conversational AI"','"conversational agent"','"conversational agents"','"virtual assistant"','"virtual assistants"'),
 ('governance','oversight','audit','auditing','accountability','monitoring','escalation','guardrails','"safety evaluation"','"red teaming"','"human review"','"human-in-the-loop"')
]
URLS={'PubMed':'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi','Europe PMC':'https://www.ebi.ac.uk/europepmc/webservices/rest/search','OpenAlex':'https://api.openalex.org/works','DOAJ':'https://doaj.org/api/search/articles/'}
def make(s):
 if s=='PubMed':
  q=' AND '.join('('+' OR '.join(t+'[tiab]' for t in a)+')' for a in K)
  return URLS[s],dict(db='pubmed',term=f'({q}) AND ("2020/01/01"[dp] : "2026/12/03"[dp])',retmode='json',retmax=3,retstart=0)
 if s=='Europe PMC':
  q=' AND '.join('('+' OR '.join('TITLE_ABS:'+t for t in a)+')' for a in K)
  return URLS[s],dict(query=f'({q}) AND FIRST_PDATE:[{D0} TO {D1}]',pageSize=3,resultType='lite',format='json',cursorMark='*')
 q=' AND '.join('('+' OR '.join(a)+')' for a in K)
 if s=='OpenAlex':
  return URLS[s],{'search.title_and_abstract':q,'filter':f'from_publication_date:{D0},to_publication_date:{D1}','per_page':3,'page':1}
 # DOAJ date is filtered locally because not every journal deposit has a reliable full publication date.
 return URLS[s]+urllib.parse.quote(q,safe=''),dict(page=1,pageSize=3)
def check(s):
 base,p=make(s)
 u=base+'?'+urllib.parse.urlencode(p)
 row={'source':s,'url':u,'utc':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  req=urllib.request.Request(u,headers={'User-Agent':'CGCF systematic review methodology pilot','Accept':'application/json'})
  with urllib.request.urlopen(req,timeout=20) as f: row['http']=f.status;j=json.load(f)
  if s=='PubMed':
   d=j['esearchresult'];row.update(count=int(d['count']),actual_query=d.get('querytranslation'),warnings=d.get('warninglist'),ids=d['idlist'])
  elif s=='Europe PMC':row.update(count=j['hitCount'],ids=[x['source']+':'+x['id'] for x in j['resultList']['result']])
  elif s=='OpenAlex':row.update(count=j['meta']['count'],ids=[x['id'] for x in j['results']])
  else:row.update(count=j['total'],ids=[x['id'] for x in j['results']])
 except urllib.error.HTTPError as e:row.update(http=e.code,error=str(e))
 except Exception as e:row['error']=str(e)
 return row
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=4) as p: results=list(p.map(check,URLS))
 print(json.dumps(results,indent=2,ensure_ascii=False))
