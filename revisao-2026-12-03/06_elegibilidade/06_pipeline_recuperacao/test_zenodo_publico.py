import hashlib, unittest
from copy import deepcopy
import zenodo_publico as z
BODY=b"%PDF-1.7\nexample\n%%EOF"
DOC=dict(doi="10.5281/zenodo.1234",title="A scholarly publication",authors="Ana Santos",publication_year="2026")
J=dict(id=1234,doi=DOC["doi"],metadata=dict(title=DOC["title"],license=dict(id="cc-by-4.0"),
    publication_date="2026-01-01",creators=[dict(familyname="Santos",name="Santos, Ana")],
    resource_type=dict(type="publication"),access_right="open"),files=[dict(key="paper.pdf",size=len(BODY),
    links=dict(content="https://zenodo.org/api/records/1234/files/paper.pdf/content"),
    checksum="md5:"+hashlib.md5(BODY,usedforsecurity=False).hexdigest())])
class ZenodoChecks(unittest.TestCase):
    def test_exact_licensed_pdf(self):
        x=z.verify_record(J,DOC)
        self.assertTrue(x)
        self.assertTrue(z.pdf_checksum(BODY,x))
        self.assertFalse(z.pdf_checksum(BODY+b"x",x))
        self.assertFalse(z.verify_record(J,{**DOC,"doi":"10.5281/zenodo.4321"}))
    def test_closed_or_out_of_scope(self):
        for field,value in [("access_right","restricted"),("resource_type",{"type":"dataset"}),("license",{"id":"unknown"})]:
            x=deepcopy(J);x["metadata"][field]=value
            self.assertFalse(z.verify_record(x,DOC))
        for bad in ["https://example.org/file.pdf","https://zenodo.org/api/records/4321/files/paper.pdf/content",
                    "https://zenodo.org/api/records/1234/files/alt%2Fpaper.pdf/content"]:
            x=deepcopy(J);x["files"][0]["links"]["content"]=bad
            self.assertFalse(z.verify_record(x,DOC))
