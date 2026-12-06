"""Validation of full editorial HTML already signposted as open in a source catalogue."""
import re
from difflib import SequenceMatcher
from html.parser import HTMLParser
from urllib.parse import urlsplit
from pmc_oai import norm
import intech_html

HOSTS = frozenset("""www.mdpi.com www.frontiersin.org www.nature.com link.springer.com
academic.oup.com www.jmir.org mental.jmir.org medinform.jmir.org ai.jmir.org formative.jmir.org
www.scielo.br www.cambridge.org journals.plos.org bmjopen.bmj.com www.cureus.com
www.f1000research.com www.researchprotocols.org ojs.aaai.org""".split())
KINDS = {"pagina_oa_indicada","rota_oa_indicada_doaj","pagina_oa_indicada_openaire"}
KIND = "html_editorial_oa"
MAX = 6_000_000
LICENSE = re.compile(r"creativecommons\.org/(?:licenses|publicdomain)/|creative commons attribution",re.I)
HEADING = re.compile(r"h[1-6]")

def allowed(url):
    if intech_html.allowed(url):return True
    p=urlsplit(url)
    return (p.scheme=="https" and p.netloc==p.hostname and p.hostname in HOSTS
            and p.path not in {"","/"} and not (p.fragment or p.query)
            and not re.search(r"/(?:login|sign-in|signin|authorize|institutional-access|paywall)(?:/|$)",p.path,re.I))

class Article(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.meta={};self.content=[];self.headings=[];self.heading=None;self.active=0
        self.skip=0;self.licenses=set()
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in {"script","style","noscript"}:
            self.skip+=1
        if self.skip:return
        if tag=="article":self.active+=1
        if self.active and HEADING.fullmatch(tag):
            self.heading=[]
        if tag=="meta":
            key=(a.get("name") or a.get("property") or "").casefold()
            if key and a.get("content"):self.meta.setdefault(key,a["content"])
        if tag in {"a","link"} and "license" in (a.get("rel") or "").casefold().split():
            value=a.get("href") or ""
            if LICENSE.search(value):self.licenses.add(value)
    def handle_endtag(self,tag):
        if tag in {"script","style","noscript"}:self.skip=max(0,self.skip-1)
        if self.skip:return
        if tag=="article":self.active=max(0,self.active-1)
        if HEADING.fullmatch(tag) and self.heading is not None:
            self.headings.append(norm(" ".join(self.heading)));self.heading=None
    def handle_data(self,s):
        if self.active and not self.skip and s.strip():
            self.content.append(s)
            if self.heading is not None:self.heading.append(s)

def verify(body,doc,url=None):
    if url and intech_html.allowed(url):return intech_html.verify(body,doc,url)
    p=Article();p.feed(body.decode("utf-8","replace"))
    def meta(*keys):return next((p.meta[k] for k in keys if p.meta.get(k)),"")
    doi=meta("citation_doi","dc.identifier.doi","prism.doi").lower().removeprefix("https://doi.org/")
    title=meta("citation_title","dc.title","og:title")
    authors=meta("citation_author","dc.creator")
    year=meta("citation_publication_date","citation_date","dc.date","prism.publicationdate")
    name=norm(doc["authors"].split(";")[0]); got=norm(authors)
    if not (doi and doi==doc["doi"].lower() and title and SequenceMatcher(None,norm(title),norm(doc["title"])).ratio()>=.98
            and name and set(name.split())==set(got.split()) and doc["publication_year"] and doc["publication_year"] in year):
        return None,"HTML sem identidade editorial plenamente comprovada"
    lic=meta("dc.rights","dcterms.license","citation_license")
    if not LICENSE.search(lic):
        lic=next(iter(p.licenses)) if len(p.licenses)==1 else ""
    if not lic:return None,"licença do artigo não demonstrada na página"
    def pos(phrase):return next((i for i,s in enumerate(p.headings) if re.match(phrase,s)),None)
    intro=pos(r"^(?:\d+ )?introduction\b")
    evidence=pos(r"^(?:\d+ )?(?:results?|findings|discussion|conclusions?)\b")
    refs=pos(r"^(?:\d+ )?(?:references|bibliography)\b")
    body_text=" ".join(p.content);words=len(body_text.split())
    if (None in (intro,evidence,refs) or not intro<evidence<refs or words<1100
        or re.search(r"purchase (?:this )?article to|purchase access to read|institutional access required", body_text,re.I)):
        return None,"estrutura e corpo integral não demonstrados"
    return dict(titulo_conferido=title,doi_conferido=doi,autor_conferido=authors,anos_jats=year,
                licenca=lic,versao="HTML editorial conferido",palavras_corpo=words,alerta=""),""
