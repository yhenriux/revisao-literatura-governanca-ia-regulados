"""Reconcile saved PDFs against cached exact-DOI Crossref metadata without network I/O."""
import argparse
import json
import sqlite3
import subprocess
import uuid
from pathlib import Path
from recuperar import attempt_id, utc

def main(root, docs=()):
    p=root/'privado'; raw=p/'pipeline_raw'
    c=sqlite3.connect(p/'06_operacao.sqlite',timeout=12)
    n=0
    owner='revalidar:'+str(uuid.uuid4())
    pending=dict((f.name.split('.')[0],f) for f in raw.glob('*.unverified.pdf'))
    # Scoped revalidations of already parsed payloads are explicitly named.
    for doc in docs:
        for (key,) in c.execute("SELECT id FROM route WHERE doc=? AND state='tentado'",(doc,)):
            pdf=raw/(key+'.pdf')
            if pdf.is_file():pending.setdefault(key,pdf)
    for key,f in sorted(pending.items()):
        r=c.execute("""SELECT r.id,r.doc,r.url,r.host,d.payload FROM route r JOIN doc d ON d.id=r.doc
            WHERE r.id=? AND r.state='tentado' AND d.truth!='texto_recuperado_conferido'""",
            (key,)).fetchone()
        if not r:continue
        key,doc,u,host,payload=r
        if docs and doc not in docs:continue
        if not f.stat().st_size:continue
        m=raw/(doc+'.crossref.json')
        if not m.is_file():continue
        cr=json.loads(m.read_text())['message']
        row=json.loads(payload)
        if cr['DOI'].lower()!=row['doi'].lower():continue
        receipt=p/'tentativas'/f'{doc}.json'
        with c:
            c.execute('BEGIN IMMEDIATE')
            accepted=c.execute("INSERT OR IGNORE INTO lease_live VALUES (?,?,?,?,?)",(key,doc,host,owner,utc())).rowcount
        if not accepted:continue
        try:
            j=json.loads(receipt.read_text())
            original=[a for a in j['calls'] if a['url']==u and a['http_status']==200 and a['resultado']=='tentativa_sem_validacao']
            if len(original)!=1 or j.get('data'):continue
            old=original[0]
            label='repositório universitário aberto' if host in ('biblio.ugent.be','digibug.ugr.es','repository.isls.org') or 'repository' in host else 'editora'
            res=subprocess.run(['python','registrar_pdf_dirigido.py',doc,str(f),str(m),u,'https://doi.org/'+row['doi'],label,'--revalidar-http-200'],cwd=root,capture_output=True,text=True,timeout=24)
            if res.returncode!=0:continue
            after=json.loads(receipt.read_text())
            new=[a for a in after['calls'] if a['url']==u and a['executado_utc']==old['executado_utc'] and a['resultado']=='recuperado_conferido']
            if len(new)!=1 or not after.get('data') or len(j['calls'])!=len(after['calls']):raise RuntimeError(doc)
            a=new[0]
            with c:
                c.execute('BEGIN IMMEDIATE')
                c.execute("DELETE FROM attempt WHERE id=?",(attempt_id(doc,u,old['executado_utc'],200,old['resultado']),))
                c.execute("INSERT OR REPLACE INTO attempt VALUES(?,?,?,?,?,?,?,?)",(attempt_id(doc,u,a['executado_utc'],200,a['resultado']),doc,u,a['executado_utc'],'200',a.get('duracao_s'),a['resultado'],a['motivo']))
                c.execute("UPDATE route SET state='recuperado' WHERE id=?",(key,))
                c.execute("UPDATE route SET state='copia_existente' WHERE doc=? AND id!=? AND state IN ('pendente','aguardar')",(doc,key))
                c.execute("UPDATE doc SET truth='texto_recuperado_conferido' WHERE id=?",(doc,))
            n+=1
        finally:
            with c:c.execute("DELETE FROM lease_live WHERE route=? AND owner=?",(key,owner))
    print(json.dumps({'revalidados':n}))

if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1]);a.add_argument('--doc',action='append',default=[]);args=a.parse_args();main(args.raiz.resolve(),args.doc)
