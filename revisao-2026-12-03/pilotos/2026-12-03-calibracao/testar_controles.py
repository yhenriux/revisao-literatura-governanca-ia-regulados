import json, time, urllib.request,urllib.parse
from testar_consultas import K,make
from concurrent.futures import ThreadPoolExecutor
pairs=[('PubMed','42761851[uid]','observação em produção'),('PubMed','10.2196/101912[aid]','ensaio prospectivo de segurança por simulação'),('Europe PMC','EXT_ID:42761851 AND SRC:MED','observação em produção'),('Europe PMC','DOI:10.2196/101912','ensaio prospectivo de segurança por simulação'),('OpenAlex','10.1109/tkde.2026.3682862','comparador conceitual; não inclusão'),('OpenAlex','10.2196/101912','ensaio prospectivo de segurança por simulação')]
def execute(kind,rows):
 ans=[]
 for s,seed,desc in rows:
  host,p=make(s); values=[]
  for test in (False,True):
   params=dict(p)
   if s=='PubMed':params['term']=f"({p['term']}) AND ({seed})" if test else seed
   if s=='Europe PMC':params['query']=f"({p['query']}) AND ({seed})" if test else seed
   if s=='OpenAlex':
    if test:params['filter']+=',doi:'+seed
    else:params={'filter':'doi:'+seed,'per_page':3}
   url=host+'?'+urllib.parse.urlencode(params)
   v={'rota':'consulta temática' if test else 'indexação conhecida','url':url}
   try:
    with urllib.request.urlopen(url,timeout=9) as f:j=json.load(f);v['http']=f.status
    v['n']=int(j['esearchresult']['count']) if s=='PubMed' else j['hitCount'] if s=='Europe PMC' else j['meta']['count']
   except Exception as e:v['falha']=str(e)
   values.append(v);time.sleep(.5)
  ans.append(dict(fonte=s,controle=seed,finalidade=desc,testes=values))
 return ans
with ThreadPoolExecutor(max_workers=3) as pool:
 fs=[pool.submit(execute,k,[x for x in pairs if x[0]==k]) for k in ('PubMed','Europe PMC','OpenAlex')]
 out=sum((x.result() for x in fs),[])
print(json.dumps(out,indent=2,ensure_ascii=False))
