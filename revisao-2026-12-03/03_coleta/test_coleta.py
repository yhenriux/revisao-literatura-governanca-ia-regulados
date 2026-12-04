import csv
import json
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from coletar import collect, page, pin, validate_registration, validate_amendment
from preparar_fila import consolidate, safe

def fake(x):
    return json.dumps(x).encode()

class CollectorTests(unittest.TestCase):
    def test_gate(self):
        make=lambda p:fake({"data":{"id":"zv3ar","attributes":{"public":True,"pending_registration_approval":p,"withdrawn":False}}})
        self.assertEqual(validate_registration(lambda _:make(False))["id"],"zv3ar")
        with self.assertRaises(RuntimeError):
            validate_registration(lambda _:make(True))
        with self.assertRaises(RuntimeError):
            validate_registration(lambda _:fake({"data":{"id":"zv3ar","attributes":{"public":True}}}))
    def test_amendment_gate(self):
        import hashlib
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/"strings.json"; f.write_text('{"emenda_exige_registro_publico":true,"emenda":"A03"}')
            marker=Path(tmp)/"marker.json"
            with self.assertRaises(RuntimeError):
                validate_amendment({"id":"zv3ar"},marker,f)
            valid={"registro":"zv3ar","emenda":"A03","sha256_strings":hashlib.sha256(f.read_bytes()).hexdigest(),"estado_osf":"publicada","evidencia_publica":"https://osf.io/zv3ar/overview","verificado_em_utc":"2026-12-04T04:00:00Z"}
            marker.write_text(json.dumps(valid))
            self.assertEqual(validate_amendment({"id":"zv3ar"},marker,f)["emenda"],"A03")
            f.write_text('{"emenda_exige_registro_publico":true,"emenda":"A03","outra":"consulta"}')
            with self.assertRaises(RuntimeError):
                validate_amendment({"id":"zv3ar"},marker,f)
    def test_pin_and_paging(self):
        routes=pin()
        self.assertEqual(len(routes),12)
        self.assertEqual(len({x[0] for x in routes}),12)
        for _,s,u in routes:
            prev=parse_qs(urlsplit(u).query)
            new=parse_qs(urlsplit(page(u,s,1,"CUR")).query)
            for k in ("term","query","search.title_and_abstract","filter"):
                if k in prev:
                    self.assertEqual(prev[k],new[k])
            if s=="PubMed":
                self.assertEqual(new["retstart"],["200"])
            if s=="Europe PMC":
                self.assertEqual(new["cursorMark"],["CUR"])
    def test_two_pages_all_sources(self):
        def dou(s,p):
            if s=="DOAJ":return {"total":2,"results":[{"id":p,"bibjson":{"title":"Example "+p}}]}
            if s=="OpenAlex":return {"meta":{"count":2},"results":[{"id":p,"title":"Example "+p}]}
            if s=="Europe PMC":return {"hitCount":2,"nextCursorMark":"CUR","resultList":{"result":[{"source":"MED","id":p,"title":"Example "+p}]}}
            return {"esearchresult":{"count":"2","idlist":[p]}}
        for s in ("DOAJ","OpenAlex","Europe PMC","PubMed"):
            with self.subTest(s=s),tempfile.TemporaryDirectory() as tmp:
                calls=[0]
                def transport(u):
                    if "efetch" in u:
                        pid=parse_qs(urlsplit(u).query)["id"][0]
                        return f"<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>{pid}</PMID><Article><ArticleTitle>Sample {pid}</ArticleTitle></Article></MedlineCitation></PubmedArticle></PubmedArticleSet>".encode()
                    calls[0]+=1
                    return fake(dou(s,str(calls[0])))
                d=Path(tmp)/"route"
                collect("r",s,"https://example.invalid",d,fetch=transport,pace=0,size=1)
                m=json.loads((d/"manifesto.json").read_text())
                self.assertEqual((m["expected"],m["retrieved"],m["complete"]),(2,2,True))
                with (d/"ocorrencias.csv").open() as f:
                    self.assertEqual(len(list(csv.DictReader(f))),2)
    def test_rejects_repeated_pages(self):
        def transport(_):
            return fake({"total":3,"results":[{"id":"SAME","bibjson":{"title":"Sample"}}]})
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)/"r"
            with self.assertRaises(RuntimeError):
                collect("r","DOAJ","https://example.invalid",d,fetch=transport,pace=0,size=1)
            self.assertFalse(json.loads((d/"manifesto.json").read_text())["complete"])
    def test_consolidate_preserves_conflicts_and_origin(self):
        a={"occurrence_id":"a","doi":"https://doi.org/10.1111/abc","pmid":"55","title":"Sistema α","year":"2025","route":"x","source":"OpenAlex","source_id":"1"}
        b=dict(a,occurrence_id="b",doi="10.1111/ABC",source="PubMed",route="y",source_id="55")
        c=dict(a,occurrence_id="c",doi="10.1111/def",source="DOAJ",route="z",source_id="8")
        d=dict(a,occurrence_id="d",doi="",pmid="",route="z",source_id="9")
        reports,links,pairs=consolidate([d,c,b,a])
        self.assertEqual((len(reports),len(links)),(3,4))
        self.assertEqual(links[0]["report_id"],links[1]["report_id"])
        self.assertNotEqual(links[0]["report_id"],links[2]["report_id"])
        self.assertTrue(any("conflito" in x["reason"] for x in pairs))
        self.assertTrue(all(x["human_full_text_decision"]=="" for x in reports))
        self.assertEqual(safe(" =SUM(1,2)"),"' =SUM(1,2)")
