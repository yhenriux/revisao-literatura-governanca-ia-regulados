"""Promote direct catalogued routes only on proven hosts, retaining every refusal and lease."""
import argparse,collections,json,re,sqlite3,time
from pathlib import Path
from urllib.parse import urlsplit
from pmc_oai import NO_DIRECT
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1]);a=p.parse_args()
 d=sqlite3.connect(a.raiz/'privado'/'06_operacao.sqlite',timeout=10);d.row_factory=sqlite3.Row
 hist=list(d.execute('SELECT doc,url,code,outcome FROM attempt'))
 hosts=collections.Counter(urlsplit(x['url']).hostname for x in hist if x['outcome']=='recuperado_conferido')
 denied={(x['doc'],urlsplit(x['url']).hostname) for x in hist if x['code'] in ('401','403','429','503')}
 previous={(x['doc'],x['url']) for x in hist}
 c=[]
 for r in d.execute("""SELECT r.*,d.payload FROM route r JOIN doc d ON d.id=r.doc
    LEFT JOIN host h ON h.name=r.host
    WHERE r.state='outra_estrategia' AND r.kind='pdf_oa_indicado' AND r.version='publishedVersion'
    AND d.truth!='texto_recuperado_conferido' AND coalesce(h.next_at,0)<=?""",(time.time(),)):
    u=urlsplit(r['url']); key=(r['doc'],r['url']); payload=json.loads(r['payload'])
    if r['host'] in NO_DIRECT or not hosts[r['host']] or (r['doc'],r['host']) in denied or key in previous or not payload['doi']:continue
    if u.scheme!='https' or u.netloc!=u.hostname or not re.search(r'\.pdf$|/article/download/|/article-pdf/|/fulltext-pdf/',u.path,re.I):continue
    if re.search(r'jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon',payload['title'],re.I):continue
    c.append((r['id'],r['host']))
 with d:
    for k,h in c:d.execute("UPDATE route SET state='pendente',allowed=1 WHERE state='outra_estrategia' AND id=?",(k,))
 print(json.dumps(dict(rotas_promovidas=len(c),dominios=dict(collections.Counter(h for _,h in c)),nota='Mesma fila SQLite com leases; sem tarefa duplicada e sem repetir recusas.'),ensure_ascii=False))
if __name__=='__main__':main()
