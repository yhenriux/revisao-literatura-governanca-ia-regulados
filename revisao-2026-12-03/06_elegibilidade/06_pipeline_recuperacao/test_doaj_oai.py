import unittest
from descobrir_doaj_oai import parse

I = "oai:doaj.org/article:11111111111111111111111111111111"
D = "10.5555/fixture"
U = "https://example.org/full.pdf"
X = f"""<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/">
<GetRecord><record><header><identifier>{I}</identifier></header>
<metadata><doajArticle xmlns="http://doaj.org/features/oai_doaj/1.0/">
<doi>{D}</doi><title>A scholarly title</title>
<fullTextUrl>{U}</fullTextUrl><fullTextUrl>{U}</fullTextUrl>
</doajArticle></metadata></record></GetRecord></OAI-PMH>""".encode()

class DOAJChecks(unittest.TestCase):
    def test_matching_identifier_doi_and_title(self):
        self.assertEqual(parse(X,I,D,"A Scholarly Title"),("identidade_confirmada",[U]))
    def test_reject_mismatch_and_deleted(self):
        self.assertEqual(parse(X,I,D,"Different Title"),("titulo_divergente",[]))
        self.assertEqual(parse(X,I,"10.5555/other","A scholarly title"),("doi_divergente",[]))
        self.assertEqual(parse(X,I+"X",D,"A scholarly title"),("registro_ausente",[]))
        self.assertEqual(parse(X.replace(b"<header>", b'<header status="deleted">'),I,D,"A scholarly title"),("registro_ausente",[]))
