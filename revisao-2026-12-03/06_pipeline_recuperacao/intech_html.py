"""Verify a complete publicly catalogued IntechOpen book chapter, not a preview."""
import re
from urllib.parse import urlsplit
from html.parser import HTMLParser
from difflib import SequenceMatcher
from pmc_oai import norm

HOST = 'www.intechopen.com'
DOMAIN = 'https://' + HOST
DOI = re.compile(r'^10\.5772/intechopen\.\d+$',re.I)

def allowed(url):
    return bool(re.fullmatch(re.escape(DOMAIN)+r'/chapters/\d{4,10}',url))

def chapter_page(pdf_url):
    m=re.fullmatch(re.escape(DOMAIN)+r'/citation-pdf-url/(\d{4,10})',pdf_url)
    return DOMAIN+'/chapters/'+m[1] if m else None

class Chapter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip=0;self.head=None;self.headings=[];self.text=[];self.refs=0;self.cited=set();self.anchors=set()
        self.has_ref_container=False;self.in_copyright=False;self.licences=set();self.meta={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in {'script','style','noscript'}:self.skip+=1
        if self.skip:return
        if tag=='meta':
            k=(a.get('name') or a.get('property') or '').lower()
            if k and a.get('content'):self.meta.setdefault(k,a['content'])
        if tag=='h2':self.head=[[],len(self.text)]
        if a.get('id')=='references':self.has_ref_container=True
        if self.has_ref_container and tag=='li':self.refs+=1
        if re.fullmatch(r'B\d+',a.get('id','')):self.anchors.add(a['id'])
        if tag=='a' and re.fullmatch(r'#B\d+',a.get('href','')):self.cited.add(a['href'][1:])
        if tag=='p' and 'copyright' in (a.get('class') or '').split():self.in_copyright=True
        if self.in_copyright and tag=='a' and re.fullmatch(r'https?://creativecommons.org/licenses/[a-z-]+/[1234]\.0/?',a.get('href',''),re.I):self.licences.add(a['href'])
    def handle_endtag(self,tag):
        if tag in {'script','style','noscript'}:self.skip=max(0,self.skip-1);return
        if self.skip:return
        if tag=='h2' and self.head is not None:
            name,start=self.head;self.headings.append((norm(' '.join(name)),start));self.head=None
        if tag=='p':self.in_copyright=False
    def handle_data(self,s):
        if self.skip or not s.strip():return
        self.text.append(s)
        if self.head is not None:self.head[0].append(s)

def public_candidate(raw,d,url):
    """Separate recognized editorial content from error/login responses."""
    if not allowed(url) or not DOI.fullmatch(d.get('doi','')):return False
    p=Chapter();p.feed(raw.decode('utf-8','replace'));m=p.meta
    return bool(m.get('citation_fulltext_html_url')==url and
                m.get('citation_doi','').lower()==d['doi'].lower()==m.get('dc.identifier','').lower() and
                m.get('dc.accessrights','').lower()=='open-access' and
                p.has_ref_container and len(p.cited & p.anchors)>=5 and
                sum(len(x.split()) for x in p.text)>=1000)

def verify(raw,d,url=None):
    p=Chapter();p.feed(raw.decode('utf-8','replace'));m=p.meta
    canonical=m.get('citation_fulltext_html_url','')
    doi=m.get('citation_doi','').lower()
    ti=m.get('citation_title','')
    auth=m.get('authors','')
    year=m.get('citation_publication_date','')[:4]
    names=set(norm(d['authors'].split(';')[0]).split())
    if not (allowed(canonical) and (url is None or canonical==url)
        and doi==d['doi'].lower()==m.get('dc.identifier','').lower() and DOI.fullmatch(doi)
        and ti and SequenceMatcher(None,norm(ti),norm(d['title'])).ratio()>=.98
        and names and names<=set(norm(auth).split()) and year==d['publication_year']
        and m.get('dc.accessrights','').lower()=='open-access'):
        return None,'Metadados do capítulo aberto não conferem integralmente.'
    def find(rx):return next((i for n,i in p.headings if re.search(rx,n)),None)
    i=find(r'^(?:\d+ )?introduction\b')
    e=find(r'^(?:\d+ )?conclusions?\b')
    q=find(r'^references$')
    if None in (i,e,q) or not i<e<q or not p.has_ref_container or len(p.cited & p.anchors)<5 or p.refs<5:
        return None,'Introdução, conclusão e bibliografia do capítulo não demonstradas.'
    body=' '.join(p.text[i:q]); words=len(body.split())
    if words<1000 or re.search(r'institutional access required|purchase access to read',body,re.I) or len(p.licences)!=1:
        return None,'Corpo substancial ou licença do capítulo não confirmados.'
    return dict(titulo_conferido=ti,doi_conferido=doi,autor_conferido=auth,anos_jats=year,licenca=next(iter(p.licences)),versao='HTML editorial integral; referências conferidas; recursos externos não copiados',palavras_corpo=words,alerta='HTML integral privado; a licença do capítulo não abrange automaticamente toda a página.',pagina_autorizada=canonical),''
