"""Official PMC OAI-PMH (https://pmc.ncbi.nlm.nih.gov/tools/oai/)."""
import datetime as dt
import hashlib, html, re, unicodedata
import xml.etree.ElementTree as ET
from difflib import SequenceMatcher
from urllib.parse import urlencode, urlsplit

HOST = "pmc.ncbi.nlm.nih.gov"
BASE = f"https://{HOST}/api/oai/v1/mh/"
KIND = "pmc_oai_xml"
NO_DIRECT = frozenset((HOST, "www.ncbi.nlm.nih.gov"))

def route_for(url):
    u = urlsplit(url)
    if u.scheme != "https" or u.netloc != u.hostname:
        return None
    if u.hostname == "www.ebi.ac.uk":
        m = re.fullmatch(r"/europepmc/webservices/rest/PMC(\d+)/fullTextXML", u.path)
    elif u.hostname == HOST:
        m = re.match(r"^/articles/PMC(\d+)(?:/|$)",u.path)
    else:
        return None
    return BASE+"?"+urlencode(dict(verb="GetRecord", identifier=f"oai:pubmedcentral.nih.gov:{m[1]}", metadataPrefix="pmc")) if m else None

def valid_url(url):
    return bool(re.fullmatch(re.escape(BASE)+r"\?verb=GetRecord&identifier=oai%3Apubmedcentral\.nih\.gov%3A\d+&metadataPrefix=pmc",url))

def norm(s):
    return ' '.join(re.findall(r'\w+',unicodedata.normalize("NFKC",html.unescape(s)).casefold()))

def txt(e):
    return ' '.join(' '.join(e.itertext()).split()) if e is not None else ''

def eligible_now():
    # PMC permits >100 requests/day in off-peak hours only; stay entirely off-peak.
    from zoneinfo import ZoneInfo
    n=dt.datetime.now(ZoneInfo("America/New_York"))
    return n.weekday()>=5 or not 5<=n.hour<21

def validate(data, doc, pmcid):
    if re.search(br'<!DOCTYPE|<!ENTITY',data,re.I):
        return None,"XML declara entidades; validar separadamente"
    try:
        top=ET.fromstring(data)
    except ET.ParseError:
        return None,"resposta não é XML íntegro"
    for item in top.iter():
        item.tag=item.tag.rsplit('}',1)[-1]
    err=top.find('./error')
    if err is not None:
        return None,"erro OAI: "+err.get("code","desconhecido")[:60]
    a=top.find('./GetRecord/record/metadata/article')
    if a is None:
        return None,"OAI sem artigo JATS no elemento de metadados"
    meta=a.find('./front/article-meta')
    if meta is None:
        return None,"JATS sem metadados de artigo"
    ids={i.get("pub-id-type"):txt(i) for i in meta.findall("article-id")}
    pid=ids.get("pmc") or ids.get("pmcid") or ""
    doi=(ids.get("doi") or '').casefold()
    if pid.upper().removeprefix("PMC") != pmcid or doi != doc["doi"].casefold():
        return None,"DOI ou PMCID não conferem"
    title=txt(meta.find("./title-group/article-title"))
    surnames=[txt(x) for x in meta.findall(".//contrib[@contrib-type='author']/name/surname")]
    surname=surnames[0] if surnames else ""
    authors=doc["authors"]
    ordered = bool(surname and f" {norm(surname)} " in f" {norm(authors.split(';')[0].split(',')[0])} ")
    # Reordered or abbreviated author lists are accepted only with a full surname match.
    # Exact DOI/PMCID, title, publication year, body and license checks remain mandatory.
    tokens = " " + norm(authors) + " "
    distinct = {norm(name) for name in surnames if norm(name)}
    all_confirmed = len(distinct)>=2 and all(f" {name} " in tokens for name in distinct)
    years=[txt(e) for e in meta.findall("./pub-date/year")]
    if (not title or SequenceMatcher(None,norm(title),norm(doc["title"])).ratio()<.98
        or not (ordered or all_confirmed)
        or doc["publication_year"] not in years):
        return None,"identidade exige conferência de título, autoria ou ano"
    body=txt(a.find("./body"))
    if len(body.split())<350:
        return None,"sem corpo substancial; não contabilizar como texto completo"
    lic=meta.find("./permissions/license")
    url=next((v for k,v in lic.attrib.items() if k.endswith("href")),"") if lic is not None else ""
    if not re.search(r'creativecommons\.org|creative commons|public domain|cc by|cc0',url+' '+txt(lic),re.I):
        return None,"licença aberta não demonstrada no JATS"
    alert="aviso editorial no JATS" if a.get("article-type") in {"retraction","correction","expression-of-concern"} or meta.find('related-article[@related-article-type="retracted-article"]') is not None else ""
    return dict(titulo_conferido=title,doi_conferido=doi,autor_conferido=surname,anos_jats='|'.join(years),
                licenca=url or txt(lic)[:240], palavras_corpo=len(body.split()),
                verificacao_autoria="primeiro autor" if ordered else "todos os sobrenomes",versao="artigo JATS; versão editorial a conferir",
                alerta=alert,sha256=hashlib.sha256(data).hexdigest()),""
