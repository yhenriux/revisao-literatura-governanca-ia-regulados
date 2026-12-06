import unittest
from recuperar import eligible_route, norm_url, retry_delay, attempt_id
class Guardrails(unittest.TestCase):
    def test_pdf_restrictions(self):
        self.assertTrue(eligible_route('https://repository.example.edu/a.pdf','pdf_oa_indicado'))
        self.assertTrue(eligible_route('https://smw.ch/index.php/smw/article/download/3954/6066','pdf_indicado_s2'))
        for u in ['http://repository.example.edu/test.pdf','https://repository.example.edu.evil.invalid/test.pdf',
                  'https://repository.example.edu@evil.invalid/test.pdf','https://pmc.ncbi.nlm.nih.gov/login/a.pdf',
                  'https://arxiv.org/pdf/1234.1234','https://doi.org/10.1029/test.pdf']:
            self.assertFalse(eligible_route(u,'pdf_indicado_s2'),u)
        self.assertFalse(eligible_route('https://repository.example.edu/a.pdf','pagina_oa_indicada'))
    def test_backoff(self):
        self.assertEqual(retry_delay('240'),240)
        self.assertEqual(retry_delay('invalid'),0)
    def test_attempt_reimport_stable(self):
        a=('DOC-0','https://repository.example.edu/Cópia.pdf','2026-12-06T12:00:00Z',200,'recuperado_conferido')
        self.assertEqual(attempt_id(*a),attempt_id(a[0],norm_url(a[1]),a[2],str(a[3]),a[4]))
        self.assertNotEqual(attempt_id(*a),attempt_id(*a[:-1],'tentativa_sem_validacao'))
class CrossrefBackoff(unittest.IsolatedAsyncioTestCase):
    async def test_editor_200_is_not_crossref_503(self):
        import asyncio,json,tempfile,time
        from pathlib import Path
        from recuperar import Queue
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)
            (p/'privado'/'tentativas').mkdir(parents=True)
            q=Queue(p)
            r=dict(id='id',doc='DOC-test',host='smw.ch',url='https://smw.ch/paper.pdf',
                   source='test',kind='pdf_oa_indicado',n=0,
                   payload=json.dumps(dict(record_id='R1',document_id='DOC-test')))
            barrier=time.time()+4000
            with q.db:
                q.db.execute('INSERT INTO host VALUES (?,?,?)',('api.crossref.org',barrier,'503'))
                q.db.execute('INSERT INTO route(id,doc,url,host,source,kind,n) VALUES (:id,:doc,:url,:host,:source,:kind,:n)',r)
            original=b'%PDF-1.7 test %%EOF'
            with patch('recuperar.fetch',return_value=(200,'',original,0,0.1)) as fetch:
                await q.one(r,asyncio.Semaphore(1),1)
            self.assertEqual(fetch.call_count,1)
            self.assertEqual((q.raw/'id.unverified.pdf').read_bytes(),original)
            self.assertEqual(q.db.execute('SELECT code FROM attempt').fetchone()[0],'200')
            self.assertEqual(q.db.execute("SELECT next_at FROM host WHERE name='api.crossref.org'").fetchone()[0],barrier)
            self.assertLess(q.db.execute("SELECT next_at FROM host WHERE name='smw.ch'").fetchone()[0],time.time()+5)
            q.db.close()
            q.lock.close()

if __name__=='__main__':unittest.main()
