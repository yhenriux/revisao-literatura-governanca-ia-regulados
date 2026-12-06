"""Promote direct published files catalogued at official open repositories and publishers."""
import argparse,collections,json,re,sqlite3
from pathlib import Path
from urllib.parse import urlsplit
REPOS={
'peer.asee.org':r'/[0-9]+[.]pdf',
'nottingham-repository.worktribe.com':r'/file/[0-9]+/[0-9]+/[a-z0-9._%()-]+',
'deepscienceresearch.com':r'/(?:index[.]php/)?dsr/catalog/download/[0-9]+/[0-9]+/[0-9]+',
'iopscience.iop.org':r'/article/10[.]1088/[0-9X-]+/[0-9]+/[0-9]+/[0-9]+/pdf',
'biblio.ugent.be':r'/publication/[0-9A-Z]+/file/[0-9A-Z]+\.pdf',
'digibug.ugr.es':r'/bitstream/10481/[0-9]+/[0-9]+/[^/]+\.pdf',
'repository.isls.org':r'//?bitstream/1/[0-9]+/[0-9]+/ICLS[0-9_\-]+\.pdf',
'iris.unito.it':r'/bitstream/2318/[0-9]+/[0-9]+/[^/]+\.pdf',
'repositum.tuwien.at':r'/bitstream/20[.]500[.]12708/[0-9]+/[0-9]+/[^/]+\.pdf'}
def accepts(u):
    p=urlsplit(u); rx=REPOS.get(p.netloc)
    return bool(p.scheme=='https' and rx and not p.fragment and not p.query and re.fullmatch(rx,p.path,re.I))
def main(root):
    db=sqlite3.connect(root/'privado'/'06_operacao.sqlite',timeout=8);out=collections.Counter()
    with db:
        db.execute('BEGIN IMMEDIATE')
        rows=db.execute("""SELECT r.id,r.doc,r.url,r.host,d.payload FROM route r JOIN doc d ON d.id=r.doc
               WHERE r.state='outra_estrategia' AND r.kind='pdf_oa_indicado' AND r.version='publishedVersion'
               AND d.truth!='texto_recuperado_conferido'""").fetchall()
        for k,d,u,h,doc in rows:
            m=json.loads(doc)
            if not m['doi'] or not accepts(u) or re.search(r'jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon',m['title'],re.I):continue
            if db.execute("SELECT 1 FROM attempt WHERE doc=? AND (url=? OR (url LIKE ? AND code IN ('401','403')))",
                          (d,u,'https://'+h+'/%')).fetchone():continue
            out[h]+=db.execute("""UPDATE route SET state='pendente',allowed=1,source=source||' / fonte pública oficial'
                               WHERE id=? AND state='outra_estrategia' AND id NOT IN (SELECT route FROM lease_live)""",(k,)).rowcount
    print(json.dumps(dict(promovidas=sum(out.values()),dominios=dict(out)),ensure_ascii=False))
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1])
    main(a.parse_args().raiz)
