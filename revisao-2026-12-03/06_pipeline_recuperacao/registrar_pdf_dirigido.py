"""Record a legally offered, no-login PDF and an independent Crossref identity receipt."""
import csv,hashlib,json,re,sys,subprocess,unicodedata
from datetime import datetime,timezone
from pathlib import Path
from urllib.parse import urlsplit
D=Path(__file__).resolve().parent/'privado'
replay=sys.argv[-1:]==["--revalidar-http-200"]
doc,pdf,cr,source,context,label=sys.argv[1:-1] if replay else sys.argv[1:]
assert re.fullmatch(r'DOC-[a-f0-9]{16}',doc)
assert urlsplit(source).scheme==urlsplit(context).scheme=='https'
assert label in ('organização do congresso','página pública do primeiro autor','editora','depósito público do autor','repositório universitário aberto','biblioteca nacional aberta')
with (D/'06_fila_documentos.csv').open(encoding='utf-8-sig') as f: row=next(x for x in csv.DictReader(f,delimiter=';') if x['document_id']==doc)
def norm(s):return ' '.join(re.findall(r'\w+',unicodedata.normalize('NFKC',s).casefold()))
b=Path(pdf).read_bytes(); assert b.startswith(b'%PDF-') and b'%%EOF' in b[-4096:]
x=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,check=True,timeout=10).stdout.decode('utf-8','replace')
pages=x.split('\f')
first=norm(pages[0])
# A cover sheet that cites the exact DOI may precede the article title and byline.
if label=='editora' and row['doi'].lower() in pages[0].lower() and len(pages)>2:
 first=norm(' '.join(pages[:2]))
m=json.loads(Path(cr).read_text())['message']
candidate_titles=m['title']+[t+': '+v for t in m['title'] for v in m.get('subtitle',[])]
assert m['DOI'].lower()==row['doi'].lower() and norm(row['title']) in map(norm,candidate_titles)
# Item-specific correction of the publisher's PDF glyph mapping, with bounded page and author evidence.
if (doc=='DOC-b33b5567f092a536' and source=='https://ph01.tci-thaijo.org/index.php/ecticit/article/download/265957/176485'
        and row['doi'].lower() in x.lower() and m.get('page')=='643-657' and len(pages)==16
        and all(re.search(r'(?<!\d)'+str(i)+r'(?!\d)',pg[:230]) for i,pg in enumerate(pages[:-1],643))
        and all(a in first for a in ('tongjai yampaka','duangjai noolek','orawan chunhapran'))):
 first=norm(pages[0].replace('Veri\x1ccation','Verification'))
# Alguns periódicos de Direito citam exclusivamente em notas, sem seção "References".
if row['doi'].lower().startswith('10.3389/') and row['doi'].lower() in x.lower() and norm(row['title']) not in first:
 alternate=subprocess.run(['pdftotext','-f','1','-l','1',pdf,'-'],capture_output=True,check=True,timeout=8).stdout.decode('utf-8','replace')
 if norm(row['title']) in norm(alternate) and row['doi'].lower() in alternate.lower():first=norm(alternate)
refs=bool(re.search(r'(?im)^\s*(?:r\s*eferences|referências|referencias|referensi|daftar pustaka|bibliografía|bibliografia)(?:\s|$)',x) or re.search(r'\br\s*eferences\b',x,re.I))
turf_notes=(row['doi'].lower()=='10.62726/tlj.v5.60' and label=='editora'
 and row['doi'].lower() in x.lower() and 'How to cite:' in x
 and len(re.findall(r'^\s*\d{1,3}\s+\S',x,re.M))>=70
 and len(x.split('\f'))==15)
jus_notes=(row['doi'].lower()=='10.66918/juscorpus.v6i4.2026.27' and label=='editora'
  and source=='https://www.juscorpus.com/wp-content/uploads/2026/07/27.-Lavanya-Anand.pdf'
  and context==(m.get('resource') or {}).get('primary',{}).get('URL') and m.get('page')=='93-103'
  and len(pages)==12 and all(re.search(r'(?m)^ *'+str(93+i)+r' *$',p) for i,p in enumerate(pages[:-1]))
  and len(re.findall(r'^\s*\d{1,2}\s+\S',x,re.M))>=15 and re.search(r'^CONCLUSION$',x,re.M))
delft_note=(row['doi'].lower()=='10.1016/j.ijinfomgt.2023.102642' and label=='repositório universitário aberto'
 and source==context=='https://repository.tudelft.nl/file/File_fac82207-c73b-45c3-8221-d67846b41f90'
 and len(pages)==65 and row['doi'].lower() in pages[0].lower()
 and 'final published version' in first and norm(row['title'].split(':',1)[1]) in norm(' '.join(pages[:2])))
jcu_note=(doc=='DOC-734090c01574e637' and label=='repositório universitário aberto'
 and context=='https://researchonline.jcu.edu.au/92079/' and m.get('page')=='48-52'
 and len(pages)==6 and row['doi'].lower() in x.lower()
 and all(re.search(r'(?<!\d)'+str(48+i)+r'(?!\d)',part) for i,part in enumerate(pages[:-1]))
 and norm(row['title']) in norm(pages[1]) and 'chameera de silva' in norm(pages[1])
 and re.search(r'^\s*3[.]\s+Ryan, R[.] M[.]',x,re.M))
if jcu_note:first=norm(pages[1])
uwl_note=(doc=='DOC-89b891ec2fbea958' and label=='repositório universitário aberto'
 and context=='https://repository.uwl.ac.uk/id/eprint/15555/'
 and urlsplit(source).hostname=='repository.uwl.ac.uk'
 and row['doi'].lower() in pages[0].lower() and 'this is the published version of the final output' in first
 and len(pages)>=3 and 'nevena k dicheva' in norm(pages[1]) and 'nevena kostadinova dicheva'==norm(row['authors']))
ulster_note=(doc=='DOC-bc0dcf806a472c8d' and label=='repositório universitário aberto'
 and source=='https://pure.ulster.ac.uk/ws/files/244202757/Accepted_version.pdf'
 and row['doi'].lower() in pages[0].lower() and 'author accepted version' in first
 and len(pages)>3 and all(a in norm(pages[1]) for a in ('jun liu','chris nugent','dehu yu','lixian xu')))
if uwl_note or ulster_note:first=norm(' '.join(pages[:2]))
rvg_note=(doc=='DOC-04ebb110d7d69f55' and label=='editora'
 and urlsplit(source).hostname=='produccioncientifica.luz.edu.ve' and len(pages)>3
 and row['doi'].lower() in pages[1].lower() and norm(row['title']) in norm(pages[1])
 and all(a in norm(pages[1]) for a in ('altamirano anibal','minango pablo','guachimbosa carolina','guerra jenny'))
 and re.search(r'(?im)^ *Referencias(?: +|$)',x))
if rvg_note:first=norm(pages[1]); refs=True
ro_note=(doc=='DOC-a16f9efb4dda02d0' and label=='editora'
 and urlsplit(source).hostname=='webbut.unitbv.ro' and row['doi'].lower() in pages[0].lower()
 and 'folosirea chatgpt în medicină using chatgpt in medicine' in first and 'carmen sarah dallago' in first)
if ro_note:refs=refs or bool(re.search(r'(?im)\bBibliografie(?:\s|$)',x))
tech_page='https://techreg.org/article/view/22651'
tech_proof=D/'06_evidencias_editor_pistas'/(doc+'.html')
tech_note=(doc=='DOC-36f9c6f7bebf6b34' and replay and label=='editora' and row['doi']=='10.71265/esg7cf11'
 and source=='https://techreg.org/article/download/22651/27075' and m.get('resource',{}).get('primary',{}).get('URL')==tech_page
 and tech_proof.exists() and hashlib.sha256(tech_proof.read_bytes()).hexdigest()=='0d8d513818fae61913e5ab703ee4205a8456414c849691db392312ee48a24791'
 and row['doi'] in pages[0].lower() and m.get('page')=='18-37' and len(pages)==21
 and 'risk regulation of generative ai a case study of microsoft copilot in the australian government' in norm(pages[0])
 and all(n in norm(pages[0]) for n in ('jayson lamchek','van hau trieu'))
 and all(re.match(r'\s*'+str(19+i)+r'\s+Risk Regulation',page) for i,page in enumerate(pages[1:-1]))
 and re.search(r'(?m)^\s*6[.] Conclusion',x) and 'Attribution-Non-Commercial-NoDerivatives 4.0 International License' in pages[-2])
assert (norm(row['title']) in first or delft_note or ro_note or tech_note) and len(x.split())>=500 and (refs or turf_notes or jus_notes or jcu_note or tech_note)
rev_etj=(doc=='DOC-2409fe52f22886e3' and source.startswith('https://zenodo.org/records/18183977/') and label=='depósito público do autor'
 and context=='https://zenodo.org/records/18183977' and norm(row['authors'])=='herbert wanga'
 and m['author'][0].get('name')=='University of Iringa, Tanzania' and 'january 2026' in first and row['doi'].lower() in x.lower())
walisongo_note=(doc=='DOC-ea47e8d54e346a1f' and label=='editora'
 and urlsplit(source).hostname=='journal.walisongo.ac.id' and row['doi'].lower() in pages[0].lower()
 and row['authors'].startswith('Antônio Carlos Picalho; Mateus Rebouças Nascimento; Luciane Maria Fadel')
 and all(a in first for a in ('antonio carlos picalho','mateus rebouças nascimento','luciane maria fadel')))
proof_pairs={
 'DOC-680d9d47e901589a':('https://francis-press.com/papers/15962','https://francis-press.com/uploads/papers/BLgXpbRwWQ2P58GDUwMwoD4SwljmuJiMudY6Y5OT.pdf','5caae9a177caa6d7d4f5b8223fdad644a4770552fb914b606ea79c4491a4b1fc'),
 'DOC-3319d8ea54d701c6':('https://adolescenciaesaude.com/index.php/aes/article/view/1430','https://adolescenciaesaude.com/index.php/aes/article/download/1430/1168','7cecd4d81a9008dd351e3642e50f0377a8b9f11b572c06306c633634ca34fbec')}
editor_receipt={}
if doc in proof_pairs and source==proof_pairs[doc][1] and (m.get('resource') or {}).get('primary',{}).get('URL')==proof_pairs[doc][0]:
 anchor=D/'06_evidencias_editor_pistas'/(doc+'.html')
 if anchor.exists() and hashlib.sha256(anchor.read_bytes()).hexdigest()==proof_pairs[doc][2]:
  editor_receipt={'pagina':proof_pairs[doc][0],'sha256_html':proof_pairs[doc][2]}
fer_note=(doc=='DOC-680d9d47e901589a' and editor_receipt and not m.get('author')
  and row['authors']=='<p>Jia Peiqi</p>' and 'jia peiqi' in first and row['doi'].lower() in pages[0].lower()
  and len(pages)==12 and '206-216' in pages[0])
aes_note=(doc=='DOC-3319d8ea54d701c6' and editor_receipt and m.get('page')=='637-645' and len(pages)==10
  and all('637-645' in p[-300:] for p in pages[:-1]) and all(a in first for a in (
  'payal sharma','milan agravat','pranali mackwan','prateek kothari','amit vyas','moirangthem rebati devi','sumit padihar')))
auth=('Herbert Wanga' if rev_etj else 'Jia Peiqi' if fer_note else 'Payal Sharma' if aes_note else (m['author'][0].get('given','')+' '+m['author'][0]['family']).strip())
jcc_note=(doc=='DOC-0b56496eb7c1b483' and label=='editora'
 and source=='https://journal.parker.edu/article/78102.pdf'
 and m.get('resource',{}).get('primary',{}).get('URL')==context
 and norm(auth)=='eden ti tian chu' and row['authors'].startswith('Eden Ti Tian Chu;')
 and 'eden yi tian chu' in first and 'eric chun pu chu' in first and len(pages)==8
 and all(re.search(r'(?<!\d)'+str(n)+r'(?!\d)',pg.splitlines()[-1]) for n,pg in enumerate(pages[:-1],72) if pg.splitlines()))
qj_note=(doc=='DOC-c525e3719fdc4eca' and label=='editora'
 and urlsplit(source).hostname=='qjssh.com' and row['doi'].lower() in x.lower()
 and auth.casefold()=='anuja chalke' and all(z in first for z in ('chalke a','cheng b l','lee t h','tenk m t t','yeong h y')))
cam_note=(doc=='DOC-61bcbac89cdb2062' and label=='editora' and urlsplit(source).hostname=='www.cambridge.org'
 and row['doi'].lower() in x.lower() and auth=='Delaram Rezaeikhonakdar'
 and row['authors']=='Rezaeikhonakdar D, Rezaeikhonakdar D.' and len(m['author'])==1)
cure_note=(doc=='DOC-9ec36dca4d0e53e8' and urlsplit(source).hostname=='assets.cureus.com'
 and row['doi'].lower() in pages[0].lower() and auth=='Thomas F Heston' and row['authors']=='Heston TF.')
assert qj_note or (rvg_note and auth=='Anibal Altamirano') or jcc_note or norm(auth) in first or (jus_notes and auth=='Lavanya Anand' and 'lavanya ananda' in first) or (delft_note and 'yogesh k dwivedi' in norm(pages[1]))
flag=''
if row['authors']:
 same=fer_note or set(norm(auth).split())==set(norm(row['authors'].split(';')[0]).split())
 reconcile=(doc=='DOC-3739ae426c078016' and label=='editora'
  and context=='https://rspublisher.org/index.php/ijitss/article/view/6484'
  and auth=='Kacper Wrzosek' and row['authors'].startswith('Karol Wrzosek;')
  and all(norm(a) in first for a in ('Karina Udrycka','Kornelia Kuchta','Jan Poleszak')) and row['doi'].lower() in x.lower())
 finance_note=(doc=='DOC-703abaf90e01e45b' and context=='https://bctjournal.com/article_402.html'
   and auth=='Md Khalid Hassan' and row['authors'].startswith('Md Hassan; Shahnaz Parvin;')
   and row['doi'].lower() in x.lower() and 'shahnaz parvin' in first and 'jahangir alam siddikee' in first)
 fold=lambda s:''.join(c for c in unicodedata.normalize('NFKD',s).casefold().replace('ı','i') if not unicodedata.combining(c))
 front_proof=bool(row['doi'].lower().startswith('10.3389/') and row['doi'].lower() in x.lower()
  and (fold(norm(auth))==fold(norm(row['authors'].split(';')[0]))) or
  (doc=='DOC-52ff9bac492b285c' and ''.join(norm(auth).split())=='anishkr' and row['authors'].startswith('Anish KR;')
    and all(norm(a) in first for a in ('Jaya Cherian','Jeena Joseph','Jobin Jose')) and row['doi'].lower() in x.lower()))
 uk_note=(doc=='DOC-b7702bad3b6d203e' and context=='https://ecsdev.org/ojs/index.php/ejsd/article/view/2064'
  and auth=='Anastasiia Bessarab' and row['authors'].startswith('Анастасія Бессараб;')
  and all(norm(a) in first for a in ('Anastasiia Turubarova','Marharyta Kudinova','Kateryna Chervonenko','Mariia Kanibolotska')) and row['doi'].lower() in x.lower())
 initial_note=(doc=='DOC-ab3e3a13b0879c72' and auth=='S Hirides' and row['authors']=='Savvas Hirides'
  and 'corresponding author savvas hirides' in first and row['doi'].lower() in x.lower()
  and urlsplit(source).hostname=='www.stephypublishers.com')
 if fer_note:flag='Autor omitido no depósito Crossref, confirmado na página oficial e no PDF paginado com DOI.'
 if aes_note:flag='Honoríficos da autoria reconciliados; página editorial confirma os sete autores, DOI, PDF e páginas 637–645.'
 if initial_note:auth='Savvas Hirides'
 assert same or cam_note or cure_note or (qj_note and norm(row['authors'].split(';')[0])=='anuja chalke') or (rvg_note and auth=='Anibal Altamirano' and row['authors'].startswith('Aníbal Altamirano Salazar;')) or (walisongo_note and auth=='Antonio Carlos Picalho') or (uwl_note and auth=='Nevena K. Dicheva') or reconcile or finance_note or front_proof or uk_note or initial_note or (delft_note and auth=="Yogesh K. Dwivedi" and row["authors"].startswith("Yogesh Kumar Dwivedi;"))
 if cam_note or cure_note or qj_note:flag='Inicial, formato ou repetição na autoria de origem reconciliado com DOI e autoria no PDF e Crossref; matriz preservada.'
 if rvg_note:flag='Capa antecede texto em espanhol. Identidade confirmada pelo DOI, e-location e quatro autores bibliograficamente abreviados; matriz preservada.'
 if jcc_note:flag='Divergência tipográfica Ti/Yi no primeiro nome reconciliada com página primária e Crossref, segundo autor e paginação 72–78.'
 if ulster_note:flag='Manuscrito aceito confirmado na capa do repositório; não equivale à versão diagramada.'
 if walisongo_note:flag='Variação de diacrítico na autoria conciliada pelo DOI e três autores no PDF e Crossref.'
 if uwl_note:flag='Autoria abreviada na publicação e no Crossref, conciliada com a capa do repositório e DOI. O exemplar é identificado como resumo expandido; elegibilidade não avaliada.'
 if finance_note:flag='Nome expandido do primeiro autor no PDF e no Crossref; registro original abreviado preservado.'
 if not same and (front_proof or uk_note):flag='Variação de grafia ou transliteração da autoria reconciliada com DOI, PDF editorial e Crossref; matriz original preservada.'
 if reconcile:flag='Autoria da matriz diverge; Kacper Wrzosek confirmado pelo PDF editorial, página do editor e Crossref, com coautores concordantes; matriz de triagem preservada'
else:
 assert label=='editora' and row['doi'].lower() in x.lower(), 'sem autor original, exigir DOI no PDF editorial'
yr=str(m['published']['date-parts'][0][0])
assert yr==row['publication_year']
if rev_etj:
 flag='Crossref traz afiliação como autor e data 2025; página editorial e depósito público do autor confirmam Herbert Wanga e edição de janeiro de 2026; matriz preservada'
 yr+='|2026'

p=D/'tentativas'/(doc+'.json'); old=json.loads(p.read_text()) if p.exists() else dict(calls=[],data=None)
if old['data']:
 print('Texto já preservado',doc);raise SystemExit
old_found=[a for a in old['calls'] if source in (a['url'],a['url_final'])]
if replay:
 assert len(old_found)==1 and old_found[0]['url']==source and old_found[0]['http_status']==200 and old_found[0]['resultado']=='tentativa_sem_validacao'
else:
 assert not old_found
rights='Acesso público sem autenticação na fonte; licença de redistribuição não demonstrada; somente acervo privado'
new=dict(arquivo=doc+'.pdf',sha256=hashlib.sha256(b).hexdigest(),titulo_conferido=row['title'],doi_conferido=row['doi'],autor_conferido=auth,anos_jats=yr,licenca=rights,versao='PDF integral oferecido pelo '+label+'; vínculo com relato Crossref por identidade; edição final a verificar na fonte quando não declarada',palavras_corpo=len(x.split()),alerta=flag,pagina_autorizada=context)
if tech_note:
 new.update(licenca='CC BY-NC-ND 4.0 declarada no PDF, página editorial e Crossref; somente acervo privado',versao='PDF integral da edição publicada, páginas 18–37',alerta='Título no PDF em forma alternativa. DOI, autores, paginação, notas e conclusão conferidos.',pagina_autorizada=tech_page)
 context=tech_page
 editor_receipt={'pagina':tech_page,'sha256_html':hashlib.sha256(tech_proof.read_bytes()).hexdigest()}
if ulster_note:
 new['versao']='manuscrito aceito do autor, declarado no repositório Ulster University'
if uwl_note:
 new['versao']='versão publicada de resumo expandido, com capa do repositório UWL'
call=dict(record_id=row['record_id'],document_id=doc,url=source,url_final=source,fonte='PDF público localizado por busca dirigida: '+label,executado_utc=datetime.now(timezone.utc).isoformat(),http_status=200,resultado='recuperado_conferido',motivo='Identidade verificada por DOI e metadados Crossref, fonte direta, título e autoria no PDF. Acesso não licencia redistribuição.')
zh=D/'06_evidencias_editor_dirigido';zh.mkdir(exist_ok=True)
(zh/(doc+'.json')).write_text(json.dumps({'pagina_fonte':context,'arquivo_pdf':source,'metadados_crossref':m,**({'prova_editorial_adicional':editor_receipt} if editor_receipt else {})},ensure_ascii=False))
(D/'06_fulltext'/new['arquivo']).write_bytes(b)
if replay:
 original=old_found[0]
 call=dict(original,resultado='recuperado_conferido',motivo='Revalidação local do HTTP 200 original sem nova transferência: '+call['motivo'])
 calls=[call if a is original else a for a in old['calls']]
else:
 calls=old['calls']+[call]
temp=p.with_suffix('.dirigido.tmp');temp.write_text(json.dumps(dict(calls=calls,data=new),ensure_ascii=False));temp.replace(p)
print('PDF conferido',doc,len(b),new['sha256'])
