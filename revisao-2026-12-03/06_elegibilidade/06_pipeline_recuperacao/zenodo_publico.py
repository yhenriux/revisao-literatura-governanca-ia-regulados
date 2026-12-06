"""Validation of native, public Zenodo version-DOI deposits."""
import hashlib, re
from difflib import SequenceMatcher
from urllib.parse import urlsplit, unquote
from pmc_oai import norm

HOST = "zenodo.org"
BASE = f"https://{HOST}/api/records/"
KIND = "zenodo_registro_publico"
MAX = 11_000_000
LICENSES = {"cc-by-4.0", "cc-by-3.0", "cc-by-sa-4.0", "cc-by-nc-4.0",
            "cc-by-nc-sa-4.0", "cc-by-nd-4.0", "cc-by-nc-nd-4.0", "cc0-1.0"}

def record_url(doi):
    m=re.fullmatch(r"10\.5281/zenodo\.(\d+)",doi.casefold())
    return BASE+m[1] if m else None

def verify_record(j,doc):
    native=record_url(doc["doi"])
    if not native or str(j.get("id"))!=native.rsplit("/",1)[-1]:return None
    m=j.get("metadata") or {}
    doi=str(j.get("doi") or m.get("doi") or "").casefold()
    lic=str((m.get("license") or {}).get("id","")).casefold()
    title=m.get("title") or ""
    year=str(m.get("publication_date") or "")[:4]
    creator=(m.get("creators") or [{}])[0]
    surname=creator.get("familyname") or str(creator.get("name") or "").split(",")[0]
    first=norm(doc["authors"].split(";")[0])
    auth=norm(surname)
    if not (doi==doc["doi"].casefold() and year==doc["publication_year"]
            and title and SequenceMatcher(None,norm(doc["title"]),norm(title)).ratio()>=.98
            and auth and (f" {auth} " in f" {first} " or sorted(auth.split())==sorted(first.split()))
            and (m.get("resource_type") or {}).get("type")=="publication"
            and lic in LICENSES and m.get("access_right")=="open"):return None
    pdfs=[x for x in j.get("files",[]) if str(x.get("key") or "").lower().endswith(".pdf")]
    if len(pdfs)!=1:return None
    f=pdfs[0]
    size=int(f.get("size") or 0)
    url=(f.get("links") or {}).get("content") or (f.get("links") or {}).get("self") or ""
    u=urlsplit(url)
    path=urlsplit(native).path+"/files/"
    checksum=str(f.get("checksum") or "").lower()
    if not (0<size<=MAX and re.fullmatch(r"md5:[a-f0-9]{32}",checksum) and u.scheme=="https"
            and u.netloc==HOST and not (u.query or u.fragment) and u.path.startswith(path)):
        return None
    suffix=unquote(u.path.removeprefix(path)).removesuffix("/content")
    if "/" in suffix or suffix!=str(f["key"]) or "\\" in suffix:return None
    return dict(url=url,checksum=checksum,bytes=size,titulo_conferido=title,
                doi_conferido=doi,autor_conferido=surname,anos_jats=year,
                licenca=lic,versao="depósito Zenodo; revisão por pares não confirmada",alerta="")

def pdf_checksum(body,meta):
    return (len(body)==meta["bytes"] and body.startswith(b"%PDF-") and b"%%EOF" in body[-4096:]
            and meta["checksum"]=="md5:"+hashlib.md5(body,usedforsecurity=False).hexdigest())
