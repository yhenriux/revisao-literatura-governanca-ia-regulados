"""Offline verification of SCITEPRESS PDFs whose publisher DOI and pagination agree."""
import argparse, datetime as dt, hashlib, json, re, sqlite3, subprocess, unicodedata
from pathlib import Path
from enfileirar_scitepress import HOST,catalogued_pdf
from recuperar import attempt_id,save

def words(s):
    return ' '.join(re.findall(r'\w+', ''.join(x for x in unicodedata.normalize('NFKD',s.lower().replace('ı','i')) if not unicodedata.combining(x))))

def verify(pages,doi,doc,cr):
    title=words(doc['title']); front=words(pages[0]); full=' '.join(pages)
    year=doc['publication_year']
    m=re.fullmatch(r'(\d+)[–-](\d+)',cr.get('page',''))
    if (len(full.split())<900 or not m or doi not in pages[0].lower() or doi!=cr.get('DOI','').lower()
        or title not in front or title not in [words(a) for a in cr.get('title',[])]
        or year not in pages[0] or cr.get('published',{}).get('date-parts',[[None]])[0][0]!=int(year)
        or not re.search(r'(?im)^(?:[ \t]*references(?:[ \t]{8,}[^\n]+)?|.+?[ \t]{8,}references)[ \t]*$',full)
        or not re.search(r'(?i)CC BY-NC-ND 4\.0',pages[0])):return False
    first,last=map(int,m.groups())
    if len(pages)!=last-first+1 or not re.search(r'[, ]'+str(first)+r'[–-]'+str(last)+r'\b',pages[0]):return False
    if any(pg.strip().splitlines()[-1].strip()!=str(i) for i,pg in enumerate(pages[1:],first+1)):return False
    row_auth=doc['authors'].split(';')
    meta=cr.get('author',[])
    if len(row_auth)<2 or len(meta)!=len(row_auth):return False
    for i,a in enumerate(meta[:2]):
        core=set(words(a.get('given','')+' '+a.get('family','')).split())
        if len(core)<2 or not core <= set(words(row_auth[i]).split()) or not core <= set(front.split()):return False
    return True

def reconcile(root,docs):
    p=root/'privado'
    c=sqlite3.connect(p/'06_operacao.sqlite',timeout=8); n=0
    for doc in docs:
        row=c.execute('SELECT payload FROM doc WHERE id=? AND truth!=?',(doc,'texto_recuperado_conferido')).fetchone()
        if not row:continue
        m=json.loads(row[0]); doi=m['doi'].lower()
        for k,u in c.execute("select id,url from route where doc=? and host=? and state='tentado'",(doc,HOST)).fetchall():
            if not catalogued_pdf(u,doi):continue
            try:
                path=p/'pipeline_raw'/f'{k}.pdf'
                data=path.read_bytes(); cr=json.loads((p/'pipeline_raw'/f'{k}.crossref.json').read_text())['message']
                if not data.startswith(b'%PDF-') or b'%%EOF' not in data[-4096:]:continue
                layout=subprocess.run(['pdftotext','-layout',str(path),'-'],check=True,capture_output=True,timeout=15).stdout.decode()
                pages=[s for s in layout.split('\f') if s.strip()]
                if not pages or not verify(pages,doi,m,cr):continue
            except (OSError,ValueError,KeyError,IndexError,subprocess.SubprocessError):continue
            h=hashlib.sha256(data).hexdigest()
            with c:
                c.execute('BEGIN IMMEDIATE')
                if c.execute('select 1 from lease_live where doc=?',(doc,)).fetchone():continue
                f=p/'tentativas'/f'{doc}.json'; j=json.loads(f.read_text())
                if j.get('data'):continue
                cur=next((a for a in j['calls'] if a['url']==u and a['http_status']==200 and a['resultado']=='tentativa_sem_validacao'),None)
                if not cur:continue
                old=dict(cur)
                why='Verificação local do HTTP 200 original, sem novo download. DOI no PDF e Crossref, dois autores, título, paginação integral e referências conferidos; variantes de nomes mantidas na matriz.'
                cur.update(resultado='recuperado_conferido',motivo=why)
                a,b=(attempt_id(doc,u,cur['executado_utc'],200,s['resultado']) for s in (old,cur))
                if c.execute('update attempt set id=?,outcome=?,detail=? where id=?',(b,cur['resultado'],why,a)).rowcount!=1:continue
                z=p/'06_fulltext'/f'{doc}.pdf'; tmp=z.with_suffix('.scitepress-staging'); tmp.write_bytes(data); tmp.replace(z)
                page='https://doi.org/'+doi
                j['data']=dict(arquivo=z.name,sha256=h,titulo_conferido=m['title'],doi_conferido=doi,
                    autor_conferido=m['authors'].split(';')[0],anos_jats=m['publication_year'],
                    licenca='CC BY-NC-ND 4.0 declarada no exemplar; acervo privado pelo critério do projeto',
                    versao='PDF integral da edição publicada',palavras_corpo=len(layout.split()),
                    alerta='Autorias abreviadas ou expandidas conciliadas; ano do evento/publicação distinguido do aviso autoral.',pagina_autorizada=page)
                save(p/'06_evidencias_editor_dirigido'/f'{doc}.json',dict(
                    arquivo_pdf=u,pagina_fonte=page,paginas=cr['page'],recibo_http_original=old,
                    sha256=h,reconciliado_utc=dt.datetime.now(dt.timezone.utc).isoformat(),metadados_crossref=cr))
                save(f,j)
                c.execute("update route set state='recuperado' where id=?",(k,))
                c.execute("update route set state='copia_existente' where doc=? and id!=? and state in ('pendente','aguardar')",(doc,k))
                c.execute("update doc set truth='texto_recuperado_conferido' where id=?",(doc,))
                print(doc,h,cr['page']);n+=1
                break
    return n

def main():
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('docs',nargs='+');p=a.parse_args()
    print('PDFs reconciliados:',reconcile(Path(__file__).resolve().parents[1],p.docs))
if __name__=='__main__':main()
