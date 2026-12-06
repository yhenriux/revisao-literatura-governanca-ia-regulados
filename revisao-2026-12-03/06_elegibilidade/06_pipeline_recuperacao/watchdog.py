"""Boun­ded heartbeat supervisor. Kills a nonresponsive process group before leases are released."""
import argparse,json,os,pathlib,signal,time,datetime as dt
def active(pid):
    try:os.kill(pid,0);return True
    except ProcessLookupError:return False
def check(path,pid,now,started,ttl):
    try:
        h=json.loads(path.read_text())
        if h.get('pid')==pid:
            beat=dt.datetime.fromisoformat(h['utc'].replace('Z','+00:00')).timestamp()
            return now-max(started,beat)>ttl
    except (OSError,ValueError,TypeError,KeyError):pass
    return now-started>ttl
def log(event,**k):
    print(json.dumps(dict(evento=event,utc=dt.datetime.now(dt.timezone.utc).isoformat(),**k)),flush=True)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('pid',type=int);p.add_argument('heartbeat',type=pathlib.Path)
    p.add_argument('--ttl',type=int,default=80);p.add_argument('--grace',type=int,default=40);a=p.parse_args()
    started=time.time()
    while active(a.pid):
        if check(a.heartbeat,a.pid,time.time(),started,a.ttl):
            try:
                if os.getpgid(a.pid)!=a.pid:raise RuntimeError("refusing to signal unverified worker group")
                log('watchdog_heartbeat_vencido',pid=a.pid)
                # TERM asks Python to stop claiming and wait for all writes.
                os.kill(a.pid,signal.SIGTERM)
                until=time.monotonic()+a.grace
                while time.monotonic()<until:
                    # The parent supervisor may reap during this grace period.
                    if not active(a.pid):return
                    time.sleep(.5)
                # Remove the entire group, including validator subprocesses; no old writer may remain.
                os.killpg(a.pid,signal.SIGKILL)
                log('watchdog_grupo_encerrado',pid=a.pid)
            except ProcessLookupError:pass
            return
        time.sleep(4)
if __name__=='__main__':main()
