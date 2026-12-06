"""Schedule observed official SCITEPRESS PDFs in the existing retrieval worker."""
import argparse, datetime, json, re, sqlite3
from pathlib import Path
from urllib.parse import urlsplit
from recuperar import digest, save

HOST='www.scitepress.org'
PATH=re.compile(r'^/Papers/(20[0-9]{2})/([1-9][0-9]{4,7})/\2\.pdf$')
DOI=re.compile(r'^10\.5220/([0-9]{8})[0-9]{8}$')

def catalogued_pdf(url,doi):
    if not isinstance(url,str) or not isinstance(doi,str):return False
    x=urlsplit(url);m=PATH.fullmatch(x.path);d=DOI.fullmatch(doi)
    return bool(x.scheme=='https' and x.netloc==HOST and not x.fragment and not x.query
                and m and d and int(m[2])==int(d[1]))

def enqueue(root, entries):
    root=Path(root);p=root/'privado';proof=p/'06_evidencias_scitepress'
    proof.mkdir(exist_ok=True)
    records={}
    with sqlite3.connect(p/'06_operacao.sqlite',timeout=8) as conn:
        conn.execute('BEGIN IMMEDIATE')
        for item in entries:
            doc=item['doc'];doi=item['doi'];u=item['pdf']
            if not re.fullmatch(r'DOC-[0-9a-f]{16}', doc) or not catalogued_pdf(u,doi):raise ValueError('Identificação de relato, DOI ou URL inválida')
            row=conn.execute('SELECT truth,payload FROM doc WHERE id=?',(doc,)).fetchone()
            if not row or json.loads(row[1])['doi'].lower()!=doi:raise ValueError('DOI não corresponde à fila congelada')
            if row[0]=='texto_recuperado_conferido':continue
            if not item.get('pagina') or urlsplit(item['pagina']).netloc!=HOST:raise ValueError('Falta página editorial original')
            if conn.execute('SELECT 1 FROM attempt WHERE doc=? AND (url=? OR (url LIKE ? AND code IN (\'401\',\'403\')))',(doc,u,'https://'+HOST+'/%')).fetchone():continue
            rk=digest(doc+' '+u)
            if conn.execute('SELECT 1 FROM lease_live WHERE route=?',(rk,)).fetchone():continue
            n=conn.execute("""INSERT INTO route(id,doc,url,host,source,kind,version,allowed,state)
                VALUES(?,?,?,?,?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET allowed=1,state='pendente'
                WHERE route.state='outra_estrategia'""",(rk,doc,u,HOST,
                    'Busca dirigida: ligação editorial verificada pelo DOI e pelo catálogo público',
                    'pdf_oa_indicado','publishedVersion',1,'pendente')).rowcount
            if n:
                records[doc]=dict(item,enfileirado_utc=datetime.datetime.now(datetime.timezone.utc).isoformat())
    for doc, row in records.items():save(proof/(doc+'.json'),row)
    return records

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('pistas',type=Path,help='JSON com a lista de URLs observadas, não inferidas')
    p.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1])
    a=p.parse_args()
    print(json.dumps({'rotas_enfileiradas':len(enqueue(a.raiz,json.loads(a.pistas.read_text())))},ensure_ascii=False))

if __name__=='__main__':main()
