"""Enriquecimento conservador: não reescreve os brutos nem cria decisões."""
import argparse,csv,hashlib,html,json,re,unicodedata,urllib.parse,urllib.request
from collections import Counter,defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from pathlib import Path
from xml.etree import ElementTree as ET

def read(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,items,fields=None):
 with p.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=fields or list(items[0]));w.writeheader();w.writerows(items)
def jl(p):
 if p.is_file():
  for line in p.open(encoding='utf-8'):
   if line.strip():yield json.loads(line)
def norm(x):return ' '.join(re.findall(r'[^\W_]+',unicodedata.normalize('NFKD',x or '').encode('ascii','ignore').decode().lower()))
def clean(x):return ' '.join(html.unescape(re.sub(r'<[^>]+>',' ',x or '')).split())
def doi(x):return re.sub(r'^(https?://(dx\.)?doi.org/|doi:\s*)','',(x or '').strip().lower())
def sha(x):return hashlib.sha256(x).hexdigest()
def js(p,o):p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def years(item):return {str(item[k]['date-parts'][0][0]) for k in ('published','published-online','published-print','issued') if item.get(k,{}).get('date-parts') and item[k]['date-parts'][0]}
def first(x):return set(norm(re.split(r';|, ',x or '',maxsplit=1)[0]).split())
def epmc(out,lookup):
 raw=out/'respostas_epmc';raw.mkdir(exist_ok=True)
 keys=list(lookup)
 jobs=[keys[i:i+15] for i in range(0,len(keys),15)]
 def get(batch):
  q=' OR '.join(k for k in batch); url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urllib.parse.urlencode(dict(query=q,format='json',resultType='core',pageSize=200))
  id=sha(url.encode())[:20]; p=raw/(id+'.json')
  try:
   if not p.exists():
    req=urllib.request.Request(url,headers={'User-Agent':'CGCF systematic review / bibliographic enrichment','Accept':'application/json'})
    with urllib.request.urlopen(req,timeout=8) as response:b=response.read()
    p.write_bytes(b)
   b=p.read_bytes();x=json.loads(b); found=x['resultList']['result']
   return dict(utc=datetime.now(timezone.utc).isoformat(),url=url,consultas=batch,http=200,arquivo=p.name,sha256=sha(b),total=x['hitCount'],itens=len(found),completo=x['hitCount']==len(found)),found
  except Exception as e:return dict(utc=datetime.now(timezone.utc).isoformat(),url=url,consultas=batch,http=getattr(e,'code',None),erro=type(e).__name__,completo=False),[]
 with ThreadPoolExecutor(max_workers=3) as pool, (out/'epmc_buscas.jsonl').open('w',encoding='utf-8') as log:
  for receipt,found in pool.map(get,jobs):
   print('Europe PMC:',receipt.get('http'),receipt.get('itens'),flush=True)
   log.write(json.dumps(receipt,ensure_ascii=False)+'\n');log.flush()
   yield receipt,found

def run(s,out,online):
 out.mkdir(parents=True,exist_ok=True);base=s/'recorte_aceite_etapa04/base'
 rows=read(base/'04_base_operacional_e_status_doi.csv')
 seed=read(base/'04_registros_identificados.csv')
 assert len(rows)==len({r['record_id'] for r in rows})==5316 and len(seed)==7437
 byid=defaultdict(list)
 for r in seed:byid[r['record_id']].append(r)
 dossier=defaultdict(dict); aug={}; preferred={}
 ndoi={doi(r['doi_documentado']):r['record_id'] for r in rows if r['doi_documentado']}
 idx=defaultdict(list)
 for p in sorted((s/'auditoria_doi_formal/respostas_doi').glob('*.json')):
  b=p.read_bytes()
  try:d=json.loads(b)
  except ValueError:continue
  m=d.get('message') or {}
  if not isinstance(m,dict):continue
  for a in m.get('items',[m]):
   if a.get('DOI'):idx[doi(a['DOI'])].append((a,p.name,sha(b)))
 dirst=[('Crossref','recuperacao_doi_ausente_unificada'),('Europe PMC','recuperacao_epmc_doi'),('DataCite','recuperacao_datacite_doi')]
 for catalog,root in dirst:
  for j in jl(s/root/'recuperacao.jsonl'):
   for a in j.get('resultados',[j]):
    id=a.get('record_id')
    if id:dossier[id][catalog]={k:a[k] for k in ('status','doi','candidatos','correspondencia') if k in a}|{'sha256':j.get('sha256'),'arquivo':j.get('raw_file')}
 for r in rows:
  id=r['record_id']; a=dict(r)
  for j in sorted(byid[id],key=lambda x:(-len(clean(x['abstract'])),x['occurrence_id'])):
   if not a['abstract'] and j['abstract'] and norm(a['title']) and norm(a['title'])==norm(j['title']):
    a['abstract']=clean(j['abstract']);preferred[id,'abstract']=j['source_database']+' / '+j['occurrence_id']+' / '+j['raw_sha256']
  for v,name,h in sorted(idx.get(doi(a['doi_documentado']),[]),key=lambda x:(not x[0].get('abstract'),x[1])):
   t=next(iter(v.get('title',[])),'')
   if not a['abstract'] and norm(t)==norm(a['title']) and v.get('abstract'):
    a['abstract']=clean(v['abstract']);preferred[id,'abstract']='Crossref / '+name+' / '+h
   if norm(t)==norm(a['title']) and v.get('type'):
    a['type_confirmed']=v['type'];a['type_source']='Crossref / '+name+' / '+h
   if norm(t)==norm(a['title']) and years(v):
    a['year_catalog']=','.join(sorted(years(v)));a['year_source']='Crossref / '+name+' / '+h
  a.setdefault('type_confirmed','');a.setdefault('type_source','');a.setdefault('year_catalog','');a.setdefault('year_source','')
  aug[id]=a
 lookup=defaultdict(set)
 for id,a in aug.items():
  if a['abstract'] and a['title']:continue
  if a['pmid']:lookup['EXT_ID:'+a['pmid']].add(id)
  if a['doi_documentado']:lookup['DOI:"'+doi(a['doi_documentado'])+'"'].add(id)
  if not a['pmid'] and not a['doi_documentado'] and a['title']:
   lookup['TITLE_ABS:"'+re.sub(r'["\\\r\n]',' ',a['title'])+'"'].add(id)
 rec=Counter(); reports={}
 if online:
  for receipt,hits in epmc(out,lookup):
   for id in sorted(set.union(set(),*(lookup[k] for k in receipt['consultas']))):
    a=aug[id]; linked=[]
    for h in hits:
     pm=bool(a['pmid'] and a['pmid']==str(h.get('pmid') or ''))
     dm=bool(a['doi_documentado'] and doi(a['doi_documentado'])==doi(h.get('doi')))
     same=bool(norm(a['title']) and norm(a['title'])==norm(h.get('title')))
     author=first(a['authors']) & first(h.get('authorString'))
     titleok=same and str(h.get('pubYear') or '')==a['publication_year'] and any(len(x)>=4 for x in author)
     if (pm and (same or not a['title'])) or (dm and same) or titleok:linked.append(h)
    origin='Europe PMC / '+str(receipt.get('arquivo',''))+' / '+str(receipt.get('sha256',''))
    rec['consultas_recebidas' if receipt['completo'] else 'consultas_falhas_ou_incompletas']+=1
    reports[id]=(origin,'consulta_completa' if receipt['completo'] else 'consulta_incompleta',len(linked))
    if not receipt['completo']:continue
    if not a['title']:
     ts={clean(h.get('title')) for h in linked if h.get('title')}
     if len(ts)==1:a['title']=ts.pop();preferred[id,'title']=origin
    if not a['abstract']:
     ts={clean(h.get('abstractText')) for h in linked if h.get('abstractText')}
     if len(ts)==1:a['abstract']=ts.pop();preferred[id,'abstract']=origin
    if not a['doi_documentado']:
     ds={doi(h.get('doi')) for h in linked if doi(h.get('doi'))}
     if len(ds)==1:
      value=next(iter(ds))
      if value not in ndoi or ndoi[value]==id:
       a['doi_documentado']=value;ndoi[value]=id;preferred[id,'doi_documentado']=origin
       a['status_doi']='DOI confirmado por vínculo bibliográfico na Europe PMC (Etapa 05)'
      else:
       dossier[id]['Europe PMC Etapa 05']={'status':'DOI já vinculado a outro registro; revisar vínculo antes de alteração','doi':value,'outro_registro':ndoi[value],'origem':origin}
 pubmed_source=out/'recuperacao_alternativa/pubmed_metadados.xml'
 pmids={a['pmid']:a for a in aug.values() if a['pmid'] and (not a['title'] or not a['abstract'] or not a['doi_documentado'])}
 pubmed_receipt=None
 if pubmed_source.exists():
  raw_xml=pubmed_source.read_bytes()
  origin='PubMed efetch / '+pubmed_source.name+' / '+sha(raw_xml)
  pubmed_receipt={'endpoint':'https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi','db':'pubmed','retmode':'xml','sha256':sha(raw_xml),'arquivo':pubmed_source.name,'pmids':sorted({a['pmid'] for a in rows if a['pmid'] and (not a['title'] or not a['abstract'])})}
  for node in ET.fromstring(raw_xml):
   book=node.tag=='PubmedBookArticle'
   pmid=node.findtext('BookDocument/PMID' if book else 'MedlineCitation/PMID')
   if pmid not in pmids:continue
   a=pmids[pmid];id=a['record_id'];doc=node.find('BookDocument' if book else 'MedlineCitation/Article')
   if doc is None:continue
   e=doc.find('ArticleTitle')
   if e is None and book:e=doc.find('Book/BookTitle')
   if e is None:continue
   title=clean(''.join(e.itertext()))
   if a['title'] and norm(title)!=norm(a['title']):
    dossier[id]['PubMed Etapa 05']={'status':'PMID encontrado, título divergente; preservar dados de origem','origem':origin}
    continue
   abstract=clean(' '.join((e.get('Label','')+': ' if e.get('Label') else '')+''.join(e.itertext()) for e in doc.findall('Abstract/AbstractText')))
   ds={doi(d.text) for d in node.findall('.//ArticleId') if d.get('IdType')=='doi' and d.text}
   dossier[id]['PubMed Etapa 05']={'status':'PMID e identidade vinculados','origem':origin,'abstract_reportado':bool(abstract),'doi_reportado':sorted(ds),'formato_ncbi':node.tag}
   if title and not a['title']:a['title']=title;preferred[id,'title']=origin
   if abstract and not a['abstract']:a['abstract']=abstract;preferred[id,'abstract']=origin
   if len(ds)==1 and not a['doi_documentado']:
    value=next(iter(ds))
    if value not in ndoi or ndoi[value]==id:
     a['doi_documentado']=value;ndoi[value]=id;preferred[id,'doi_documentado']=origin
     a['status_doi']='DOI confirmado por vínculo bibliográfico no PubMed (Etapa 05)'
    else:dossier[id]['PubMed Etapa 05']['alerta']='DOI já associado a outro relato; não propagar'
 for a in rows:
  if not a['title'] and a['doi']:
   keys=idx.get(doi(a['doi']),[])
   heads=sorted({(next(iter(e.get('title',[])),''),e.get('type',''),src,h) for e,src,h in keys})
   dossier[a['record_id']]['Crossref título ausente']={'status':'candidato não substitui identidade sem título comparável ou vínculo independente','identidade_cadastral':heads}
 if pubmed_receipt:js(out/'recuperacao_alternativa/pubmed_recibo.json',pubmed_receipt)
 audit=[]
 for old in rows:
  id=old['record_id'];a=aug[id]
  if all(old[k] for k in ('title','abstract','doi_documentado')):continue
  ep=reports.get(id,('','sem_reconsulta_EPMC',0))
  audit.append(dict(record_id=id,titulo_original_presente=bool(old['title']),titulo_atual_presente=bool(a['title']),evidencia_titulo=preferred.get((id,'title'),''),resumo_original_presente=bool(old['abstract']),resumo_atual_presente=bool(a['abstract']),evidencia_resumo=preferred.get((id,'abstract'),''),doi_declarado_original=old['doi'],doi_confirmado_original=old['doi_documentado'],doi_confirmado_atual=a['doi_documentado'],evidencia_doi_novo=preferred.get((id,'doi_documentado'),''),estado_doi_original=old['status_doi'],estado_doi_atual=a['status_doi'],fundamento_original=old['evidencia_status_doi_json'],consultas_anteriores=json.dumps(dossier[id],ensure_ascii=False),rastreio_epmc=ep[0],estado_epmc=ep[1],candidatos_vinculados_epmc=ep[2]))
 write(out/'05_auditoria_metadados.csv',audit)
 write(out/'05_base_metadados_consolidada.csv',list(aug.values()))
 summary={'linhas':len(rows),'linhas_com_alerta_auditadas':len(audit),'estado_doi_5316':dict(Counter(x['status_doi'] for x in aug.values())),'consultas_por_registro':dict(rec)}
 for k in ('title','abstract','doi_documentado'):
  summary[k]={'ausentes_antes':sum(not a[k] for a in rows),'ausentes_depois':sum(not a[k] for a in aug.values()),'recuperados':sum(f==k for _,f in preferred)}
 js(out/'05_metadados_contagens.json',summary);print(json.dumps(summary,ensure_ascii=False),flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('e04',type=Path);p.add_argument('out',type=Path);p.add_argument('--online',action='store_true');a=p.parse_args();run(a.e04,a.out,a.online)
