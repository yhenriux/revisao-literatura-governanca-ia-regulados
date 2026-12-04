import urllib.request as rq, urllib.parse as up, urllib.error, json, re, time, datetime
from pathlib import Path
out=Path('acesso_resultados.json')
core='("large language model" OR "generative AI") AND (chatbot OR conversational) AND (governance OR oversight OR audit)'
tiab='("large language model"[tiab] OR "generative AI"[tiab]) AND (chatbot[tiab] OR conversational[tiab]) AND (governance[tiab] OR oversight[tiab] OR audit[tiab]) AND 2020:2026[dp]'
ep='(TITLE_ABS:"large language model" OR TITLE_ABS:"generative AI") AND (TITLE_ABS:chatbot OR TITLE_ABS:conversational) AND (TITLE_ABS:governance OR TITLE_ABS:oversight OR TITLE_ABS:audit) AND FIRST_PDATE:[2020-01-01 TO 2026-12-03]'
d='2026-12-03'
tests=[
 ('OpenAlex','https://api.openalex.org/works',{'search.title_and_abstract':core,'filter':f'from_publication_date:2020-01-01,to_publication_date:{d}','per_page':3,'cursor':'*'},'cursor',None),
 ('PubMed','https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi',{'db':'pubmed','term':tiab,'retmode':'json','retmax':3,'retstart':0},'retstart',3),
 ('Europe PMC','https://www.ebi.ac.uk/europepmc/webservices/rest/search',{'query':ep,'pageSize':3,'resultType':'lite','format':'json','cursorMark':'*'},'cursorMark',None),
 ('DOAJ','https://doaj.org/api/search/articles/'+up.quote(core,safe=''),{'page':1,'pageSize':3},'page',2),
 ('SciELO','https://search.scielo.org/',{'q':core,'lang':'pt'},None,None),
 ('SciELO controle','https://search.scielo.org/',{'q':'"inteligência artificial"','lang':'pt'},None,None),
 ('DBLP','https://dblp.org/search/publ/api',{'q':'LLMOps','format':'json','h':3,'f':0},'f',3),
 ('Crossref DOI','https://api.crossref.org/works/10.2196/69006',{},None,None),
]
def get(url,params):
 target=url+('?' + up.urlencode(params) if params else '')
 start=datetime.datetime.now(datetime.timezone.utc).isoformat()
 meta={'url':target,'executado_utc':start}
 try:
  req=rq.Request(target,headers={'User-Agent':'SLR-CGCF (reproducible academic metadata pilot)','Accept':'application/json,text/html;q=0.9'})
  with rq.urlopen(req,timeout=13) as rsp:
   s=rsp.read(2000000).decode('utf-8','replace'); meta.update(http=rsp.status,final_url=rsp.url,content_type=rsp.headers.get('Content-Type'))
  try:return meta,json.loads(s)
  except ValueError:return meta,s
 except urllib.error.HTTPError as e:
  meta['http']=e.code
  return meta,None
 except Exception as e:
  meta['erro']=str(e)
  return meta,None
def parse(name,j):
 if j is None:return None,[],None,None
 if name=='OpenAlex':return j['meta']['count'],[x['id'] for x in j['results']],j['meta'].get('next_cursor'),None
 if name=='PubMed':
  s=j['esearchresult'];return int(s['count']),s['idlist'],None,s.get('querytranslation')
 if name=='Europe PMC':return j['hitCount'],[x['source']+':'+x['id'] for x in j['resultList']['result']],j.get('nextCursorMark'),None
 if name=='DOAJ':return j['total'],[x['id'] for x in j['results']],None,None
 if name.startswith('SciELO'):
  patterns=re.findall(r'<title[^>]*>(.*?)</title>|<[^>]*class="[^"]*(?:result-count|total-results)[^"]*"[^>]*>([^<]*)',j,re.I|re.S)
  details={'elementos':[list(x) for x in patterns[:6]],'marca_exportacao':bool(re.search(r'Exportar|export citation',j,re.I)),'verificacao_antibot':bool(re.search(r'Cloudflare|Just a moment|Proof of Work|Anubis',j,re.I))}
  ids=list(dict.fromkeys(re.findall(r'\bS\d{4}-\d{4}\d{13}\b',j)))
  return None,ids[:3],None,details
 if name=='DBLP':
  h=j['result']['hits'];return int(h['@total']),[x['info']['key'] for x in h.get('hit',[])],None,None
 if name=='Crossref DOI':return 1,[j['message']['DOI']],None,j['message']['title'][0]
def run(t):
 name,url,params,key,offset=t
 m,j=get(url,params)
 try:n,ids,cur,d=parse(name,j)
 except Exception as e:n,ids,cur,d=None,[],None,str(e)
 row={'fonte':name,'requisicao':m,'total_reportado':n,'ids_primeira_pagina':ids,'observacao':d}
 if key and ids and (cur or offset is not None) and n is not None and n>len(ids):
  time.sleep(0.5)
  p=dict(params);p[key]=cur or offset; m2,j2=get(url,p)
  try:n2,ids2,_,_=parse(name,j2)
  except Exception:n2,ids2=None,[]
  row['pagina_2']={'requisicao':m2,'total_reportado':n2,'ids':ids2,'intersecao':len(set(ids)&set(ids2))}
 return row
if __name__=='__main__':
 rows=[]
 for t in tests:
  rows.append(run(t))
  out.write_text(json.dumps(rows,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
  time.sleep(1)
