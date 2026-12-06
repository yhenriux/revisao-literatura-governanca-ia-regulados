"""Descoberta complementar por DOI relacionado na API pública DataCite; relação não prova identidade."""
import argparse,csv,hashlib,json,re,time,datetime
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlencode,urlsplit
from recuperar import fetch
MATCH={'isversionof','hasversion','isnewversionof','ispreviousversionof','isidenticalto','isvariantformof','isoriginalformof','isformatof','hasformat','ispublishedin'}
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--limite',type=int,default=100);o=p.parse_args()
 v=o.raiz/'privado'; d=v/'06_descoberta_datacite';d.mkdir(exist_ok=True)
 all_prior=[json.loads(f.read_text()) for f in sorted(d.glob('*.json'))]
 last_pause=max((x.get('pausa_ate',0) for x in all_prior),default=0)
 if last_pause>time.time():print('DataCite em pausa pela resposta anterior');return
 seen={a for x in all_prior if x['http']==200 and not x['truncado'] for a in x['consulta_dois']}
 queue=list(csv.DictReader((v/'06_fila_documentos.csv').open(encoding='utf-8-sig'),delimiter=';'))
 rows={x['doi'].lower():x for x in queue if not x['arquivo'] and x['doi'].lower() not in seen and re.fullmatch(r'10\.\d{4,9}/[a-z0-9_./()+;:-]+',x['doi'].lower())}
 keys=sorted(rows,key=lambda x:(rows[x]['classificacao_pos_auditoria']!='potencialmente_elegivel',x))[:max(0,o.limite)]
 bundles=[keys[i:i+20] for i in range(0,len(keys),20)]
 while bundles:
  ds=bundles.pop(0)
  query=' OR '.join('relatedIdentifiers.relatedIdentifier:"'+x+'"' for x in ds)
  u='https://api.datacite.org/dois?'+urlencode({'query':query,'page[size]':100})
  status,why,b,retry,_=fetch(u,10*1024*1024,16)
  try:data=json.loads(b or b'{}')
  except (ValueError,TypeError):data={}
  total=int(data.get('meta',{}).get('total',0));matches=[]
  for item in data.get('data',[]):
   attr=item.get('attributes',{}); deposit=attr.get('doi',''); landing=attr.get('url','')
   if not deposit or urlsplit(landing).scheme!='https':continue
   for edge in attr.get('relatedIdentifiers',[]):
    target=str(edge.get('relatedIdentifier','')).lower().removeprefix('https://doi.org/')
    relation=str(edge.get('relationType',''))
    if target not in ds or target==deposit or str(edge.get('relatedIdentifierType','')).lower()!='doi' or relation.lower() not in MATCH:continue
    matches.append(dict(doi_relato=target,document_id=rows[target]['document_id'],doi_deposito=deposit,relacao=relation,url=landing,titulos=attr.get('titles',[]),autores=attr.get('creators',[]),ano=attr.get('publicationYear'),direitos=attr.get('rightsList',[]),recurso=attr.get('types',{})))
  result=dict(executado=datetime.datetime.now(datetime.timezone.utc).isoformat(),consulta_dois=ds,url_api=u,http=status,total=total,truncado=total>100,pausa_ate=time.time()+max(3600,retry) if status in (401,403,429,503) else 0,candidatos=matches,nota='Pistas por relação declarada no depósito; versão, autoria, título, direitos e texto ainda a confirmar.')
  f=d/(hashlib.sha256(('|'.join(ds)+result['executado']).encode()).hexdigest()[:22]+'.json')
  f.write_text(json.dumps(result,ensure_ascii=False,indent=2))
  print(status,len(ds),total,len(matches),flush=True)
  if total>100 and len(ds)>1:bundles[:0]=[ds[:len(ds)//2],ds[len(ds)//2:]]
  if status in (401,403,429,503):break
  time.sleep(1.5)
 out={}
 for f in sorted(d.glob('*.json')):
  for x in json.loads(f.read_text())['candidatos']:out[(x['doi_relato'],x['doi_deposito'],x['relacao'])]=x
 (v/'06_pistas_datacite.json').write_text(json.dumps(list(out.values()),ensure_ascii=False,indent=2))
 print('Pistas de versão relacionais cumulativas:',len(out))
if __name__=='__main__':main()
