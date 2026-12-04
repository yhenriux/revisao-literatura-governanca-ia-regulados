import json,time,datetime,urllib.request,urllib.parse,urllib.error
from concurrent.futures import ThreadPoolExecutor
from testar_consultas import D0,D1,make,K,URLS
sector=('banking','financial','insurance','"public administration"','"public sector"','government','"public service"','bancário','bancario','seguros','"serviço público"','"servicio público"')
latin=(('"modelo de linguagem"','"modelos de linguagem"','"modelo de lenguaje"','"modelos de lenguaje"','"IA generativa"'),('chatbot','chatbots','"IA conversacional"','"agente conversacional"','"assistente virtual"','"asistente virtual"'),('governança','gobernanza','auditoria','auditoría','supervisão','supervisión','monitoramento','monitoreo','escalonamento','escalamiento'))
arms={'setorial':(K[0],K[1],sector),'pt_es':latin}
def run(source):
 ans=[]
 for label,groups in arms.items():
  q=' AND '.join('('+' OR '.join(g)+')' for g in groups)
  if source=='OpenAlex':
   base=URLS[source];params={'search.title_and_abstract':q,'filter':f'from_publication_date:{D0},to_publication_date:{D1}','per_page':3,'page':1}
  else:
   base=URLS[source]+urllib.parse.quote(q,safe='');params=dict(page=1,pageSize=3)
  u=base+'?'+urllib.parse.urlencode(params)
  row=dict(fonte=source,braço=label,url=u,utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
  try:
   req=urllib.request.Request(u,headers={'User-Agent':'CGCF systematic review methodology pilot','Accept':'application/json'})
   with urllib.request.urlopen(req,timeout=12) as f:row['http']=f.status;j=json.load(f)
   row['count']=j['meta']['count'] if source=='OpenAlex' else j['total'];row['ids']=[x['id'] for x in j['results']]
  except urllib.error.HTTPError as e:row.update(http=e.code,error=str(e))
  except Exception as e:row['error']=str(e)
  ans.append(row);time.sleep(1)
 return ans
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=2) as e: out=sum(e.map(run,('OpenAlex','DOAJ')),[])
 print(json.dumps(out,ensure_ascii=False,indent=2))
