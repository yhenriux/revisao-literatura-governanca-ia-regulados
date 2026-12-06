"""Reconciliar ano ausente ou divergente com PubMed, reaproveitando JATS em quarentena."""
import datetime,hashlib,json,pathlib,re,sqlite3,sys,time,xml.etree.ElementTree as E
from urllib.parse import urlsplit,urlencode
from difflib import SequenceMatcher
from recuperar import fetch,save,attempt_id
import pmc_oai as pmc
B=pathlib.Path(__file__).resolve().parents[1]/'privado'; P=B/'06_evidencias_pmc_dirigido';P.mkdir(exist_ok=True)
C=sqlite3.connect(B/'06_operacao.sqlite',timeout=10)
def xtext(n,path):return pmc.txt(n.find(path))
def safeparse(raw):
    if re.search(br'<!ENTITY|<!DOCTYPE[^>]*\[',raw,re.I): raise ValueError('entidades não permitidas')
    r=E.fromstring(re.sub(br'<!DOCTYPE[^>]+>',b'',raw,count=1))
    for n in r.iter():n.tag=n.tag.rsplit('}',1)[-1]
    return r
def onqueue():
    for rid,doc,u,p in C.execute("""SELECT r.id,r.doc,r.url,d.payload FROM route r JOIN doc d ON d.id=r.doc
        WHERE r.kind=? AND r.state='tentado' AND d.truth!='texto_recuperado_conferido'""",(pmc.KIND,)):
        f=B/'pipeline_raw'/(rid+'.pmc-candidato')
        if not f.exists() or (P/(doc+'-ano-reconciliado.json')).exists():continue
        negative=P/(doc+'-ano-nao-confirmado.json')
        if negative.exists():
            mark=json.loads(negative.read_text())
            if mark.get('sha256')==hashlib.sha256(f.read_bytes()).hexdigest():continue
        data=json.loads(p)
        if data['publication_year']:continue
        raw=f.read_bytes();ar=safeparse(raw).find('./GetRecord/record/metadata/article')
        if ar is None:continue
        m=ar.find('./front/article-meta')
        if m is None or xtext(m,'./article-id[@pub-id-type="doi"]').casefold()!=data['doi'].casefold():continue
        if SequenceMatcher(None,pmc.norm(data['title']),pmc.norm(xtext(m,'./title-group/article-title'))).ratio()<.98:continue
        pmid=xtext(m,'./article-id[@pub-id-type="pmid"]')
        if not pmid.isdigit():continue
        years={pmc.txt(n) for n in m.findall('./pub-date/year') if pmc.txt(n).isdigit()}
        sur=[pmc.txt(n) for n in m.findall('.//contrib[@contrib-type="author"]/name/surname')]
        if len(years)!=1 or not sur or not f' {pmc.norm(sur[0])} ' in f' {pmc.norm(data["authors"])} ':continue
        yield (rid,doc,u,data,raw,pmid,next(iter(years)),sur)
items=list(onqueue())[:30]
if not items:sys.exit('Nenhum JATS com ano ausente e identidade candidata.')
host='eutils.ncbi.nlm.nih.gov'
with C:
    C.execute('BEGIN IMMEDIATE')
    held=C.execute('SELECT next_at FROM host WHERE name=?',(host,)).fetchone()
    if (held and held[0]>time.time()) or C.execute('SELECT 1 FROM lease_live WHERE host=?',(host,)).fetchone():sys.exit('Aguardar fonte.')
    C.execute('INSERT OR REPLACE INTO host VALUES(?,?,?)',(host,time.time()+45,'conferência bibliográfica PubMed'))
url='https://'+host+'/entrez/eutils/efetch.fcgi?'+urlencode(dict(db='pubmed',retmode='xml',id=','.join(sorted({x[5] for x in items}))))
code,reason,body,retry,secs=fetch(url,3_000_000,15,'application/xml,text/xml')
when=datetime.datetime.now(datetime.timezone.utc).isoformat()
with C:
    C.execute('UPDATE host SET next_at=?,reason=? WHERE name=?',(time.time()+max(60,retry,3600 if code in (401,403,429,503) else 0),str(code),host))
save(P/('pubmed-efetch-'+when.replace(':','-')+'.json'),dict(url=url,http=code,motivo=reason,utc=when,segundos=secs))
if code!=200 or not body:sys.exit('Consulta bibliográfica não retornou XML.')
lookup={xtext(n,'./MedlineCitation/PMID'):n for n in safeparse(body).findall('./PubmedArticle')}
for rid,doc,u,d,raw,pmid,yr,sur in items:
    negative=P/(doc+'-ano-nao-confirmado.json')
    def reject(reason):
        save(negative,dict(doi=d['doi'],pmid=pmid,sha256=hashlib.sha256(raw).hexdigest(),motivo=reason,consulta=url,utc=when))
    n=lookup.get(pmid)
    if n is None:
        reject('PMID não encontrado na resposta bibliográfica');continue
    pd=xtext(n,'./PubmedData/ArticleIdList/ArticleId[@IdType="doi"]')
    article=n.find('./MedlineCitation/Article')
    if article is None or pd.casefold()!=d['doi'].casefold():
        reject('DOI do PubMed divergente ou PubMed sem registro de artigo');continue
    pyear=xtext(article,'./Journal/JournalIssue/PubDate/Year')
    if pyear!=yr:
        reject('Ano do fascículo divergente ou ausente no PubMed');continue
    if SequenceMatcher(None,pmc.norm(d['title']),pmc.norm(xtext(article,'./ArticleTitle'))).ratio()<.98:
        reject('Título do PubMed divergente');continue
    pa=[xtext(a,'./LastName') for a in article.findall('./AuthorList/Author') if xtext(a,'./LastName')]
    if not pa or list(map(pmc.norm,pa))!=list(map(pmc.norm,sur)):
        reject('Autoria do PubMed e JATS não coincide');continue
    z,err=pmc.validate(raw,{**d,'publication_year':yr,'authors':pa[0]+'; '+d['authors']},re.search(r'%3A(\d+)&',u)[1])
    if not z:
        reject(err);continue
    if article.find('./PublicationTypeList/PublicationType[.="Retracted Publication"]') is not None:
        reject('PubMed identifica publicação retratada; manter em fila editorial');continue
    f=B/'tentativas'/(''+doc+'.json')
    evidence=P/(doc+'-ano-reconciliado.json')
    with C:
        C.execute('BEGIN IMMEDIATE')
        if C.execute('SELECT 1 FROM lease_live WHERE doc=?',(doc,)).fetchone():continue
        j=json.loads(f.read_text())
        if j['data']:continue
        previous=next((a for a in reversed(j['calls']) if a['url']==u and a['http_status']==200 and a['resultado']=='tentativa_sem_validacao'),None)
        if previous is None:continue
        save(evidence,dict(doi=pd,pmid=pmid,ano=yr,autores=pa,fonte='https://pubmed.ncbi.nlm.nih.gov/'+pmid+'/',consulta=url,recibo_original=dict(previous),utc=when))
        previous.update(resultado='recuperado_conferido',motivo='Revalidação offline do JATS do PMC: ano ausente na matriz confirmado no PubMed; DOI, PMCID, título, sobrenomes e licença conferidos.')
        z.update(arquivo=doc+'.xml',versao='JATS integral editorial com ano confirmado no PubMed',alerta='Ano bibliográfico confirmado separadamente; matriz da triagem não alterada.')
        out=B/'06_fulltext'/z['arquivo'];tmp=out.with_suffix('.staging');tmp.write_bytes(raw);tmp.replace(out)
        j['data']=z;save(f,j)
        old=attempt_id(doc,u,previous['executado_utc'],200,'tentativa_sem_validacao')
        new=attempt_id(doc,u,previous['executado_utc'],200,'recuperado_conferido')
        C.execute('UPDATE attempt SET id=?,outcome=?,detail=? WHERE id=?',(new,previous['resultado'],previous['motivo'],old))
        C.execute("UPDATE doc SET truth='texto_recuperado_conferido' WHERE id=?",(doc,))
        C.execute("UPDATE route SET state=CASE WHEN id=? THEN 'recuperado' WHEN state IN ('pendente','aguardar') THEN 'copia_existente' ELSE state END WHERE doc=?",(rid,doc))
    print(doc,pmid,yr,z['sha256'])
