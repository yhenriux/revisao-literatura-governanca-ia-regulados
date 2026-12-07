"""Promote direct published files catalogued at official open repositories and publishers."""
import argparse,collections,json,re,sqlite3
from pathlib import Path
from urllib.parse import urlsplit
REPOS={
'erepo.uef.fi':r'/bitstreams/[0-9a-f-]{36}/download',
'hrcak.srce.hr':r'/file/[0-9]+',
'www.ajol.info':r'/index[.]php/[a-z0-9]+/article/download/[0-9]+/[0-9]+',
'www.banglajol.info':r'/index[.]php/[a-z0-9]+/article/download/[0-9]+/[0-9]+',
'www.canjhealthtechnol.ca':r'/index[.]php/cjht/article/download/EH[0-9]+/EH[0-9]+',
'www.ijcai.org':r'/proceedings/[0-9]{4}/[0-9]+[.]pdf',
'www.isca-archive.org':r'/[a-z0-9_-]+_[0-9]{4}/[a-z0-9_-]+[.]pdf',
'www.jair.org':r'/index[.]php/jair/article/download/[0-9]+/[0-9]+',
'www.nepjol.info':r'/index[.]php/[a-z0-9]+/article/download/[0-9]+/[0-9]+',
'www.journals.ue.poznan.pl':r'/ebr/article/download/[0-9]+/[0-9]+',
'techreg.org':r'/article/download/[0-9]+/[0-9]+',
'ubiquityproceedings.com':r'/articles/[0-9]+/files/[0-9a-f]+[.]pdf',
'econjournals.com':r'/index[.]php/ijefi/article/download/[0-9]+/[0-9]+',
'eber.uek.krakow.pl':r'/index[.]php/eber/article/view/[0-9]+/[0-9]+',
'www.ewadirect.com':r'/proceedings/chr/article/view/[0-9]+/pdf',
'www.hope.uzh.ch':r'/doca/article/download/[0-9]+/[0-9]+',
'www.deepscienceresearch.com':r'/dsr/catalog/download/[0-9]+/[0-9]+/[0-9]+',
'www.baltijapublishing.lv':r'/omp/index[.]php/bp/catalog/download/[0-9]+/[0-9]+/[0-9]+-[0-9]+',
'www.ijimai.org':r'/index[.]php/ijimai/article/download/[0-9]+/[0-9]+',
'ejurnal.seminar-id.com':r'/index[.]php/bits/article/download/[0-9]+/[0-9]+',
'www.annfammed.org':r'/content/annalsfm/[0-9]+/Supplement_[0-9]+/[0-9]+[.]full[.]pdf',

'ijisae.org':r'/index[.]php/IJISAE/article/download/[0-9]+/[0-9]+',
'journalwjarr.com':r'/sites/default/files/fulltext_pdf/WJARR-[0-9]{4}-[0-9]+[.]pdf',
'wjarr.com':r'/sites/default/files/fulltext_pdf/WJARR-[0-9]{4}-[0-9]+[.]pdf',
'journals.mriindia.com':r'/index[.]php/ijeecs/article/download/[0-9]+/[0-9]+',
'lumarpub.com':r'/iilr/article/download/[0-9.S]+/[0-9.S]+',
'proceedings.iclr.cc':r'/paper_files/paper/[0-9]{4}/file/[a-f0-9]{32}-Paper-Conference[.]pdf',
'yettiafridacenter.com':r'/tatanan/article/download/[0-9]+/[0-9]+',
'gjus.org':r'/index[.]php/gjus/article/download/[0-9]+/[0-9]+',
'houghtonstreetreview.com':r'/index[.]php/hsr/article/download/[0-9]+/[0-9]+',
'jecir.com':r'/index[.]php/jecir/article/download/[0-9]+/[0-9]+',
'londonic.uk':r'/js/index[.]php/jis/article/download/[0-9]+/[0-9]+',
'pdf.hanspub.org':r'/airr_[0-9]+[.]pdf',
'ssaapublications.com':r'/index[.]php/sjaass/article/download/[0-9]+/[0-9]+',
'vidhyayanaejournal.org':r'/index[.]php/journal/article/download/[0-9]+/[0-9]+',
'africanscientificjournal.com':r'/index[.]php/AfricanScientificJournal/article/download/[0-9]+/[0-9]+',
'ai.ageditor.ar':r'/index[.]php/ai/article/download/[0-9]+/[0-9]+',
'cisse.info':r'/journal/index[.]php/cisse/article/download/[0-9]+/[0-9]+',
'doisrpska.nub.rs':r'/index[.]php/ZJPF/article/download/[0-9]+/[0-9]+',

'aijfr.com':r'/papers/[0-9]{4}/[0-9]+/[0-9]+[.]pdf',
'ajaccm.com':r'/journal/index[.]php/ajaccm/article/download/[0-9]+/[0-9]+',
'ajaronline.com':r'/index[.]php/AJAR/article/download/[0-9]+/[0-9]+',
'ajeat.com':r'/index[.]php/ajeat/article/download/[0-9]+/[0-9]+',
'alamir.com.pk':r'/index[.]php/ojs/article/download/[0-9]+/[0-9]+',
'al-kindipublisher.com':r'/index[.]php/jcsts/article/download/[0-9]+/[0-9]+',
'archive.aessweb.com':r'/index[.]php/[0-9]+/article/download/[0-9]+/[0-9]+',
'archive.conscientiabeam.com':r'/index[.]php/[0-9]+/article/download/[0-9]+/[0-9]+',
'article.sciencepg.com':r'/pdf/j[.][a-z0-9]+[.][0-9]+[.][0-9]+',
'baltijapublishing.lv':r'/index[.]php/issue/article/download/[0-9]+/[0-9]+',
'bjihs.emnuvens.com.br':r'/bjihs/article/download/[0-9]+/[0-9]+',
'bright-journal.org':r'/Journal/index[.]php/JADS/article/download/[0-9]+/[0-9]+',
'carijournals.org':r'/journals/JTS/article/download/[0-9]+/[0-9]+',
'ijcrt.org':r'/papers/IJCRT[0-9]+[.]pdf',
'ijirt.org':r'/publishedpaper/IJIRT[0-9]+_PAPER[.]pdf',
'ijmcr.in':r'/index[.]php/ijmcr/article/download/[0-9]+/[0-9]+',
'qtanalytics.in':r'/(?:journals|publications)/index[.]php/(?:JBMIS|books)/article/download/[0-9]+/[0-9]+',
'www.cogitatiopress.com':r'/mediaandcommunication/article/download/[0-9]+/[0-9]+',
'www.jstage.jst.go.jp':r'/article/ipsjjip/[0-9]+/[0-9]+/[0-9_]+/_pdf',
'academic-publishing.org':r'/index[.]php/ejel/article/download/[0-9]+/[0-9]+',
'academica-e.unavarra.es':r'/bitstreams/[0-9a-f-]{36}/download',
'aemps.ewapub.com':r'/article/view/[0-9]+[.]pdf',
'ai.nejm.org':r'/doi/pdf/10[.]1056/[a-z0-9]+',
'aijcst.org':r'/index[.]php/aijcst/article/download/[0-9]+/[0-9]+',
'aip.vse.cz':r'/doi/10[.]18267/j[.]aip[.][0-9]+[.]pdf',
'api.eurokd.com':r'/Uploads/Article/[0-9]+/[a-z0-9.]+[.]pdf',
'apospublications.com':r'/content/[0-9]+/[0-9]{4}/[0-9]+/[0-9]+/pdf/APOS-[0-9]+-[0-9]+[.]pdf',
'archbreastcancer.com':r'/index[.]php/abc/article/download/[0-9]+/[0-9]+',
'arhivzatehnickenauke.com':r'/article/[0-9]+/pdf/download',
'bovine-ojs-tamu.tdl.org':r'/bovine/article/download/[0-9]+/[0-9]+',
'brill.com':r'/downloadpdf/journals/[a-z0-9]+/[0-9]+/[0-9]+/article-[a-z0-9_]+[.]pdf',
'jopir.in':r'/index[.]php/journals/article/download/[0-9]+/[0-9]+',
'karger.com':r'/[a-z0-9]+/article-pdf/(?:doi/10[.]1159/[0-9]+|[0-9]+/[0-9]+/[0-9]+)/[0-9]+/[0-9]+[.]pdf',
'swamivivekanandauniversitypress.com':r'/index[.]php/svup/article/download/[0-9]+/[0-9]+',
'www.emerald.com':r'/[a-z0-9]+/article-pdf/(?:doi/10[.]1108/[a-z0-9-]+|[0-9]+/[0-9]+/[0-9]+)/[0-9]+/[a-z0-9-]+[.]pdf',
'zealpress.com':r'/index[.]php/jaicde/article/download/[0-9]+/[0-9]+',
'hrmars.com':r'/papers_submitted/[0-9]+/[a-z0-9-]+[.]pdf',
'ijsrcseit.com':r'/(?:index[.]php/)?home/article/download/CSEIT[0-9]+/CSEIT[0-9]+',
'irojournals.com':r'/[a-z0-9]+/article/download/[0-9]+/[0-9]+',
'jidmis.org':r'/index[.]php/jidmis/article/download/[0-9]+/[0-9]+',
'jklst.org':r'/index[.]php/home/article/download/[0-9]+/[0-9]+',
'periodicos.newsciencepubl.com':r'/arace/article/download/[0-9]+/[0-9]+',
'southam.pub':r'/journals/article/sai[0-9]+[.]pdf',
'www.ijltemas.in':r'/submission/(?:index[.]php/)?online/article/download/[0-9]+/[0-9]+',
'www.ijsat.org':r'/papers/[0-9]{4}/[0-9]+/[0-9]+[.]pdf',
'www.irejournals.com':r'/formatedpaper/[0-9]+[.]pdf',
'www.svedbergopen.com':r'/index[.]php/ijaiml/article/download/[0-9]+/[0-9]+',
'adolescenciaesaude.com':r'/index[.]php/aes/article/download/[0-9]+/[0-9]+',
'eajournals.org':r'/[a-z0-9]+/wp-content/uploads/sites/[0-9]+/[0-9]{4}/[0-9]{2}/[a-z0-9_-]+[.]pdf',
'francis-press.com':r'/uploads/papers/[a-z0-9]+[.]pdf',
'its.iszzi.kpi.ua':r'/article/download/[0-9]+/[0-9]+',
'jeet.ieet.org':r'/index[.]php/home/article/download/[0-9]+/[0-9]+',
'jurnal.itscience.org':r'/index[.]php/[a-z0-9]+/article/download/[0-9]+/[0-9]+',
'lnep.ewapub.com':r'/article/view/[0-9]+[.]pdf',
'openaccess-api.cms-conferences.org':r'/articles/download/[0-9-]+_[0-9]+',
'petsymposium.org':r'/popets/[0-9]{4}/popets-[0-9]{4}-[0-9]+[.]pdf',
'publicationsdrdo.in':r'/index[.]php/djlit/article/download/[0-9]+/[0-9]+',
'thesai.org':r'/Downloads/Volume[0-9]+No[0-9]+/Paper_[0-9]+-[a-z0-9_-]+[.]pdf',
'www.degruyterbrill.com':r'/document/doi/10[.]1515/[a-z0-9-]+/pdf',
'publikationen.bibliothek.kit.edu':r'/[0-9]{10}/[0-9]{9}',
'ccsenet.org':r'/journal/index[.]php/[a-z0-9]+/article/download/(?:[0-9]+/){3}[0-9]+',
'editoraartemis.com.br':r'/catalogo/dowload-post/[0-9]+',
'open-publishing.org':r'/publications/index[.]php/APUB/article/download/[0-9]+/[0-9]+',
'ph01.tci-thaijo.org':r'/index[.]php/[a-z0-9]+/article/download/[0-9]+/[0-9]+',
'reference-global.com':r'/(?:2/v2/)?download/article/10[.]2478/[a-z0-9-]+[.]pdf',
'www.ceccarbusinessreview.ro':r'/public/store/documente/articole/[0-9]{4}/[0-9]{1,2}/[a-z0-9-]+[.]pdf',
'www.e3s-conferences.org':r'/articles/e3sconf/pdf/[0-9]{4}/[0-9]{1,2}/e3sconf_[a-z0-9_]+[.]pdf',
'www.ijiet.org':r'/vol[0-9]+/IJIET-V[0-9]+N[0-9]+-[0-9]+[.]pdf',
'peer.asee.org':r'/[0-9]+[.]pdf',
'nottingham-repository.worktribe.com':r'/file/[0-9]+/[0-9]+/[a-z0-9._%()-]+',
'deepscienceresearch.com':r'/(?:index[.]php/)?dsr/catalog/download/[0-9]+/[0-9]+/[0-9]+',
'iopscience.iop.org':r'/article/10[.]1088/[0-9X-]+/[0-9]+/[0-9]+/[0-9]+/pdf',
'biblio.ugent.be':r'/publication/[0-9A-Z]+/file/[0-9A-Z]+\.pdf',
'digibug.ugr.es':r'/bitstream/10481/[0-9]+/[0-9]+/[^/]+\.pdf',
'repository.isls.org':r'//?bitstream/1/[0-9]+/[0-9]+/ICLS[0-9_\-]+\.pdf',
'iris.unito.it':r'/bitstream/2318/[0-9]+/[0-9]+/[^/]+\.pdf',
'repositum.tuwien.at':r'/bitstream/20[.]500[.]12708/[0-9]+/[0-9]+/[^/]+\.pdf'}
def accepts(u):
    p=urlsplit(u); rx=REPOS.get(p.netloc)
    return bool(p.scheme=='https' and rx and not p.fragment and not p.query and re.fullmatch(rx,p.path,re.I))
def main(root):
    db=sqlite3.connect(root/'privado'/'06_operacao.sqlite',timeout=8);out=collections.Counter()
    with db:
        db.execute('BEGIN IMMEDIATE')
        rows=db.execute("""SELECT r.id,r.doc,r.url,r.host,d.payload FROM route r JOIN doc d ON d.id=r.doc
               WHERE r.state='outra_estrategia' AND r.kind='pdf_oa_indicado' AND r.version='publishedVersion'
               AND d.truth!='texto_recuperado_conferido'""").fetchall()
        for k,d,u,h,doc in rows:
            m=json.loads(doc)
            if not m['doi'] or not accepts(u) or re.search(r'jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon',m['title'],re.I):continue
            if db.execute("SELECT 1 FROM attempt WHERE doc=? AND (url=? OR (url LIKE ? AND code IN ('401','403')))",
                          (d,u,'https://'+h+'/%')).fetchone():continue
            out[h]+=db.execute("""UPDATE route SET state='pendente',allowed=1,source=source||' / fonte pública oficial'
                               WHERE id=? AND state='outra_estrategia' AND id NOT IN (SELECT route FROM lease_live)""",(k,)).rowcount
    print(json.dumps(dict(promovidas=sum(out.values()),dominios=dict(out)),ensure_ascii=False))
if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__);a.add_argument('--raiz',type=Path,default=Path(__file__).resolve().parents[1])
    main(a.parse_args().raiz)
