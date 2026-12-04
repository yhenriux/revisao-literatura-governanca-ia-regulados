import csv,json,tempfile,unittest
from pathlib import Path
from urllib.parse import parse_qs,urlsplit
from reconciliar import reconcile,normalized
from coletar import pin,collect,save_json
from verificar_dois import check_one
from coletar_citacoes import backward

def response(x):
    return json.dumps(x).encode()

def fixture(root):
    routes=pin()
    save_json(root/"execucao.json",dict(mode="piloto",routes=[k for k,s,u in routes]))
    for j,(k,s,u) in enumerate(routes,1):
        ident=str(j);d=f"10.1111/teste{j}";title="Registro sintético "+ident
        if j<=2:
            d="10.1111/mesmorelato";title="Mesmo relato sintético"
        def transport(_url):
            if s=="PubMed":
                if "efetch.fcgi" in _url:
                    return f"<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>{ident}</PMID><Article><ArticleTitle>{title}</ArticleTitle><Journal><Title>Periódico sintético</Title></Journal></Article></MedlineCitation><PubmedData><ArticleIdList><ArticleId IdType='doi'>{d}</ArticleId></ArticleIdList></PubmedData></PubmedArticle></PubmedArticleSet>".encode()
                return response({"esearchresult":{"count":"1","idlist":[ident]}})
            if s=="OpenAlex":
                return response({"meta":{"count":1},"results":[{"id":"W"+ident,"title":title,"doi":d}]})
            if s=="Europe PMC":
                return response({"hitCount":1,"resultList":{"result":[{"source":"MED","id":ident,"title":title,"doi":d}]}})
            return response({"total":1,"results":[{"id":ident,"bibjson":{"title":title,"identifier":[{"id":d,"type":"doi"}]}}]})
        collect(k,s,u,root/k,cap=2,fetch=transport,pace=0,size=3)

class Stage04Tests(unittest.TestCase):
    def test_audit_all_routes_and_null_later_stages(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp)/"in";src.mkdir();fixture(src)
            doif=Path(tmp)/"doi.json"
            save_json(doif,{"10.1111/mesmorelato":{"status":"resolvido","title":"Mesmo relato sintético","url":"https://example.invalid/doi"}})
            out=Path(tmp)/"audit"; n=reconcile(src,out,True,doi_file=doif)
            self.assertEqual((n["identificados_bases"],n["duplicatas_removidas"],n["registros_unicos_provisorios"]),(12,1,11))
            self.assertIsNone(n["identificados_citacoes"]);self.assertIsNone(n["incluidos"]);self.assertFalse(n["formal"])
            self.assertTrue((out/"04_raw_search_results").exists())
            self.assertIn("TESTE", (out/"04_prisma_inicial.mmd").read_text())
            with self.assertRaises(ValueError):reconcile(src,Path(tmp)/"formal")
    def test_changed_raw_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp);fixture(src)
            p=next(src.glob("*/pagina_00000.json"));p.write_bytes(p.read_bytes()+b" ")
            with self.assertRaisesRegex(ValueError,"SHA-256"):reconcile(src,src/"audit",True)
    def test_hash_intact_but_csv_id_changed_refused(self):
        with tempfile.TemporaryDirectory() as tmp:
            src=Path(tmp);fixture(src)
            path=next(src.glob("*/ocorrencias.csv"))
            with path.open() as f:
                row=next(csv.DictReader(f))
            row["source_id"]="unknown"
            with path.open("w",newline="") as f:
                w=csv.DictWriter(f,row.keys());w.writeheader();w.writerow(row)
            with self.assertRaisesRegex(ValueError,"IDs normalizados"):reconcile(src,src/"audit",True)
    def test_identity_and_related_reports_must_remain_distinct(self):
        a=dict(occurrence_id="a",doi="10.1111/a",title="Relato de um estudo",year="2026",authors="Y Silva",source="A",source_id="A1",route="ar",search_date="",raw_file="",raw_sha256="")
        b=dict(a,occurrence_id="b",doi="10.1111/b",source="B",source_id="B1",route="br")
        c=dict(a,occurrence_id="c",doi="10.1111/a",source="C",source_id="C1",route="cr")
        occ,unique,dup,meta=normalized([a,b,c],{},[dict(occurrence_id="a",candidate_occurrence_id="b",status="relatos_mesmo_estudo",reason="relatos complementares",actor="pesquisador",evidence="página 1")])
        self.assertEqual(len(unique),3)
        self.assertIn("relatos_mesmo_estudo",[x["status"] for x in dup])
        self.assertTrue(any(x["status"]=="conferência pendente" for x in dup))
        self.assertTrue(all(not r["eligibility_decision"] for r in unique))
    def test_doi_requires_returned_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            def fake(url):
                return response({"message":{"DOI":"10.1111/abc","title":["Resposta de teste"]}})
            z=check_one("10.1111/abc",Path(tmp),fake,0)
            self.assertEqual(z["status"],"resolvido")
            y=check_one("10.1111/def",Path(tmp),fake,0)
            self.assertNotEqual(y["status"],"resolvido")
    def test_citations_reject_unrequested_target(self):
        with tempfile.TemporaryDirectory() as tmp:
            def fake(url):
                if url.endswith("/W1"):
                    return response({"id":"https://openalex.org/W1","referenced_works":["https://openalex.org/W2"]})
                return response({"meta":{"count":1},"results":[{"id":"https://openalex.org/W9","title":"ID diferente"}]})
            with self.assertRaisesRegex(ValueError,"fora do bloco"):backward("cit_W1_ref","W1",Path(tmp)/"r",fake,0)
