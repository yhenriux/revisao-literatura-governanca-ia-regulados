import unittest
from promover_repositorios_abertos import accepts
class OpenRepositories(unittest.TestCase):
    def test_public_file_with_explicit_identity(self):
        self.assertTrue(accepts('https://digibug.ugr.es/bitstream/10481/10000/1/version.pdf'))
        self.assertTrue(accepts('https://repository.isls.org//bitstream/1/11085/1/ICLS2024_2495-2496.pdf'))
        self.assertTrue(accepts('https://peer.asee.org/54698.pdf'))
        self.assertTrue(accepts('https://nottingham-repository.worktribe.com/file/47118516/1/Zapataetal%202025'))
        self.assertTrue(accepts('https://deepscienceresearch.com/dsr/catalog/download/495/2238/4223'))
        self.assertTrue(accepts('https://iopscience.iop.org/article/10.1088/1742-6596/3301/1/012001/pdf'))
        self.assertFalse(accepts('https://iopscience.iop.org/article/10.1088/1742-6596/3301/1/012001'))
        self.assertTrue(accepts('https://publikationen.bibliothek.kit.edu/1000193939/182818846'))
        self.assertTrue(accepts('https://www.e3s-conferences.org/articles/e3sconf/pdf/2026/10/e3sconf_ispes2026_03010.pdf'))
        self.assertFalse(accepts('https://publikationen.bibliothek.kit.edu/1000193939'))
        self.assertFalse(accepts('https://open-publishing.org/publications/index.php/APUB/user/login'))
        self.assertTrue(accepts('https://petsymposium.org/popets/2026/popets-2026-0081.pdf'))
        self.assertTrue(accepts('https://openaccess-api.cms-conferences.org/articles/download/979-8-950676-08-6_20'))
        self.assertFalse(accepts('https://openaccess-api.cms-conferences.org/articles/download/979-8-950676-08-6_20#private'))
        self.assertTrue(accepts('https://periodicos.newsciencepubl.com/arace/article/download/12683/13760'))
        self.assertTrue(accepts('https://ijsrcseit.com/home/article/download/CSEIT2612545/CSEIT2612545'))
        self.assertFalse(accepts('https://ijsrcseit.com/home/article/download/CSEIT2612545/profile'))
        self.assertTrue(accepts('https://academica-e.unavarra.es/bitstreams/e844ddac-20cf-4239-bfd8-220a57d6d6ff/download'))
        self.assertTrue(accepts('https://bovine-ojs-tamu.tdl.org/bovine/article/download/9511/9101'))
        self.assertFalse(accepts('https://bovine-ojs-tamu.tdl.org/bovine/article/download/9511/9101?token=private'))
        self.assertTrue(accepts('https://www.jstage.jst.go.jp/article/ipsjjip/34/0/34_322/_pdf'))
        self.assertTrue(accepts('https://www.cogitatiopress.com/mediaandcommunication/article/download/11337/4976'))
        self.assertFalse(accepts('https://www.jstage.jst.go.jp/article/ipsjjip/34/0/34_322/_article'))
        self.assertTrue(accepts("https://proceedings.iclr.cc/paper_files/paper/2025/file/08dabd5345b37fffcbe335bd578b15a0-Paper-Conference.pdf"))
        self.assertFalse(accepts("https://proceedings.iclr.cc/paper_files/paper/2025/file/08dabd5345b37fffcbe335bd578b15a0-Paper-Conference.pdf?token=private"))
        self.assertTrue(accepts("https://doisrpska.nub.rs/index.php/ZJPF/article/download/12460/11951"))
        self.assertFalse(accepts("https://doisrpska.nub.rs/index.php/ZJPF/article/view/12460"))
        self.assertTrue(accepts('https://www.ijcai.org/proceedings/2026/0832.pdf'))
        self.assertFalse(accepts('https://www.ijcai.org/proceedings/2026/0832.pdf?token=private'))
        self.assertTrue(accepts('https://hrcak.srce.hr/file/494749'))
        self.assertFalse(accepts('https://hrcak.srce.hr/article/494749'))
        self.assertTrue(accepts('https://www.dora.lib4ri.ch/eawag/dload/eawag:36969/PDF/view'))
        self.assertFalse(accepts('https://www.dora.lib4ri.ch/eawag/dload/eawag:36969/'))
        self.assertTrue(accepts('https://www.ije.ir/article_191729_3a0f1516da6656a58467ab6a55fdcbb9.pdf'))
        self.assertTrue(accepts('https://isprs-archives.copernicus.org/articles/XLIX-B4-2026/671/2026/isprs-archives-XLIX-B4-2026-671-2026.pdf'))
        self.assertTrue(accepts('https://press.um.si/index.php/ump/catalog/download/1126/1770/6542'))
        self.assertFalse(accepts('https://press.um.si/index.php/ump/catalog/view/1126/1770/6542'))
        self.assertTrue(accepts('https://ora.ox.ac.uk/objects/uuid:aadbf98a-1a6e-404d-b5ea-a7dc69cac2c5/files/r9880vt39w'))
        self.assertFalse(accepts('https://ora.ox.ac.uk/objects/uuid:aadbf98a-1a6e-404d-b5ea-a7dc69cac2c5/files/r9880vt39w?token=private'))
        self.assertTrue(accepts('https://research.aalto.fi/files/234893310/the_case_for_artificial_intelligence_in_qualitative_research.pdf'))
        for u in ['https://digibug.ugr.es.invalid/bitstream/10481/10000/1/version.pdf',
                  'https://digibug.ugr.es/bitstream/10481/10000/1/version.pdf?token=private',
                  'https://digibug.ugr.es/signin/version.pdf',
                  'http://digibug.ugr.es/bitstream/10481/10000/1/version.pdf']:
            self.assertFalse(accepts(u),u)
    def test_new_exact_published_files(self):
        for url in (
            'https://ijere.iaescore.com/index.php/IJERE/article/download/34428/14908',
            'https://periodicos.cerradopub.com.br/bjs/article/download/943/707',
            'https://royalsocietypublishing.org/rsos/article-pdf/doi/10.1098/rsos.250381/6111682/rsos.250381.pdf',
            'https://bdta.abcd.usp.br/directbitstream/16a9d9a9-8ec3-4be5-ac50-5223e10b6d2a/item.pdf',
        ):
            with self.subTest(url=url):
                self.assertTrue(accepts(url))
                self.assertFalse(accepts(url+'?token=private'))
                self.assertFalse(accepts(url+'#session'))
        self.assertFalse(accepts('https://ijere.iaescore.com/index.php/IJERE/article/view/34428'))
    def test_additional_public_journal_exact_paths(self):
        for url in (
            'https://innovacademia.uanl.mx/index.php/revista/article/download/88/52',
            'https://jstc.journals.ekb.eg/article_361557_1a62f0e4ff1b0bfbb6df0bc9936cb6e4.pdf',
            'https://joge.scholasticahq.com/article/158617.pdf',
        ):
            with self.subTest(url=url):
                self.assertTrue(accepts(url))
                self.assertFalse(accepts(url+'?session=private'))
                self.assertFalse(accepts(url.replace('https:','http:')))
        self.assertFalse(accepts('https://innovacademia.uanl.mx/index.php/revista/article/view/88'))
    def test_no_inferred_download_or_query(self):
        a='https://www.ijsrcseit.com/index.php/home/article/download/CSEIT2511420/CSEIT2511420'
        self.assertTrue(accepts(a))
        self.assertFalse(accepts(a.replace('/download/','/view/')))
        self.assertFalse(accepts(a+'?token=123'))
    def test_no_retry_on_denied_or_cooling_www_alias(self):
        import contextlib
        import io
        import json
        import sqlite3
        import tempfile
        import time
        from pathlib import Path
        from promover_repositorios_abertos import main
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp)
            (root/'privado').mkdir()
            db=sqlite3.connect(root/'privado'/'06_operacao.sqlite')
            with db:
                db.executescript("""
                CREATE TABLE doc(id TEXT, truth TEXT, payload TEXT);
                CREATE TABLE route(id TEXT, doc TEXT, url TEXT, host TEXT, state TEXT,kind TEXT,version TEXT,source TEXT,allowed INTEGER);
                CREATE TABLE attempt(doc TEXT,url TEXT,code TEXT);
                CREATE TABLE host(name TEXT,next_at REAL,reason TEXT);
                CREATE TABLE lease_live(route TEXT);
                """)
                for i in (1,2,3):
                    z=str(i)
                    db.execute('INSERT INTO doc VALUES (?,?,?)',(z,'a recuperar',json.dumps(dict(doi='10.1234/p'+z,title='Artigo sobre governança'))))
                    db.execute('INSERT INTO route VALUES (?,?,?,?,?,?,?,?,?)',(z,z,
                       f'https://www.ijsrcseit.com/index.php/home/article/download/CSEIT0000{z}/CSEIT0000{z}',
                       'www.ijsrcseit.com','outra_estrategia','pdf_oa_indicado','publishedVersion','catálogo',0))
                db.execute('INSERT INTO attempt VALUES (?,?,?)',('1','https://ijsrcseit.com/home/article/view/1','403'))
                db.execute('INSERT INTO host VALUES (?,?,?)',('ijsrcseit.com',time.time()+180,'503'))
            with contextlib.redirect_stdout(io.StringIO()):
                main(root)
            self.assertEqual(db.execute("SELECT COUNT(*) FROM route WHERE allowed=1").fetchone()[0],0)
            with db:db.execute('DELETE FROM host')
            with contextlib.redirect_stdout(io.StringIO()):
                main(root)
            self.assertEqual(db.execute("SELECT id FROM route WHERE allowed=1 ORDER BY id").fetchall(),[('2',),('3',)])
    def test_openaire_institution_file_boundaries(self):
        from promover_repositorios_abertos import official_openaire_file
        self.assertTrue(official_openaire_file('https://escholarship.org/content/qt69q9m07s/qt69q9m07s.pdf'))
        self.assertFalse(official_openaire_file('https://escholarship.org/content/qt69q9m07s/qt70q9m07s.pdf'))
        self.assertTrue(official_openaire_file('https://repository.ubn.ru.nl//bitstream/handle/2066/304709/304709.pdf'))
        self.assertFalse(official_openaire_file('https://repository.ubn.ru.nl//bitstream/handle/2066/304709/304710.pdf'))
        self.assertFalse(official_openaire_file('https://backend.orbit.dtu.dk/ws/files/387238832/1-s2.0-S2666920X24001577-main.pdf?token=x'))
        self.assertTrue(official_openaire_file('https://backend.orbit.dtu.dk/ws/files/387238832/1-s2.0-S2666920X24001577-main.pdf'))
