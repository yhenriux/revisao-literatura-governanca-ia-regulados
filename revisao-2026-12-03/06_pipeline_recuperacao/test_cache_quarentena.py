from contextlib import redirect_stdout
import io, json, sqlite3, tempfile, time, unittest
from pathlib import Path
from unittest.mock import patch
from cache_quarentena_crossref import run

class CachedQuarantine(unittest.TestCase):
    def test_respects_cooldown_and_accepts_only_exact_doi(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); p=root/'privado'; raw=p/'pipeline_raw'; raw.mkdir(parents=True)
            c=sqlite3.connect(p/'06_operacao.sqlite')
            c.executescript('CREATE TABLE doc(id TEXT,payload TEXT,truth TEXT); CREATE TABLE route(id TEXT,doc TEXT,state TEXT); CREATE TABLE host(name TEXT PRIMARY KEY,next_at REAL,reason TEXT); CREATE TABLE lease_live(route TEXT);')
            c.execute('INSERT INTO doc VALUES(?,?,?)',('DOC-1',json.dumps({'doi':'10.99999/test'}),'pendente'))
            c.execute("INSERT INTO route VALUES('route','DOC-1','tentado')")
            c.execute("INSERT INTO host VALUES('api.crossref.org',?,'429')",(time.time()+600,));c.commit()
            (raw/'route.unverified.pdf').write_bytes(b'not parsed by metadata step')
            call='cache_quarentena_crossref.fetch'
            with patch(call) as f, redirect_stdout(io.StringIO()):
                run(root,1)
                f.assert_not_called()
            c.execute("UPDATE host SET next_at=0");c.commit()
            with patch(call,return_value=(200,'',b'{"message":{"DOI":"10.99999/other"}}',0,1)) as f, patch('cache_quarentena_crossref.time.sleep'), redirect_stdout(io.StringIO()):
                run(root,1)
                self.assertFalse((raw/'DOC-1.crossref.json').exists())
                f.assert_called_once()
            c.execute("UPDATE host SET next_at=0");c.commit()
            with patch(call,return_value=(200,'',b'{"message":{"DOI":"10.99999/test"}}',0,1)) as f, patch('cache_quarentena_crossref.time.sleep'), redirect_stdout(io.StringIO()):
                run(root,1)
                self.assertTrue((raw/'DOC-1.crossref.json').exists())
                f.assert_called_once()
