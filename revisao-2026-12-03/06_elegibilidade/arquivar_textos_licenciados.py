"""Make an unmodified redistribution pack only for files with unambiguous CC BY/CC0 on the actual item."""
from pathlib import Path
import csv,hashlib,json,re,subprocess,zipfile,sys
import xml.etree.ElementTree as ET
from collections import Counter
P=Path(__file__).resolve().parent; V=P/'privado'; AC=P/'repositorio_textos'; AC.mkdir(exist_ok=True)
def read(f):
    with (V/f).open(encoding='utf-8-sig',newline='') as x:return list(csv.DictReader(x,delimiter=';'))
def txt(x):return ' '.join(x.itertext()) if x is not None else ''
LICENSE=re.compile(r'creativecommons\.org/(licenses/[a-z-]+/[1-4]\.0|publicdomain/zero/1\.0)(?:/[\w-]+)?',re.I)
ALLOWED={'licenses/by/4.0','licenses/by/3.0','publicdomain/zero/1.0'}
CREDIT=re.compile(r'(reproduced|reprinted|adapted|used)\s+(here\s+)?(by|with)\s+(kind\s+)?permission|not (covered|included) by the (article|creative commons) licen[cs]e',re.I)
success={r['document_id']:r for r in read('06_auditoria_recuperacao.csv') if r['resultado']=='recuperado_conferido'}
db=read('06_fila_documentos.csv')
existing=set()
if len(sys.argv)>1:
    with Path(sys.argv[1]).open(encoding='utf-8-sig',newline='') as f:
        existing={x['sha256'] for x in csv.DictReader(f)}
eligible=[]; reasons=Counter()
# Cópias preservadas: conteúdo com entrevistas qualitativas ou imagens de serviço requer inspeção individual.
hold_file=V/'06_restricoes_redistribuicao.json'
if not hold_file.is_file():
    raise SystemExit("Falta a lista privada de restrições de redistribuição auditadas.")
HOLD_PUBLIC=set(json.loads(hold_file.read_text(encoding='utf-8'))['dois_em_reserva'])
for r in db:
    if not r['arquivo'] or r['sha256'] in existing:continue
    if r['doi'].lower() in HOLD_PUBLIC:
        reasons['privacidade_ou_direitos_terceiros_a_conferir']+=1;continue
    if r['licenca'].startswith('Cópia integral oferecida pelo arXiv; licença de redistribuição não demonstrada'):
        reasons['somente_acervo_privado_arxiv']+=1;continue
    f=V/'06_fulltext'/r['arquivo']; b=f.read_bytes(); assert hashlib.sha256(b).hexdigest()==r['sha256']
    licensing=''; credits=''; third=False; published_year=r['publication_year']; jats_authors=[]
    a=success[r['document_id']]
    proof=V/'06_evidencias_editor_dirigido'/(r['document_id']+'.json')
    cr=(json.loads(proof.read_text()).get('metadados_crossref',{}) if proof.exists() else {})
    crosslic={m.group(1).lower() for x in cr.get('license',[]) if x.get('content-version')!='tdm' for m in LICENSE.finditer(x.get('URL',''))}
    if f.suffix=='.xml':
        root=ET.fromstring(b)
        for e in root.iter():e.tag=e.tag.rsplit('}',1)[-1]
        root=root if root.tag=='article' else root.find('.//article')
        meta=root.find('./front/article-meta')
        perm=meta.find('permissions')
        licensing=' '.join([txt(perm),*(str(v) for li in perm.iter() for k,v in li.attrib.items() if k.rsplit('}',1)[-1]=='href')]) if perm is not None else ''
        # Declared item-level permissions other than the article-wide license need individual review.
        third=any(x is not perm for x in root.findall('.//permissions')) or any(CREDIT.search(txt(x)) for x in root.findall('.//fig')+root.findall('.//table-wrap')+root.findall('.//disp-quote'))
        credits=' '.join(txt(x) for x in meta.findall('./permissions/copyright-statement')).strip()
        jats_authors=[]
        for person in meta.findall('./contrib-group/contrib[@contrib-type="author"]'):
            who=' '.join(txt(person.find(x)).strip() for x in ('./name/given-names','./name/surname')).strip()
            jats_authors.append(who or txt(person.find('./collab')).strip())
        verified_years=set(r['anos_jats'].split('|'))-{''}
        if not published_year and r['versao']=='JATS integral editorial com ano confirmado no PubMed' and len(verified_years)==1:
            published_year=next(iter(verified_years))

    elif f.suffix=='.pdf':
        try:
            cover=subprocess.run(['pdftotext','-f','1','-l','4',str(f),'-'],capture_output=True,check=True,timeout=10).stdout.decode('utf-8','replace')
            lines=cover.splitlines()
            licensing=' '.join(line for i,line in enumerate(lines) if 'creativecommons.org/' in line.lower() and re.search(r'(?i)this (?:work|article|paper) is (?:licensed|distributed)|creative commons.{0,55}(?:attribution|license)', ' '.join(lines[max(0,i-4):i+2])))
            if not licensing:
                # Explicit CC BY 4.0 on an item cover, corroborated by the same DOI in Crossref.
                proof=V/'06_evidencias_editor_dirigido'/(r['document_id']+'.json')
                if proof.exists() and r['doi'].lower() in cover.lower():
                    cr=json.loads(proof.read_text()).get('metadados_crossref',{})
                    if cr.get('DOI','').lower()==r['doi'].lower():
                        contract=re.search(r'(?i)this article is published as open access under the creative commons attribution 4[.]0 international license \(CC BY 4[.]0\)', ' '.join(cover.split()))
                        direct_lic_urls={li.get('URL','').rstrip('/') for li in cr.get('license',[]) if li.get('content-version')!='tdm'}
                        if contract and direct_lic_urls in ({'https://creativecommons.org/licenses/by/4.0'},{'http://creativecommons.org/licenses/by/4.0'}):
                            licensing='https://creativecommons.org/licenses/by/4.0/'
            if (not licensing and r['doi'].startswith('10.1016/') and crosslic=={'licenses/by/4.0'}
                and cr.get('DOI','').lower()==r['doi'] and r['doi'] in cover.lower()):
                notice=re.search(r'(?i)this is an open access article under the CC BY licen[cs]e \(https?://creativecommons[.]org/licenses/by/4[.]0/?\)', ' '.join(cover.split()))
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                actual={m.group(1).lower() for m in LICENSE.finditer(ann)}
                if notice and actual=={'licenses/by/4.0'}:licensing='https://creativecommons.org/licenses/by/4.0/'
            if not licensing and r['doi']=='10.46900/apn.v5i2.191' and crosslic=={'licenses/by/4.0'} and cr.get('DOI','').lower()==r['doi'] and 'License terms' in cover and r['doi'] in cover:
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                found={m.group(1).lower() for m in LICENSE.finditer(ann)}
                if found=={'licenses/by/4.0'} and len(re.findall(r'creativecommons[.]org/licenses/by/4[.]0/',ann))>=2:
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            if (not licensing and r['doi'].startswith('10.1088/') and crosslic=={'licenses/by/4.0'}
                and a['url_final']=='https://iopscience.iop.org/article/'+r['doi']+'/pdf'
                and cr.get('DOI','').lower()==r['doi'] and r['doi'] in cover.lower()):
                first=subprocess.run(['pdftotext','-layout','-f','1','-l','2',str(f),'-'],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                notice=re.search(r'(?i)content from this work may be used under the terms of the creative commons attribution 4[.]0 licen[cs]e', ' '.join(first.split()))
                if notice and {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}:
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            if not licensing and r['doi'].startswith('10.3389/') and crosslic=={'licenses/by/4.0'} and cr.get('DOI','').lower()==r['doi'] and r['doi'] in cover.lower():
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                msg=re.search(r'(?i)(?:open.access article distributed under the terms of|distributed under the terms of) the creative commons attribution licen[cs]e \(cc by\)', ' '.join(cover.split()))
                if msg and {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}:
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            if not licensing and a['fonte']=='PDF de anais públicos CEUR confirmado por DataCite' and proof.exists():
                dc=json.loads(proof.read_text()).get('metadados_datacite',{})
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                msg=re.search(r'(?i)copyright for this paper by its authors[.] use permitted under creative commons license attribution 4[.]0 international \(cc by 4[.]0\)', ' '.join(cover.split()))
                if dc.get('doi','')==r['doi'] and msg and {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}:
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            if not licensing and r['doi']=='10.1016/j.ejrad.2024.111756' and a['url_final']=='https://d-nb.info/1344798535/34':
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                notice=re.search(r'This is an open access article under the CC BY license \(https?://creativecommons[.]org/licenses/by/4[.]0/\)', ' '.join(cover.split()),re.I)
                if notice and crosslic=={'licenses/by/4.0'} and cr.get('DOI','').lower()==r['doi'] and r['doi'] in cover.lower() and {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}:
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            proofdata=json.loads(proof.read_text()) if proof.exists() else {}
            direct_notices={
              '10.5937/ptp2303001k':'https://casopis.pravni-fakultet.edu.rs/index.php/ltp/article/download/716/662/1801',
              '10.61351/mf.v1i1.67':'https://mf-journal.com/article/download/67/119/1464'}
            if not licensing and r['doi'] in direct_notices and a['url_final']==proofdata.get('arquivo_pdf')==direct_notices[r['doi']] and cr.get('DOI','').lower()==r['doi'] and crosslic=={'licenses/by/4.0'}:
                raw=subprocess.run(['pdftotext','-raw','-f','1','-l','1',str(f),'-'],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                compact=re.sub(r'\s+','',raw.casefold()).replace('open-access','openaccess')
                if r['doi'] in compact and re.search(r'(?:thisarticleisanopenaccessarticledistributedunderthetermsandconditionsofthecreativecommonsattribution\(ccby\)license\(https?://creativecommons[.]org/licenses/by/4[.]0/\))',compact):
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            if not licensing and r['doi']=='10.55056/cte.616':
                ep=proofdata.get('evidencia_licenca',{})
                page='https://acnsci.org/journal/index.php/cte/article/view/616/'
                src='https://acnsci.org/journal/index.php/cte/article/download/616/647/1086'
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                if (ep.get('sha256')==r['sha256'] and ep.get('fonte')==page==proofdata.get('pagina_fonte') and
                    a['url_final']==src==proofdata.get('arquivo_pdf') and cr.get('DOI','').lower()==r['doi'] and
                    crosslic=={'licenses/by/4.0'} and '0000-0003-0086-2420' in cover and
                    'Creative Commons License Attribution 4.0 International' in ' '.join(cover.split()) and
                    {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}):
                    licensing=ep['url']
            if not licensing and r['doi']=='10.31243/jesse.uta.v2i1.2998.2026':
                ep=proofdata.get('evidencia_licenca',{})
                page='https://revistas.uta.edu.ec/erevista/index.php/jesse/article/view/2998'
                src='https://revistas.uta.edu.ec/erevista/index.php/jesse/article/download/2998/3385/10353'
                if (ep.get('sha256')==r['sha256'] and ep.get('fonte')==page==proofdata.get('pagina_fonte') and
                    ep.get('url')=='https://creativecommons.org/licenses/by/4.0/' and ep.get('titular')=='Sebastian Camino' and
                    a['url_final']==src==proofdata.get('arquivo_pdf') and cr.get('DOI','').lower()==r['doi'] and
                    crosslic=={'licenses/by/4.0'} and 'Sebastián Camino-Moreno' in cover):
                    licensing=ep['url']
            if not licensing and a['fonte']=='DROPS oficial confirmado pelo DataCite':
                md=proofdata.get('metadados_datacite',{})
                pdf_lic=re.findall(r'(?im)^[ \t]*License[ \t]+([^\r\n]+)[ \t]*$',cover)
                if (md.get('doi','').lower()==r['doi'] and r['doi'] in cover.lower() and
                    md.get('url')==proofdata.get('pagina_fonte') and a['url_final']==proofdata.get('arquivo_pdf') and
                    any(j.get('rightsIdentifier')=='cc by 4.0' and j.get('rightsUri','').startswith('https://creativecommons.org/licenses/by/4.0/') for j in md.get('rightsList',[])) and
                    'under a Creative Commons BY 4.0 International license' in cover and
                    all(l.strip()=='Creative Commons BY 4.0 International license' for l in pdf_lic)):
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            confirmed={
                '10.37016/mr-2020-154':(
                    'https://misinforeview.hks.harvard.edu/wp-content/uploads/2024/08/makhortykh-_stochastic-lies_20240826.pdf',
                    'https://misinforeview.hks.harvard.edu/article/stochastic-lies-how-llm-powered-chatbots-deal-with-russian-disinformation-about-the-war-in-ukraine/',
                    r'Creative Commons Attribution 4[.]0 International \(CC BY 4[.]0\)'),
                '10.31891/csit-2026-3-5':(
                    'https://csitjournal.khmnu.edu.ua/index.php/csit/article/download/645/437',
                    'https://csitjournal.khmnu.edu.ua/index.php/csit/article/view/645',
                    r'distributed under the terms of the Creative Commons CC-BY 4[.]0')
            }
            settled=confirmed.get(r['doi'])
            if not licensing and settled and a['url_final']==settled[0] and cr.get('DOI','').lower()==r['doi'] and (cr.get('resource') or {}).get('primary',{}).get('URL')==settled[1] and r['doi'] in cover.lower():
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                if re.search(settled[2], ' '.join(cover.split()),re.I) and {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}:
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            if not licensing and r['doi']=='10.7759/cureus.50729' and a['url_final']=='https://assets.cureus.com/uploads/original_article/pdf/213293/20231218-16883-1yezre0.pdf':
                # Publisher PDF statement corroborated by the matching PMC record PMC10727113.
                if cr.get('DOI','').lower()==r['doi'] and r['doi'] in cover.lower() and re.search(r'distributed under the terms of the Creative Commons Attribution License CC-BY 4[.]0', ' '.join(cover.split()),re.I):
                    licensing='https://creativecommons.org/licenses/by/4.0/'
            full=subprocess.run(['pdftotext',str(f),'-'],capture_output=True,check=True,timeout=12).stdout.decode('utf-8','replace')
            if not licensing and r['doi']=='10.33607/bjshs.v1i134.1570':
                ep=proofdata.get('evidencia_licenca',{})
                if (r['doi'] in cover.lower() and r['sha256']==ep.get('sha256')
                    and ep.get('url')=='https://creativecommons.org/licenses/by/4.0/'
                    and a['url_final']==proofdata.get('arquivo_pdf')=='https://journals.lsu.lt/baltic-journal-of-sport-health/article/download/1570/1136'
                    and (cr.get('resource') or {}).get('primary',{}).get('URL')==proofdata.get('pagina_fonte')=='https://journals.lsu.lt/baltic-journal-of-sport-health/article/view/1570'
                    and crosslic=={'licenses/by/4.0'} and 'Creative Commons Attribution 4.0 International License' in ' '.join(cover.split())
                    and ep.get('credito') in cover):
                    ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                    if {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}:
                        licensing=ep['url']
            if not licensing and a['fonte']=='DROPS LIPIcs oficial confirmado pelo DataCite':
                proofdata=json.loads(proof.read_text()) if proof.exists() else {}
                md=proofdata.get('metadados_datacite',{})
                origin=proofdata.get('arquivo_pdf','')
                if (a['url_final']==origin and origin.startswith('https://drops.dagstuhl.de/storage/00lipics/')
                    and md.get('doi','').lower()==r['doi'].lower() and (md.get('url','').lower()=='https://drops.dagstuhl.de/entities/document/'+r['doi'].lower())
                    and any(j.get('rightsIdentifier')=='cc by 4.0' and j.get('rightsUri','').startswith('https://creativecommons.org/licenses/by/4.0/') for j in md.get('rightsList',[]))
                    and r['doi'].casefold() in cover.casefold() and 'licensed under Creative Commons License CC-BY 4.0' in cover):
                    ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                    if {m.group(1).lower() for m in LICENSE.finditer(ann)}=={'licenses/by/4.0'}:
                        licensing='https://creativecommons.org/licenses/by/4.0/'
            if r['doi']=='10.56294/ai2025436':
                ep=proofdata.get('evidencia_licenca',{})
                names=['Iyanu Emmanuel Olatunbosun','Abosede Rebecca Olatunbosun']
                page='https://ai.ageditor.ar/index.php/ai/article/view/436'
                src='https://ai.ageditor.ar/index.php/ai/article/download/436/210'
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                front=' '.join(cover.split())
                if (ep.get('sha256')==r['sha256'] and ep.get('pagina_sha256')=='10bd2ac8ef830064fb1e18d24456e84ee243c5f437e7341e2fe278c8666c69b4'
                    and a['url_final']==src==proofdata.get('arquivo_pdf') and page==ep.get('fonte')==cr.get('resource',{}).get('primary',{}).get('URL')
                    and cr.get('DOI','').lower()==r['doi'] and r['doi'] in front and all(n in front for n in names) and names==ep.get('autores')
                    and 'distribuido bajo los términos de una licencia Creative Commons' in front
                    and crosslic=={'licenses/by/4.0'}=={m.group(1).lower() for m in LICENSE.finditer(ann)}):
                    licensing=ep['url']
                else:
                    licensing=''
            if r['doi']=='10.1007/s44217-026-01694-5':
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                notice=re.search(r'(?i)open access this article is licensed under a creative commons attribution 4[.]0 international license', ' '.join(cover.split()))
                if (notice and r['sha256']=='b179f14743fefa533769b6b1322a00350239147a08944dec9002878d4bba0fc3'
                    and a['url_final']=='https://www.dora.lib4ri.ch/eawag/dload/eawag:36969/PDF/view'
                    and cr.get('DOI','').lower()==r['doi'] and r['doi'] in cover.lower()
                    and cr.get('resource',{}).get('primary',{}).get('URL')=='https://link.springer.com/10.1007/s44217-026-01694-5'
                    and r['authors']=='Maryna Lakhno'
                    and crosslic=={'licenses/by/4.0'}=={m.group(1).lower() for m in LICENSE.finditer(ann)}):
                    licensing='https://creativecommons.org/licenses/by/4.0/'
                else:licensing=''
            if r['doi']=='10.58536/j-hytel.224':
                ep=proofdata.get('evidencia_licenca',{})
                page='https://edutech-journals.org/index.php/j-hytel/article/view/224'
                src='https://edutech-journals.org/index.php/j-hytel/article/download/224/111'
                names=['Constance de Saint Laurent','Vlad Glaveanu','Ioana Literat','Ingunn Ness']
                normalized=' '.join(full.split())
                boilerplate=('If certain material is not covered by the article’s Creative Commons license and its intended use '
                    'is not permitted by statutory regulation or exceeds the allowed usage, permission must be obtained directly '
                    'from the copyright holder.')
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                if (r['sha256']==ep.get('sha256')=='fe274b27a962fbadc5c15bd4f1f5b25ed5b1290bfdab6289295db4d2418ecb98'
                    and ep.get('pagina_sha256')=='9580685de5ae9d9a08098a3d50a7e5853e837c5336f5c7ec0b878402eaa50789'
                    and a['url_final']==src==proofdata.get('arquivo_pdf')
                    and page==ep.get('fonte')==cr.get('resource',{}).get('primary',{}).get('URL')
                    and cr.get('DOI')==r['doi'] and r['doi'] in cover
                    and all(n in cover for n in names) and names==ep.get('autores')
                    and ep.get('url')=='https://creativecommons.org/licenses/by/4.0/'
                    and 'This is an open-access article under the CC BY 4.0 license.' in cover
                    and normalized.count(boilerplate)==1
                    and crosslic=={'licenses/by/4.0'}=={m.group(1).lower() for m in LICENSE.finditer(ann)}):
                    licensing=ep['url']
                    # This exact reviewed file has no separate credits; only its generic publisher disclaimer matches.
                    full=normalized.replace(boilerplate,'',1)
                else:licensing=''
            if r['doi']=='10.14295/bjs.v6i2.943':
                page='https://periodicos.cerradopub.com.br/bjs/article/view/943'
                src='https://periodicos.cerradopub.com.br/bjs/article/download/943/707'
                notice=('Copyright for this article is retained by the author(s), with first publication rights granted to the journal. '
                    'This is an open-access article distributed under the terms and conditions of the Creative Commons Attribution '
                    'license (http://creativecommons.org/licenses/by/4.0/).')
                final=' '.join(full.split())
                names=['Pantelis Pergantis','Nikolaos Bardis','Charalabos Skianis','Athanasios Drigas']
                observed=[' '.join((u.get('given',''),u.get('family',''))).strip() for u in cr.get('author',[])]
                if (r['sha256']=='c01c8890018193f54e23e4af1a0d87d81fe3c7905f6f9993e7926b919e6eaf18'
                    and a['url_final']==src==proofdata.get('arquivo_pdf') and crosslic=={'licenses/by/4.0'}
                    and cr.get('resource',{}).get('primary',{}).get('URL')==page and cr.get('DOI')==r['doi'] and r['doi'] in cover
                    and notice in final and names==observed and all(n in ' '.join(cover.split()) for n in names)):
                    licensing='https://creativecommons.org/licenses/by/4.0/'
                else:licensing=''
            if r['doi']=='10.31181/jscda11202324':
                page='http://jscda-journal.org/index.php/jscda/article/view/24'
                src='https://jscda-journal.org/index.php/jscda/article/download/24/18'
                names=['Abdullah Önden','Mohammed Alnour']
                front=' '.join(cover.split())
                ann=subprocess.run(['pdfinfo','-url',str(f)],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
                if (r['sha256']=='147d5d777dc92dfb1f7d1d3007deb598e9e907268cf3918ab345f825773051a9'
                    and a['url_final']==src==proofdata.get('arquivo_pdf') and cr.get('DOI')==r['doi']
                    and cr.get('resource',{}).get('primary',{}).get('URL')==page and r['doi'] in front
                    and '© The Author(s) 2023| Creative Commons Attribution 4.0 International License' in front
                    and all(n in front for n in names)
                    and crosslic=={'licenses/by/4.0'}=={m.group(1).lower() for m in LICENSE.finditer(ann)}):
                    licensing='https://creativecommons.org/licenses/by/4.0/'
                else:
                    licensing=''
            if r['doi']=='10.54536/jeteli.v2i2.8642':
                ep=proofdata.get('evidencia_licenca',{})
                page='https://journals.e-palli.com/home/index.php/jeteli/article/view/8642'
                src='https://journals.e-palli.com/home/index.php/jeteli/article/download/8642/4201'
                names=['Ilias Vasileiou','Evangelos Mantsos','Zoe Krokou','Olga Kofa','Georgios Polydoros']
                if (r['sha256']==ep.get('sha256')=='2b8521c379bbd7ac96e653d47cb2e7246fb8591ae4ac71a0281475ea392ffa38'
                    and ep.get('pagina_sha256')=='81c20ca0d892578efcdbc7bf8d1865257b4e4d4200657182a3c7efe4e8fc2028'
                    and a['url_final']==src==proofdata.get('arquivo_pdf')
                    and page==ep.get('fonte')==cr.get('resource',{}).get('primary',{}).get('URL')
                    and crosslic=={'licenses/by/4.0'} and cr.get('DOI')==r['doi'] and r['doi'] in cover
                    and all(n in ' '.join(cover.split()) for n in names) and names==ep.get('autores')
                    and ep.get('url')=='https://creativecommons.org/licenses/by/4.0/'):
                    licensing=ep['url']
                else:licensing=''
            # Exact article-level license with no competing copyright/third-party notice.
            third=bool(CREDIT.search(full) or re.search(r'all rights reserved',cover,re.I))
            credits=' '.join(x.strip() for x in lines if re.search(r'(?i)^(?:copyright\s+)?©.{0,80}\b20[0-9]{2}\b',x.strip()))
            if r['doi'] in {'10.56294/ai2025436','10.58536/j-hytel.224','10.54536/jeteli.v2i2.8642'} and licensing:
                credits=ep['titular']
            if r['doi']=='10.14295/bjs.v6i2.943' and licensing:
                credits='Copyright retained by the authors; first publication rights granted to the journal.'
            if a['fonte']=='DROPS oficial confirmado pelo DataCite':
                layout=subprocess.run(['pdftotext','-layout',str(f),'-'],capture_output=True,check=True,timeout=12).stdout.decode('utf-8','replace')
                per_section=re.findall(r'(?im)^[ \t]*License[ \t]+([^\r\n]+)[ \t]*$',layout)
                third=third or not per_section or any(l.strip()!='Creative Commons BY 4.0 International license' for l in per_section)
            if r['doi']=='10.31243/jesse.uta.v2i1.2998.2026' and licensing and not credits:
                credits='Copyright (c) 2026 Sebastian Camino (fonte editorial)'

        except (OSError,subprocess.SubprocessError):
            reasons['formato_sem_evidencia_licenca']+=1;continue
    else:
        reasons['formato_sem_evidencia_licenca']+=1;continue
    lic={m.group(1).lower() for m in LICENSE.finditer(licensing)}
    if len(lic)!=1 or not lic.issubset(ALLOWED) or third or (crosslic and crosslic!=lic):
        reasons['licenca_mista_restrita_ou_a_conferir']+=1;continue
    auth='; '.join(jats_authors) if jats_authors and all(jats_authors) else r['authors']
    if r['doi'] in {'10.56294/ai2025436','10.58536/j-hytel.224','10.54536/jeteli.v2i2.8642'} and licensing:
        auth='; '.join(ep['autores'])
    if r['doi']=='10.14295/bjs.v6i2.943' and licensing:
        auth='; '.join(names)
    if r['doi']=='10.24818/ea/2024/s18/1241' and a['url_final']=='https://www.amfiteatrueconomic.ro/temp/Article_3369.pdf':
        auth='Marcel Ioan Boloș; Ștefan Rusu; Claudia Diana Sabău-Popa; Dana Simona Gherai; Adrian Negrea; Mihai-Ioan Crișan'
    if r['doi']=='10.31243/jesse.uta.v2i1.2998.2026' and not auth and cr.get('DOI')==r['doi']:
        auth='Sebastián Camino-Moreno'

    if r['doi']=='10.1088/1755-1315/1546/1/012027' and not auth and cr.get('DOI','').lower()==r['doi']:
        names=['Shadaab Ghani','Anne Håkansson','Oleksii Pasichnyi','Hossein Shahrokni']
        observed=[' '.join((a.get('given',''),a.get('family',''))).strip() for a in cr.get('author',[])]
        front=' '.join(cover.split())
        if observed==names and all(name in front for name in names):
            auth='; '.join(names)

    if r['doi']=='10.7759/cureus.50729':
        assert cr.get('DOI','').lower()==r['doi']
        auth='Thomas F. Heston'
    if r['document_id']=='DOC-3739ae426c078016':
        proof=V/'06_evidencias_editor_dirigido'/(r['document_id']+'.json')
        meta=json.loads(proof.read_text())['metadados_crossref']
        assert meta['DOI'].lower()==r['doi'].lower()
        auth='; '.join((u.get('given','')+' '+u['family']).strip() for u in meta['author'])
        assert auth.startswith('Kacper Wrzosek;')
    if not r['title'] or not auth or not r['doi'] or not a['url_final']:
        reasons['atribuicao_incompleta']+=1;continue
    eligible.append((f,dict(arquivo='',titulo=r['title'],autores=auth,ano=published_year,doi=r['doi'],fonte=a['url_final'],licenca='https://creativecommons.org/'+next(iter(lic))+'/',credito_original=credits,versao=r['versao'],alteracoes='nenhuma; arquivo de origem preservado',sha256=r['sha256'])))
eligible.sort(key=lambda z:(len(z[0].read_bytes()),z[1]['doi']))
# Deterministic archive part names from the included file hashes; stable links when the collection grows.
# About 1 MiB uncompressed per part to stay within connector transfer limits.
parts=[]; current=[]; size=0
for item in eligible:
    s=item[0].stat().st_size
    if current and size+s>750000:parts.append(current);current=[];size=0
    current.append(item);size+=s
if current:parts.append(current)
index=[];info=[]
for block in parts:
    key=hashlib.sha256(''.join(x[1]['sha256'] for x in block).encode()).hexdigest()[:12]
    arc=AC/('textos-licenciados-'+key+'.zip')
    with zipfile.ZipFile(arc,'w',zipfile.ZIP_DEFLATED) as z:
        for f,rec in block:
            name=rec['sha256'][:20]+f.suffix
            z.write(f,name); rec['arquivo']=name; index.append(dict(pacote=arc.name,**rec))
    with zipfile.ZipFile(arc) as z:
        assert all(hashlib.sha256(z.read(rec['arquivo'])).hexdigest()==rec['sha256'] for _,rec in block)
    info.append(dict(pacote=arc.name,quantidade=len(block),bytes=arc.stat().st_size,sha256=hashlib.sha256(arc.read_bytes()).hexdigest()))
with (AC/'indice_licencas.csv').open('w',encoding='utf-8',newline='') as h:
    fields=['pacote','arquivo','titulo','autores','ano','doi','fonte','licenca','credito_original','versao','alteracoes','sha256']
    w=csv.DictWriter(h,fieldnames=fields);w.writeheader();w.writerows(index)
(AC/'indice_publicacao.json').write_text(json.dumps(dict(aptos=len(eligible),motivos_reserva=dict(reasons),pacotes=info),ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(aptos=len(eligible),motivos_reserva=reasons,pacotes=info),ensure_ascii=False))
