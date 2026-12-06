import unittest
import html_oa
import intech_html

U='https://www.intechopen.com/chapters/123456'
D=dict(doi='10.5772/intechopen.12345',title='An example of a book chapter',authors='Ana Teste',publication_year='2025')
KEYS=dict(citation_fulltext_html_url=U,citation_doi=D['doi'],citation_title=D['title'],
          authors=D['authors'],citation_publication_date='2025-05-05')
KEYS.update({'dc.identifier':D['doi'],'dc.accessrights':'open-access'})
B=(''.join(f'<meta name="{k}" content="{v}">' for k,v in KEYS.items())
   +'<h2>1. Introduction</h2><p>'+'semantic sentence '*650+'</p>'
   +''.join(f'<a href="#B{i}">{i}</a>' for i in range(1,7))
   +'<h2>2. Conclusion</h2><p>Body conclusion.</p><div id="references"><h2>References</h2>'
   +''.join(f'<li id="B{i}">Reference {i}</li>' for i in range(1,7))
   +'</div><p class="copyright"><a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a></p>').encode()
class TestIntech(unittest.TestCase):
    def test_canonical_public_link(self):
        self.assertTrue(html_oa.allowed(U))
        self.assertFalse(html_oa.allowed(U+'?token=example'))
        self.assertFalse(html_oa.allowed('https://www.intechopen.com/account/login'))
        self.assertEqual(intech_html.chapter_page('https://www.intechopen.com/citation-pdf-url/123456'),U)
    def test_require_body_bibliography_and_license(self):
        self.assertGreater(html_oa.verify(B,D,U)[0]['palavras_corpo'],1000)
        self.assertIsNone(html_oa.verify(B,D,U+'7')[0])
        self.assertIsNone(html_oa.verify(B.replace(b'id="B',b'id="C'),D,U)[0])
        self.assertIsNone(html_oa.verify(B.replace(b'class="copyright"',b'class="footer"'),D,U)[0])
        self.assertIsNone(html_oa.verify(B.replace(b'semantic sentence ',b''),D,U)[0])

    def test_quarantine_only_identity_anchored_candidates(self):
        self.assertTrue(intech_html.public_candidate(B,D,U))
        self.assertFalse(intech_html.public_candidate(B,D,U+'7'))
        self.assertFalse(intech_html.public_candidate(B,dict(D,doi='10.5772/intechopen.1'),U))
        self.assertFalse(intech_html.public_candidate(B.replace(b'open-access',b'closed'),D,U))
        self.assertFalse(intech_html.public_candidate(b'<html>Login required</html>',D,U))
