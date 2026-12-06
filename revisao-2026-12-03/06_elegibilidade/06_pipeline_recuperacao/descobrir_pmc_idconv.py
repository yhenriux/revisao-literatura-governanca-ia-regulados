"""Add exact DOI-to-PMCID leads to the same recovery queue using the official ID Converter."""
import argparse,datetime,json,pathlib,re,sqlite3,time,urllib.parse,uuid
from recuperar import fetch,save,digest
import pmc_oai
API="https://pmc.ncbi.nlm.nih.gov/tools/idconv/api/v1/articles/"
LIMIT=100

def source_quiet(c):
    return not c.execute("SELECT 1 FROM lease_live WHERE host=? UNION ALL SELECT 1 FROM route WHERE host=? AND allowed=1 AND state IN ('pendente','aguardar') LIMIT 1",(pmc_oai.HOST,pmc_oai.HOST)).fetchone()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--raiz",type=pathlib.Path,default=pathlib.Path(__file__).resolve().parents[1])
    args=p.parse_args()
    base=args.raiz/"privado";folder=base/"06_descoberta_idconv";folder.mkdir(exist_ok=True)
    if not pmc_oai.eligible_now():return
    c=sqlite3.connect(base/"06_operacao.sqlite",timeout=10)
    seen=set()
    for f in folder.glob("*.json"):
        j=json.loads(f.read_text())
        if j["http"]==200 and j.get("response",{}).get("status")=="ok":seen.update(j["queried"])
    exact={d for d, in c.execute("select doc from route where kind in ('pmc_xml','pmc_oai_xml')")}
    records={}
    for doc,data in c.execute("select id,payload from doc where truth!='texto_recuperado_conferido' order by priority,id"):
        d=json.loads(data);doi=d["doi"].casefold()
        if doc in exact or doi in seen or not re.fullmatch(r"10\.\d{4,9}/[^\s,]+",doi):continue
        if re.search(r"jailbreak|exploit|offensive|malware|phishing|biosecurity|pathogen|weapon",d["title"],re.I):continue
        records[doi]=doc
        if len(records)==LIMIT:break
    if not records:return
    u=API+"?"+urllib.parse.urlencode(dict(ids=",".join(records),idtype="doi",format="json",tool="CGCF_scholarly_review"))
    # Source reservation exists only while the one metadata request is running;
    # respect any pre-existing service limit and do not wait behind a document worker.
    reason="conversor DOI-PMCID oficial:"+uuid.uuid4().hex[:12]
    c.execute("BEGIN IMMEDIATE")
    held=c.execute("SELECT next_at FROM host WHERE name=?",(pmc_oai.HOST,)).fetchone()
    if (held and held[0]>time.time()) or not source_quiet(c):
        c.rollback();return
    c.execute("INSERT OR REPLACE INTO host VALUES(?,?,?)",(pmc_oai.HOST,time.time()+35,reason));c.commit()
    timestamp=datetime.datetime.now(datetime.timezone.utc)
    http,n,raw,retry,elapsed=fetch(u,1_500_000,16,"application/json")
    try: data=json.loads(raw) if http==200 and raw else {}
    except ValueError:data={}
    if not isinstance(data,dict) or data.get("status")!="ok":data={}
    save(folder/(timestamp.strftime("%Y%m%dT%H%M%S%f")+".json"),
         dict(executado_utc=timestamp.isoformat(),http=http,queried=list(records),response=data,retry_after=retry,duracao_s=elapsed))
    count=0
    with c:
        c.execute("UPDATE host SET next_at=?,reason=? WHERE name=? AND reason=?",
                  (time.time()+max(retry,3600 if http in {401,403,429,503} else 1.25),str(http),pmc_oai.HOST,reason))
        for a in data.get("records",[]):
            doi=str(a.get("doi","")).casefold()
            returned=str(a.get("requested-id") or doi).casefold()
            number=str(a.get("pmcid") or "")
            if doi!=returned or doi not in records or not re.fullmatch(r"PMC\d+",number):continue
            doc=records[doi]
            url=pmc_oai.route_for(f"https://{pmc_oai.HOST}/articles/{number}/")
            if c.execute("SELECT 1 FROM attempt WHERE doc=? AND (url=? OR (url LIKE ? AND code IN ('401','403')))",
                         (doc,url,f"https://{pmc_oai.HOST}/%")).fetchone():continue
            count+=c.execute("INSERT OR IGNORE INTO route(id,doc,url,host,source,kind,version,allowed,state) VALUES(?,?,?,?,?,?,?,?,?)",
                       (digest(doc+" "+url),doc,url,pmc_oai.HOST,"PMC OAI-PMH oficial; conversão oficial DOI-PMCID",pmc_oai.KIND,
                        "a confirmar em JATS",1,"pendente")).rowcount
    print(json.dumps(dict(http=http,dois=len(records),rotas_novas=count,segundos=round(elapsed,2))),flush=True)
if __name__=="__main__":main()
