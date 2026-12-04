from pathlib import Path
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError,URLError
from urllib.parse import urlsplit
import json, sys

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def openalex_bearer(url, key_file):
    u=urlsplit(url)
    if u.scheme != "https" or u.netloc != "api.openalex.org":
        raise ValueError("Chave recusada fora da API oficial.")
    secret=Path(key_file).read_text(encoding="utf-8").strip()
    if not secret:
        raise RuntimeError("Chave ausente.")
    req=Request(url,headers={"Authorization":"Bearer "+secret,"Accept":"application/json","User-Agent":"CGCF systematic review assistance"})
    with build_opener(NoRedirect()).open(req,timeout=30) as resp:
        return resp.read()

def probe(key_file):
    try:
        body=openalex_bearer("https://api.openalex.org/rate-limit",key_file)
        parsed=json.loads(body)
        info=parsed.get("rate_limit") or {}
        return {"http":200,"active":True,"daily_remaining_usd":info.get("daily_remaining_usd"),"credits_remaining":info.get("credits_remaining"),"daily_budget_usd":info.get("daily_budget_usd"),"prepaid_balance_usd":info.get("prepaid_balance_usd")}
    except HTTPError as e:
        try: payload=json.load(e)
        except (ValueError,TypeError):payload={}
        return {"http":e.code,"active":False,"code":payload.get("code") or payload.get("error_code") or payload.get("reason"),"retry_after":e.headers.get("Retry-After")}
    except (OSError,ValueError) as e:
        return {"active":False,"error":type(e).__name__}

def verify_free_budget(key_file):
    info=probe(key_file)
    free=info.get("daily_remaining_usd")
    if not info.get("active") or info.get("daily_budget_usd")!=1 or info.get("prepaid_balance_usd")!=0 or not isinstance(free,(int,float)) or free<0.10:
        raise RuntimeError("Retomada bloqueada: cota gratuita de até US$ 1 não confirmada com saldo suficiente e sem créditos pagos.")
    return info

if __name__=="__main__":
    root=Path(__file__).resolve().parent
    keyfile=root/".credenciais"/"openalex.key"
    print(json.dumps(probe(keyfile),ensure_ascii=False))

