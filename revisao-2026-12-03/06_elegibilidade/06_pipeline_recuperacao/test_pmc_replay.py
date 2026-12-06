import json
import sqlite3
import unittest
from continuo import Daemon
from recuperar import SCHEMA
import pmc_oai

class ExistingPMC(unittest.TestCase):
    def test_requeue_one_prior_success_unless_refused(self):
        d=object.__new__(Daemon)
        d.db=sqlite3.connect(':memory:')
        d.db.row_factory=sqlite3.Row
        d.db.executescript(SCHEMA)
        d.log=lambda *args, **kwargs: None
        doc=json.dumps({'doi':'10.0000/test','authors':'S Test','title':'Admissible candidate'})
        for i, name in enumerate(('clean','refused','already_complete'),101):
            status='texto_recuperado_conferido' if i==103 else 'pendente'
            d.db.execute("INSERT INTO doc VALUES(?,?,?,?,?)",(name,name,status,0,doc))
            u=pmc_oai.route_for(f'https://{pmc_oai.HOST}/articles/PMC{i}/')
            d.db.execute("INSERT INTO attempt VALUES(?,?,?,?,?,?,?,?)",
                         (name,name,u,'2026-12-06','200',1.0,'tentativa_sem_validacao',
                          'identidade exige conferência de título/autoria/ano'))
            if i==102:
                d.db.execute("INSERT INTO attempt VALUES(?,?,?,?,?,?,?,?)",
                             (name+'ref',name,u,'2026-12-06','403',1.0,'tentativa_sem_validacao','refusal'))
        d.db.commit()
        d.reconcile_pmc_authorship()
        d.db.execute("UPDATE route SET state='tentado'")
        d.reconcile_pmc_authorship()
        self.assertEqual([(x[0],x[1]) for x in d.db.execute('SELECT doc,state FROM route')],[('clean','tentado')])
