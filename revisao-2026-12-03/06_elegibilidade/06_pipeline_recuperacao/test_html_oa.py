import unittest
from html_oa import allowed,verify
DOC=dict(doi="10.5555/document",title="Research manuscript for test",authors="Author Example",publication_year="2025")
HTML=(f"""<!doctype html><html><head>
<meta name="citation_doi" content="{DOC['doi']}"><meta name="citation_title" content="{DOC['title']}">
<meta name="citation_author" content="{DOC['authors']}"><meta name="citation_date" content="{DOC['publication_year']}">
<link rel="license" href="https://creativecommons.org/licenses/by/4.0/">
</head><body><article><h2>Introduction</h2><p>"""+"example text "*610+
"""</p><h2>Results</h2><p>Sample</p><h2>References</h2><p>Example.</p></article></body></html>""").encode()
class HtmlChecks(unittest.TestCase):
    def test_known_public_pages(self):
        self.assertTrue(allowed("https://www.jmir.org/2026/1/e1234"))
        for url in ["https://attacker.example.com/2026/1/e1234","https://www.jmir.org/login/page","https://www.jmir.org/a?secret=x"]:
            self.assertFalse(allowed(url))
    def test_editorial_evidence(self):
        self.assertTrue(verify(HTML,DOC)[0])
        self.assertFalse(verify(HTML,{**DOC,"doi":"10.5555/unrelated"})[0])
        self.assertFalse(verify(HTML.replace(b'<article>',b'<div>'),DOC)[0])
        self.assertFalse(verify(HTML.replace(b'rel="license"',b'rel="external"'),DOC)[0])
        self.assertFalse(verify(HTML.replace(b"example text ",b""),DOC)[0])
