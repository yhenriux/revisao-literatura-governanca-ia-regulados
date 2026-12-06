import unittest
from reconciliar_scitepress import verify
class OfflinePublisherTests(unittest.TestCase):
    def test_require_series_and_exact_doi(self):
        doi='10.5220/0013831100003985'
        title='Modelos de informação'
        fr=' '.join(['registro de avaliação']*400)
        pages=[f'{title}\nRafael Marconi Ramos, Pedro Carvalho Brom\n2025 {doi}\nProceedings, pages 301-302\nCC BY-NC-ND 4.0\n{fr}',
               'last section\nclosing column                        REFERENCES\nitem\n302']
        d=dict(title=title,authors='Rafael Marconi Ramos; Pedro Carvalho Brom',publication_year='2025')
        c=dict(DOI=doi,title=[title],published={'date-parts':[[2025]]},page='301-302',
               author=[dict(given='Rafael',family='Ramos'),dict(given='Pedro',family='Brom')])
        self.assertTrue(verify(pages,doi,d,c))
        self.assertFalse(verify(pages[:1],doi,d,c))
        self.assertFalse(verify(pages,doi+'7',d,c))
        self.assertFalse(verify([pages[0],pages[1][:-1]+'9'],doi,d,c))
        self.assertFalse(verify([pages[0],pages[1].replace('REFERENCES','')],doi,d,c))
