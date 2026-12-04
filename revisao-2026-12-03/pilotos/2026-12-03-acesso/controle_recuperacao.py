import json, time
from testar_acesso import get,parse,ep
from concurrent.futures import ThreadPoolExecutor
doi='10.2196/69006'
def openalex():
 b={'search.title_and_abstract':'("large language model" OR "generative AI") AND (chatbot OR conversational) AND (governance OR oversight OR audit)','filter':'from_publication_date:2020-01-01,to_publication_date:2026-12-03','per_page':3,'page':2}
 m,j=get('https://api.openalex.org/works',b)
 return {'fonte':'OpenAlex página básica 2','requisicao':m,'total':j.get('meta',{}).get('count') if isinstance(j,dict) else None,'ids':[x['id'] for x in j.get('results',[])] if isinstance(j,dict) else []}
def epmc():
 url='https://www.ebi.ac.uk/europepmc/webservices/rest/search'
 rows=[]
 for q in [f'DOI:{doi}',f'({ep}) AND DOI:{doi}']:
  m,j=get(url,{'query':q,'resultType':'lite','format':'json'})
  rows.append({'requisicao':m,'total':j.get('hitCount') if isinstance(j,dict) else None,'ids':[x['source']+':'+x['id'] for x in j.get('resultList',{}).get('result',[])] if isinstance(j,dict) else []})
  time.sleep(.6)
 return {'fonte':'Europe PMC controle de recuperação','controle':doi,'linhas':rows}
with ThreadPoolExecutor(max_workers=2) as p:
 rows=list(p.map(lambda f:f(),[openalex,epmc]))
print(json.dumps(rows,indent=2,ensure_ascii=False))
