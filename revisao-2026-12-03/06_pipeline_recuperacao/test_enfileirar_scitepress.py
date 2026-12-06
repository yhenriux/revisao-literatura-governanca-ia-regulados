import unittest
from enfileirar_scitepress import catalogued_pdf

class TestPublisherRoute(unittest.TestCase):
    def test_exact_observed_publisher_pdf_only(self):
        u='https://www.scitepress.org/Papers/2025/138311/138311.pdf'
        d='10.5220/0013831100003985'
        self.assertTrue(catalogued_pdf(u,d))
        self.assertFalse(catalogued_pdf(u,d.replace('138311','138312')))
        self.assertFalse(catalogued_pdf(u.replace('/138311.pdf','/138312.pdf'),d))
        self.assertFalse(catalogued_pdf(u.replace('.org','.org.invalid'),d))
        self.assertFalse(catalogued_pdf(u+'?token=private',d))
