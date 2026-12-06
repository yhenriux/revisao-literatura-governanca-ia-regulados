from datetime import date
import tempfile, unittest
from pathlib import Path
from selecionar import apply,prepare,validated,sha,write,write_json,read,DEC,APPROVAL

def row(d='DOC-x',key='10.1000/f',label='incluir',**updates):
    e={x:'' for x in DEC}
    e.update(document_id=d,doi=key,decisao=label,trilha='empirico',study_id='EST-A1',relacao='principal',
             localizador='p. 4',justificativa='Verificação documentada',rq='RQ1',contexto='contexto documentado',
             verificacao_integridade='aviso consultado em fonte identificada',responsavel='Pesquisador A',
             data_decisao=date.today().isoformat(),**{f'CI-0{i}':'p. 4 / DOI' for i in range(1,7)})
    e.update(updates);return e
class TestGate(unittest.TestCase):
    def setUp(self):
        self.q={'DOC-x':dict(doi='10.1000/f',estado='texto_verificado')}
    def test_empty_template_not_a_decision(self):
        self.assertEqual(validated(self.q,[row(label='')]),([],{}))
    def test_approval_cannot_be_made_from_no_fulltext(self):
        with self.assertRaisesRegex(ValueError,'sem texto integral'):
            validated({'DOC-x':dict(doi='10.1000/f',estado='aguardando_recuperacao')},[row()])
    def test_disallow_assistant_attribution_and_bad_identity(self):
        for r in (row(responsavel='Codex'),row(key='10.1000/else')):
            with self.assertRaises(ValueError):validated(self.q,[r])
    def test_unique_study_and_primary(self):
        q=dict(self.q,**{'DOC-y':dict(doi='10.1000/g',estado='texto_verificado')})
        a=row();b=row(d='DOC-y',key='10.1000/g',relacao='complementar')
        self.assertEqual(len(validated(q,[a,b])[1]),1)
        with self.assertRaisesRegex(ValueError,'um relato principal'):
            validated(q,[a,dict(b,relacao='principal')])
    def test_exclusion_priority(self):
        with self.assertRaisesRegex(ValueError,'hierarquia'):
            validated(self.q,[row(label='excluir',study_id='',motivo_principal='CE-05',motivos_adicionais='CE-04')])
    def test_dry_run_never_writes_inclusion(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t); write(p/'fila.csv',['document_id','doi','estado'],[dict(self.q['DOC-x'],document_id='DOC-x')])
            write_json(p/'manifesto.json',dict(corte='test',relatos=1,sha256_fila=sha(p/'fila.csv')))
            write(p/'choices.csv',DEC,[row()])
            out=p/'result'
            self.assertEqual(apply(p,p/'choices.csv',out)['modo'],'simulacao_sem_gravacao')
            self.assertFalse(out.exists())
            self.assertEqual(apply(p,p/'choices.csv',out,APPROVAL)['modo'],'exportacao_aprovada')
            self.assertEqual(len(read(out/'06_corpus_aprovado_no_corte.csv')),1)
if __name__=='__main__':unittest.main()
