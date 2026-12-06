import unittest
import pmc_oai

DOC = dict(doi="10.5555/fixture", title="Article for a validation fixture",authors="A Example",publication_year="2025")
JATS = ("""<OAI-PMH xmlns="http://www.openarchives.org/OAI/2.0/"><GetRecord><record><metadata><article>
<front><article-meta><article-id pub-id-type="pmc">1234</article-id>
<article-id pub-id-type="doi">10.5555/fixture</article-id><title-group><article-title>Article for a validation fixture</article-title>
</title-group><contrib-group><contrib contrib-type="author"><name><surname>Example</surname></name></contrib></contrib-group>
<pub-date><year>2025</year></pub-date><permissions><license>Creative Commons Attribution</license></permissions>
</article-meta></front><body><p>""" + "example phrase " * 200 + """</p></body></article></metadata></record></GetRecord></OAI-PMH>""").encode()

class PmcChecks(unittest.TestCase):
    def test_allowed_address_only(self):
        u=pmc_oai.route_for("https://pmc.ncbi.nlm.nih.gov/articles/PMC1234/")
        self.assertTrue(pmc_oai.valid_url(u))
        self.assertFalse(pmc_oai.valid_url(u+"&extra=bad"))
        self.assertIsNone(pmc_oai.route_for("https://example.org/articles/PMC1234/"))
    def test_only_complete_same_report(self):
        self.assertTrue(pmc_oai.validate(JATS,DOC,"1234")[0])
        self.assertFalse(pmc_oai.validate(JATS,DOC,"1235")[0])
        self.assertFalse(pmc_oai.validate(JATS,{**DOC,"doi":"10.5555/wrong"},"1234")[0])
        self.assertFalse(pmc_oai.validate(JATS.replace(b"example phrase ",b""),DOC,"1234")[0])
        self.assertFalse(pmc_oai.validate(JATS.replace(b"Creative Commons Attribution",b"Unknown"),DOC,"1234")[0])
        self.assertFalse(pmc_oai.validate(JATS[:100],DOC,"1234")[0])
