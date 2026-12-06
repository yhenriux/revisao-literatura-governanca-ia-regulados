"""Read public DOAJ OAI article metadata using catalogued IDs, not a new corpus search."""
import argparse, datetime, json, pathlib, re, sqlite3, time, unicodedata, urllib.parse, uuid
import xml.etree.ElementTree as ET
from recuperar import digest, eligible_route, fetch, norm_url, save

HOST = "doaj.org"
BASE = f"https://{HOST}/oai.article?"
NS = {"o": "http://www.openarchives.org/OAI/2.0/",
      "a": "http://doaj.org/features/oai_doaj/1.0/"}
KIND = "pdf_oa_indicado"

def key(s):
    return " ".join(re.findall(r"\w+", unicodedata.normalize("NFKC", s or "").casefold()))

def parse(raw, ident, doi, title):
    root = ET.fromstring(raw)
    h = root.find("./o:GetRecord/o:record/o:header", NS)
    if h is None or h.get("status") == "deleted" or h.findtext("o:identifier", "", NS) != ident:
        e = root.find("o:error", NS)
        return (e.get("code") if e is not None else "registro_ausente"), []
    article = root.find("./o:GetRecord/o:record/o:metadata/a:doajArticle", NS)
    if article is None or doi.casefold() != (article.findtext("a:doi", "", NS) or "").strip().casefold():
        return "doi_divergente", []
    if key(article.findtext("a:title", "", NS)) != key(title):
        return "titulo_divergente", []
    return "identidade_confirmada", sorted({e.text.strip() for e in article.findall("a:fullTextUrl", NS) if e.text and e.text.strip()})

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz", type=pathlib.Path, default=pathlib.Path(__file__).resolve().parents[1])
    p.add_argument("--limite", type=int, default=25)
    a = p.parse_args()
    f = a.raiz / "privado"
    out = f / "06_descoberta_doaj"
    out.mkdir(exist_ok=True)
    db = sqlite3.connect(f / "06_operacao.sqlite", timeout=10)
    rows = db.execute("""SELECT r.doc,r.url,d.payload FROM route r JOIN doc d ON d.id=r.doc
                         WHERE r.host=? AND d.truth!='texto_recuperado_conferido'
                         ORDER BY d.priority,r.doc""", (HOST,)).fetchall()
    queried = 0
    for doc,url,payload in rows:
        if queried >= a.limite:
            break
        match = re.fullmatch(r"https://doaj\.org/article/([a-f0-9]{32})/?", url)
        d = json.loads(payload)
        doi = d.get("doi") or ""
        if not match or not doi or not d.get("title") or re.search(
            r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon|vulnerability", d["title"], re.I
        ):
            continue
        ident = "oai:doaj.org/article:" + match[1]
        receipt = out / (digest(doc + " " + ident) + ".json")
        reason = "DOAJ OAI " + uuid.uuid4().hex[:12]
        db.execute("BEGIN IMMEDIATE")
        lease = db.execute("SELECT next_at FROM host WHERE name=?", (HOST,)).fetchone()
        if lease and lease[0] > time.time():
            db.rollback()
            break
        if receipt.exists() and json.loads(receipt.read_text()).get("http") == 200:
            db.rollback()
            continue
        db.execute("INSERT OR REPLACE INTO host VALUES(?,?,?)", (HOST,time.time()+40,reason))
        db.commit()
        target = BASE + urllib.parse.urlencode(dict(verb="GetRecord", metadataPrefix="oai_doaj", identifier=ident))
        status, note, raw, retry, seconds = fetch(target, 1_000_000, 14, "application/xml,text/xml")
        queried += 1
        outcome, urls = note, []
        if status == 200 and raw:
            rawfile = receipt.with_suffix(".xml")
            rawfile.with_suffix(".writing").write_bytes(raw)
            rawfile.with_suffix(".writing").replace(rawfile)
            try:
                outcome, urls = parse(raw, ident, doi, d["title"])
            except ET.ParseError:
                outcome = "resposta_nao_xml"
        added = 0
        with db:
            next_at = time.time() + max(retry, 3600 if status in {401,403,429,503} or retry else 1.5)
            db.execute("UPDATE host SET next_at=?,reason=? WHERE name=? AND reason=?", (next_at,str(status),HOST,reason))
            for lead in urls:
                u = norm_url(lead)
                host = urllib.parse.urlsplit(u).hostname
                if not eligible_route(u,KIND) or db.execute(
                    """SELECT 1 FROM lease_live WHERE doc=? UNION ALL
                       SELECT 1 FROM attempt WHERE doc=? AND (url=? OR (url LIKE ? AND code IN ('401','403','429','503'))) LIMIT 1""",
                    (doc,doc,u,f"https://{host}/%"),
                ).fetchone():
                    continue
                added += db.execute("""INSERT OR IGNORE INTO route
                    (id,doc,url,host,source,kind,version,allowed,state) VALUES(?,?,?,?,?,?,?,?,?)""",
                    (digest(doc+" "+u),doc,u,host,"DOAJ OAI-PMH oficial; DOI e título exatos",KIND,
                     "versão editorial a conferir no texto",1,"pendente")).rowcount
        save(receipt,dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             doc=doc,doi=doi,url=target,http=status,retry_after=retry,outcome=outcome,leads=urls,enfileiradas=added))
        print(json.dumps(dict(http=status, outcome=outcome, indicios=len(urls), enfileiradas=added),ensure_ascii=False),flush=True)
        if status in {401,403,429,503} or retry:
            break
        time.sleep(1.6)

if __name__ == "__main__":
    main()
