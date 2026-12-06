"""Controls for fair concurrency tests. No traffic outside the available legitimate queue."""
from dataclasses import dataclass,field
from collections import Counter
from statistics import median
import time

LEVELS=(8,16,32)
def next_test_level(chosen, maximum=32):
    """Reevaluate the next feasible tier instead of waiting for all 32 sources."""
    return next((cap for cap in LEVELS if chosen and chosen<cap<=maximum),None)
def sustained_denial(attempts):
    """Three consecutive access refusals on distinct reports warrant source review."""
    last=list(attempts)[:3]
    return len(last)==3 and len({d for d,_ in last})==3 and all(str(code) in {'401','403'} for _,code in last)

@dataclass
class Scale:
    seconds:float=40
    min_trials:int=8
    trial:int=0
    started:float=field(default_factory=time.monotonic)
    samples:list=field(default_factory=list)
    results:list=field(default_factory=list)
    capped:int=0
    probes:int=0
    chosen:int|None=None
    def level(self):
        return self.chosen or LEVELS[min(self.trial,len(LEVELS)-1)]
    def observe(self,elapsed,ready_domains,ready_slots,active):
        self.probes+=1
        if ready_domains<self.level() or ready_slots+active<self.level():self.capped+=1
    def completed(self,elapsed,found,limited,service_s):
        self.samples.append((elapsed,bool(found),bool(limited),float(service_s)))
    def decide(self,now):
        span=now-self.started
        if self.chosen or span<self.seconds:return None
        a=self.samples; n=len(a); copies=sum(s[1] for s in a); limited=sum(s[2] for s in a)
        bounded=(self.capped/max(self.probes,1))>=.75
        adequate=n>=self.min_trials and not bounded and limited/max(n,1)<.25
        row=dict(teto=self.level(),segundos=round(span,1),tentativas=n,copias=copies,
          copias_hora_observadas=round(copies*3600/max(span,1),1),
          fonte_ou_fila_limitou=bounded,taxa_erros_temporarios=round(limited/max(n,1),3),
          latencia_mediana_s=round(median([x[3] for x in a]),2) if a else None,
          comparacao_suficiente=adequate)
        self.results.append(row)
        self.trial+=1;self.started=now;self.samples=[];self.capped=0;self.probes=0
        if self.trial==len(LEVELS):
            usable=[x for x in self.results if x['comparacao_suficiente']]
            # Higher ceiling needs actual evidence that it ran with sufficient diversity and improved yield.
            self.chosen=min(self.results,key=lambda x:x['teto'])['teto']
            if len(usable)>=2 and sum(x['copias'] for x in usable)>=8:
                self.chosen=max(usable,key=lambda x:(x['copias_hora_observadas'],-x['teto']))['teto']
            row['escolhido']=self.chosen;row['comparavel']=len(usable)>=2 and sum(x['copias'] for x in usable)>=8
        return row
def distribute(queue,active,cap):
    hosts={x['host'] for x in active}; docs={x['doc'] for x in active}; leases={x['id'] for x in active};out=[]
    for row in queue:
        if len(active)+len(out)>=cap:break
        if row['host'] in hosts or row['doc'] in docs or row['id'] in leases:continue
        hosts.add(row['host']);docs.add(row['doc']);leases.add(row['id']);out.append(row)
    return out
