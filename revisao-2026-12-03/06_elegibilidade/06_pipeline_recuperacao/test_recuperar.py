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
if __name__=='__main__':unittest.main()
