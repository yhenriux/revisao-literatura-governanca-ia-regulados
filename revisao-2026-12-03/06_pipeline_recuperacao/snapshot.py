"""Reconcile a stable view of committed receipts without suspending any acquisition worker."""
import argparse, csv, datetime as dt, json, pathlib, os, shutil, subprocess, time, sys, fcntl
def iso():
    return dt.datetime.now(dt.timezone.utc).isoformat()
def dump(p,x):
    p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def say(event,**x):
    print(json.dumps(dict(evento=event,utc=iso(),**x),ensure_ascii=False),flush=True)
def clone(root):
    pv=root/'privado'; pool=pv/'06_snapshots'; pool.mkdir(exist_ok=True)
    sid=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S%f')
    parent=(pool/sid); parent.mkdir(exist_ok=False); exp=parent/'etapa06_execucao'; exp.mkdir()
    for needed in ('etapa04_execucao','etapa05_execucao'):
        (parent/needed).symlink_to(root.parent/needed,target_is_directory=True)
    v=exp/'privado';v.mkdir();(v/'tentativas').mkdir();(v/'06_fulltext').mkdir();(exp/'publico').mkdir()
    for f in root.glob('*.py'):shutil.copyfile(f,exp/f.name)
    sources=['06_busca_dirigida.csv','06_comparacao_agregada.json','06_pistas_datacite.json','06_restricoes_redistribuicao.json']
    for f in sources:
        if (pv/f).is_file():shutil.copyfile(pv/f,v/f)
    for d in pv.glob('06_descoberta_*'):
        if not d.is_dir() or d.name=='06_descoberta_continua':continue
        nd=v/d.name;nd.mkdir()
        for f in d.glob('*.json'):
            try:
                raw=f.read_bytes();json.loads(raw);(nd/f.name).write_bytes(raw)
            except (FileNotFoundError,ValueError):continue
    for optional in ('06_identidade_crossref','06_evidencias_editor_dirigido'):
        nf=v/optional
        if (pv/optional).exists():
            nf.mkdir()
            for f in (pv/optional).glob('*.json'):
                try:
                    raw=f.read_bytes();json.loads(raw);(nf/f.name).write_bytes(raw)
                except (FileNotFoundError,ValueError):continue
    cut=iso()
    for f in (pv/'tentativas').glob('DOC-*.json'):
        try:
            raw=f.read_bytes();r=json.loads(raw)
            this=[c for c in r['calls'] if c['executado_utc']<=cut]
            if len(this)!=len(r['calls']):
                r['calls']=this
                if r['data'] and not any(c['resultado']=='recuperado_conferido' for c in this):r['data']=None
                raw=json.dumps(r,ensure_ascii=False).encode()
            if not this:continue
            if r['data']:
                name=r['data']['arquivo']; assert pathlib.Path(name).name==name
                src=pv/'06_fulltext'/name; dst=v/'06_fulltext'/name
                if not dst.exists():os.link(src,dst)
            (v/'tentativas'/f.name).write_bytes(raw)
        except FileNotFoundError:continue
    for sc in ['etapa06.py','auditar_recuperacao.py','avaliar_cobertura.py','publicar.py']:
        if sc=='publicar.py':
            shutil.copyfile(v/'06_cobertura_agregada.json',exp/'publico'/'06_cobertura_agregada.json')
        subprocess.run([sys.executable,sc],cwd=exp,check=True,stdout=subprocess.DEVNULL,timeout=75)
    j=json.loads((v/'06_qa_recuperacao.json').read_text()); c=json.loads((v/'06_cobertura_agregada.json').read_text())
    assert j['consistencia_validada'] and j['total_verificado']==c['fila']==4610
    # Publish one pointer only once all audit/replay checks pass.
    tmp=pv/'06_catalogo_continuo.tmp';tmp.write_text(sid);tmp.replace(pv/'06_catalogo_continuo.ready')
    data=dict(snapshot=sid,corte_utc=cut,checado_utc=j['auditado_utc'],copias=j['textos_hash_conferido'],
              tentativas=j['tentativas_verificadas'],leitura=c['situacao'].get('leitura_integral_publica_sem_copia',0),
              situacao=c['situacao'],nota='fotografia dos recibos; worker segue ativo')
    dump(pv/'06_checkpoint_continuo.tmp',data);(pv/'06_checkpoint_continuo.tmp').replace(pv/'06_checkpoint_continuo.json')
    say("snapshot_auditado",**data)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--raiz',type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1]);p.add_argument('--observe',action='store_true');p.add_argument('--intervalo',type=int,default=120)
    a=p.parse_args();r=a.raiz.resolve()
    lk=(r/'privado'/'06_snapshot.lock').open('a');fcntl.flock(lk,fcntl.LOCK_EX|fcntl.LOCK_NB)
    while True:
        try:clone(r)
        except (OSError,ValueError,subprocess.SubprocessError) as e:
            say("snapshot_pendente",classe=type(e).__name__)
            if not a.observe:raise
        if not a.observe:break
        time.sleep(max(60,a.intervalo))
if __name__=='__main__':main()
