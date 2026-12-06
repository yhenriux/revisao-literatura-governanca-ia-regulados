"""Fill exact Crossref cache for previously acquired bytes; never fetch those PDFs again."""
import argparse, json, sqlite3, time
from pathlib import Path
from urllib.parse import quote
from recuperar import BLOCK, fetch, save, utc

def run(root, limit):
    p=root/'privado'; raw=p/'pipeline_raw'
    c=sqlite3.connect(p/'06_operacao.sqlite',timeout=12)
    seen=set(); audit=p/'06_metadados_quarentena'; audit.mkdir(exist_ok=True)
    for f in sorted(raw.glob('*.unverified.pdf')):
        r=c.execute("SELECT d.id,d.payload FROM route r JOIN doc d ON d.id=r.doc WHERE r.id=? AND r.state='tentado' AND d.truth!='texto_recuperado_conferido'",(f.name.split('.')[0],)).fetchone()
        if not r:continue
        doc,payload=r; m=json.loads(payload); doi=m['doi'].lower()
        out=raw/(doc+'.crossref.json')
        if not doi or doi in seen or out.exists():continue
        prev=audit/(doc+'.json')
        if prev.is_file():
            old=json.loads(prev.read_text())
            # An exact-DOI 404 requires a different registration source, not repeated polling.
            if old.get('doi')==doi and old.get('status')==404:continue
        if len(seen)>=limit:break
        with c:
            c.execute("BEGIN IMMEDIATE")
            h=c.execute("SELECT next_at FROM host WHERE name='api.crossref.org'").fetchone()
            if h and h[0]>time.time():
                print(json.dumps(dict(espera_ate_epoch=h[0])));break
            if c.execute("SELECT 1 FROM lease_live LIMIT 1").fetchone():
                print('Aquisição em andamento; adiada a hidratação dos metadados.');break
            # Reserve the shared Crossref window before requesting. This is not a publisher request.
            c.execute("INSERT INTO host VALUES (?,?,?) ON CONFLICT(name) DO UPDATE SET next_at=max(next_at,excluded.next_at),reason=excluded.reason",
                      ('api.crossref.org',time.time()+18,'consulta DOI em curso'))
        seen.add(doi)
        code,_,b,ra,elapsed=fetch('https://api.crossref.org/works/'+quote(doi,safe='/'),2*1024*1024,14)
        result='sem confirmação'
        if code==200 and b:
            try:
                j=json.loads(b)
                if j['message']['DOI'].lower()==doi:save(out,j);result='DOI exato'
            except (KeyError,TypeError,ValueError):pass
        with c:
            nt=time.time()+(max(ra,3600) if code in BLOCK or code in (401,403) else 2.5)
            # Do not clear any reservation concurrently extended by a different caller.
            c.execute("UPDATE host SET next_at=?,reason=? WHERE name=? AND reason='consulta DOI em curso'",(nt,str(code),'api.crossref.org'))
        a=dict(document_id=doc,doi=doi,utc=utc(),status=code,resultado=result,tempo=round(elapsed,2))
        save(audit/(doc+'.json'),a);print(json.dumps(a,ensure_ascii=False),flush=True)
        if code in BLOCK or code in (401,403):break
        time.sleep(2.6)

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--limite',type=int,default=7)
    a.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1]);x=a.parse_args()
    run(x.raiz.resolve(),min(max(0,x.limite),14))
