"""Validate local full-text recovery and reconcile against the immutable handoff."""
import csv, json, hashlib, re, xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path
from datetime import datetime, timezone
P=Path(__file__).resolve().parent
V=P/'privado'
def read(name):
    with (V/name).open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f,delimiter=';'))
docs=read('06_fila_documentos.csv')
attempts=read('06_auditoria_recuperacao.csv')
ag=json.loads((V/'06_agregados.json').read_text())
assert len(docs)==len({r['record_id'] for r in docs})==len({r['document_id'] for r in docs})==ag['candidatos']
bydoc={r['document_id']:r for r in docs}
docs_attempted={r['document_id'] for r in attempts}
assert len(docs_attempted)==ag['documentos_com_tentativa']
assert len(attempts)==ag['requisicoes']
assert all(bydoc[t['document_id']]['record_id']==t['record_id'] and t['url'].startswith('https://') and datetime.fromisoformat(t['executado_utc']).utcoffset() is not None for t in attempts)
accepted={t['document_id'] for t in attempts if t['resultado']=='recuperado_conferido'}
passed=[r for r in docs if r['estado_recuperacao']=='recuperado_conferido']
assert {r['document_id'] for r in passed}==accepted
assert len(passed)==ag['recuperado_conferido']
assert {p.name for p in (V/'06_fulltext').iterdir()}=={r['arquivo'] for r in passed}
for r in passed:
    f=V/'06_fulltext'/r['arquivo']; data=f.read_bytes()
    assert hashlib.sha256(data).hexdigest()==r['sha256'] and r['doi'].strip().lower()==r['doi_conferido'].strip().lower() and r['licenca'] and r['versao'], r['document_id']
    if f.suffix=='.pdf': assert data.startswith(b'%PDF-') and b'%%EOF' in data[-4096:],r['document_id']
    elif f.suffix=='.xml': assert any(e.tag.split('}')[-1]=='article' for e in ET.fromstring(data).iter()),r['document_id']
    elif f.suffix=='.html':
        h=data.lower()
        if r['versao']=='HTML editorial integral; referências conferidas; recursos externos não copiados':
            doi=r['doi'].lower().encode()
            assert re.fullmatch(br'10[.]5772/intechopen[.]\d+',doi),r['document_id']
            assert b'name="citation_doi" content="'+doi+b'"' in h and b'name="dc.identifier" content="'+doi+b'"' in h,r['document_id']
            assert b'name="dc.accessrights" content="open-access"' in h, r['document_id']
            intro=re.search(br'<h2[^>]*>\s*\d+[.]\s*introduction\s*</h2>',h)
            concl=re.search(br'<h2[^>]*>\s*\d+[.]\s*conclusions?\s*</h2>',h)
            refs=re.search(br'<div id="references" class="ref-list"',h)
            assert intro and concl and refs and intro.start()<concl.start()<refs.start() and refs.start()-intro.start()>12000,r['document_id']
            assert len(set(re.findall(br'href="#b(\d+)"',h[intro.start():refs.start()])))>=5,r['document_id']
            assert any(c['document_id']==r['document_id'] and re.fullmatch(r'https://www.intechopen.com/chapters/\d{4,10}',c['url_final']) and c['resultado']=='recuperado_conferido' for c in attempts),r['document_id']
        elif b'<article' not in h:
            # Structured publisher HTML may use headings instead of an article tag.
            assert b'content="doi:'+r['doi'].lower().encode()+b'"' in h, r['document_id']
            cues=[h.find(b'id="'+k+b'"') for k in (b'abstract',b'introduction',b'methods',b'conclusion',b'references')]
            assert min(cues)>=0 and sorted(set(cues))==cues and cues[-1]-cues[1]>12000, r['document_id']
            assert any(c['document_id']==r['document_id'] and c['fonte']=='HTML editorial dirigido' and c['resultado']=='recuperado_conferido' for c in attempts), r['document_id']
    else: raise ValueError(r['document_id'])
states=Counter(r['estado_recuperacao'] for r in docs)
assert states['recuperado_conferido']+states['tentativa_em_aberto']==len(docs_attempted)
assert sum(states.values())==4610
assert not read('06_corpus_final.csv') and not read('06_exclusoes_justificadas.csv') and not read('06_documentos_nao_recuperados.csv')
rqs=Counter((r['classificacao_pos_auditoria'],r['estado_recuperacao']) for r in docs)
res={'auditado_utc':datetime.now(timezone.utc).isoformat(),'consistencia_validada':True,'metodo':'unicidade, reconciliação por ID, recibos, identidade DOI, licença, versões registradas e hashes dos textos; não avalia elegibilidade','matriz_sha256':ag['sha256_fila_matriz'],'total_verificado':len(docs),'tentativas_verificadas':len(attempts),'textos_hash_conferido':len(passed),'situacao_por_grupo':{g:{k:v for (q,k),v in sorted(rqs.items()) if q==g} for g in sorted({g for g,_ in rqs})}}
(V/'06_qa_recuperacao.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(res,ensure_ascii=False))
