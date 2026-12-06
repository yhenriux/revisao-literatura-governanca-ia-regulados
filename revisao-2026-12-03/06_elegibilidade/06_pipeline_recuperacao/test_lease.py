import sqlite3
import unittest
from continuo import Daemon
from recuperar import SCHEMA

class LeaseTest(unittest.TestCase):
    def test_atomic_claim_rechecks_and_enforces_host_doc_uniqueness(self):
        d=object.__new__(Daemon)
        d.db=sqlite3.connect(':memory:')
        d.db.row_factory=sqlite3.Row
        d.db.executescript(SCHEMA)
        d.db.execute('CREATE TABLE lease_live(route TEXT PRIMARY KEY,doc TEXT UNIQUE,host TEXT UNIQUE,owner TEXT,claimed TEXT)')
        d.ident='fixture-worker'
        for i in ('A','B','C'):
            d.db.execute('INSERT INTO doc VALUES(?,?,?,?,?)',(i,i,'pendente',0,'{}'))
        for i,doc,host in (('a','A','a.org'),('b','B','a.org'),('c','A','c.org'),('d','C','d.org')):
            d.db.execute('INSERT INTO route(id,doc,host,state,allowed) VALUES(?,?,?,?,1)',(i,doc,host,'pendente'))
        d.db.commit()
        routes={r['id']:r for r in d.db.execute('SELECT * FROM route')}
        self.assertTrue(d.claim(routes['a']))
        self.assertFalse(d.claim(routes['b']))
        self.assertFalse(d.claim(routes['c']))
        with d.db:d.db.execute("UPDATE doc SET truth='texto_recuperado_conferido' WHERE id='C'")
        self.assertFalse(d.claim(routes['d']))
