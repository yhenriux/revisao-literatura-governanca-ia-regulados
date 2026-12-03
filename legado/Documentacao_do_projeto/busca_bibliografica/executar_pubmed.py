"""Exporte a busca PubMed pela API oficial NCBI E-utilities."""

import csv
import json
import re
import subprocess
import time
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode
from xml.etree import ElementTree as ET

OUT = Path(__file__).resolve().parent
PROJECT = OUT.parent
BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TECH = (
    '"large language model*"', '"generative ai"', '"generative artificial intelligence"',
    '"conversational agent*"', 'chatbot*', 'chatgpt', 'llm', 'llms',
    '"modelo de linguagem"', '"modelos de linguagem"', '"ia generativa"',
)
GOV = (
    'governance', 'audit*', 'oversight', 'accountability', 'contestability',
    'guardrail*', 'privacy', 'governança', 'supervisão', 'privacidade',
    'ethic*', 'safety', '"data protection"', '"risk management"', 'compliance',
    'segurança', '"proteção de dados"', 'ética',
)
KNOWN = ("10.3390/healthcare11202776", "10.1186/s41239-023-00408-3",
         "10.1093/polsoc/puaf001", "10.1016/j.inffus.2023.101896")
LOG = []


def block(terms, adjusted):
    portuguese_phrases = {'"modelo de linguagem"', '"modelos de linguagem"'}
    return "(" + " OR ".join(
        term + ("[tiab:~0]" if adjusted and term in portuguese_phrases else "[tiab]")
        for term in terms
    ) + ")"


def query(start, end, adjusted=True):
    return (f'{block(TECH, adjusted)} AND {block(GOV, adjusted)} '
            f'AND (english[la] OR portuguese[la]) '
            f'AND ("{start}"[dp] : "{end}"[dp])')


def request(endpoint, **params):
    time.sleep(0.35)
    url = BASE + endpoint + ".fcgi?" + urlencode(dict(db="pubmed", **params))
    return subprocess.check_output([
        "curl.exe", "-L", "-fsS", "--retry", "3", "--max-time", "90", url,
    ])


def search(label, term, limit=0, stage="teste"):
    timestamp = datetime.now(timezone.utc).isoformat()
    result = json.loads(request("esearch", retmode="json", retmax=limit, term=term))
    result = result["esearchresult"]
    warning = result.get("warninglist", {})
    error = result.get("errorlist", {}) or result.get("ERROR", "")
    count = int(result["count"])
    ids = result["idlist"]
    LOG.append(dict(base="PubMed", etapa=stage, execucao=label, data_utc=timestamp,
                    endpoint=BASE + "esearch.fcgi", consulta=term,
                    campos="tiab; la; dp" + ("; aid" if "[aid]" in term else "")
                    if "[tiab]" in term else "aid",
                    total=count, ids_retornados=len(ids),
                    estado="erro" if error else "executada",
                    detalhes=json.dumps(dict(avisos=warning, erros=error,
                                             traducao=result.get("querytranslation", ""),
                                             ids_teste=ids if stage == "teste" else []),
                                        ensure_ascii=False)))
    if error:
        raise RuntimeError(error)
    print(label, count, len(ids), warning, flush=True)
    return count, ids


def normalized(value):
    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", value).casefold()))


def doi_key(value):
    return re.sub(r"^(https?://(dx\.)?doi\.org/|doi:\s*)", "", value.strip().casefold())


def node_text(node):
    return " ".join("".join(node.itertext()).split()) if node is not None else ""


def load_corpus():
    decisions_path = PROJECT / "v2.1/triagem_texto_completo/REGISTRO_DECISOES_CORPUS_V2.1.csv"
    origins_path = PROJECT / "v2.2/ORIGEM_DOS_ESTUDOS_INCLUIDOS.csv"
    with decisions_path.open(encoding="utf-8-sig", newline="") as handle:
        decisions = {row["id_estudo"]: row for row in csv.DictReader(handle)
                     if row["incluido_no_corpus"] == "sim"}
    with origins_path.open(encoding="utf-8-sig", newline="") as handle:
        origins = {row["id"] for row in csv.DictReader(handle)}
    if decisions.keys() != origins or len(origins) != 358:
        raise ValueError("O cadastro de decisões e a tabela de origens divergem.")
    by_doi, by_title = defaultdict(list), defaultdict(list)
    for row in decisions.values():
        doi = doi_key(row["doi"])
        if doi:
            by_doi[doi].append(row)
        by_title[normalized(row["titulo"]), row["ano"]].append(row)
    return by_doi, by_title


def record(item, by_doi, by_title):
    article = item.find("MedlineCitation/Article")
    is_book = item.tag == "PubmedBookArticle"
    if is_book:
        article = item.find("BookDocument")
    ids = (item.findall("PubmedData/ArticleIdList/ArticleId")
           + article.findall("ArticleIdList/ArticleId")
           + item.findall("PubmedBookData/ArticleIdList/ArticleId"))
    doi = next((doi_key(node_text(node)) for node in ids if node.get("IdType") == "doi"), "")
    pmid = article.findtext("PMID") if is_book else item.findtext("MedlineCitation/PMID")
    title = node_text(article.find("ArticleTitle"))
    published = article.find("Book/PubDate" if is_book else "Journal/JournalIssue/PubDate")
    date = " ".join(node_text(child) for child in published) if published is not None else ""
    years = set(re.findall(r"\b\d{4}\b", date))
    years.update(node_text(n) for n in article.findall("ArticleDate/Year"))
    doi_matches = by_doi.get(doi, [])
    candidates = {row["id_estudo"]: row for year in years
                  for row in by_title.get((normalized(title), year), [])}
    match, method = "", ""
    if len(doi_matches) == 1:
        match, method = doi_matches[0]["id_estudo"], "doi"
    elif not doi_matches and len(candidates) == 1:
        candidate = next(iter(candidates.values()))
        if not (doi and doi_key(candidate["doi"])):
            match, method = candidate["id_estudo"], "titulo_ano"
    return dict(base="PubMed", execucao="pubmed-principal", id_base=pmid, doi=doi,
                titulo=title, data_publicacao_fasciculo=date,
                anos_publicacao="; ".join(sorted(years)),
                idiomas="; ".join(node_text(n) for n in article.findall("Language")),
                veiculo=node_text(article.find("Book/BookTitle" if is_book else "Journal/Title")),
                autores="; ".join(
                    node_text(n.find("CollectiveName")) or
                    " ".join(filter(None, (n.findtext("ForeName"), n.findtext("LastName"))))
                    for n in article.findall("AuthorList/Author")),
                tipos="; ".join(node_text(n) for n in (
                    article.findall("PublicationTypeList/PublicationType")
                    + article.findall("PublicationType"))),
                palavras_chave="; ".join(node_text(n) for n in item.findall("MedlineCitation/KeywordList/Keyword")),
                url=f"https://pubmed.ncbi.nlm.nih.gov/{pmid}/",
                id_estudo_incluido=match, metodo_vinculo=method)


def save(name, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def main():
    by_doi, by_title = load_corpus()
    start, end = "2020/01/01", "2026/07/31"
    term = query(start, end)
    search("pubmed-sintaxe-inicial", query("2025/01/01", "2025/01/03", adjusted=False), 5)
    search("pubmed-sintaxe-ajustada", query("2025/01/01", "2025/01/03"), 5)
    for doi in KNOWN:
        identifier = f'"{doi}"[aid]'
        search("pubmed-indexacao", identifier, 5)
        search("pubmed-sensibilidade", f"{term} AND {identifier}", 5)
    total, ids = search("pubmed-principal", term, 9999, "principal")
    if len(ids) != total:
        raise RuntimeError(f"Exportação de PMIDs incompleta: {len(ids)} de {total}.")
    rows = []
    for offset in range(0, len(ids), 150):
        batch = ids[offset:offset + 150]
        xml = ET.fromstring(request("efetch", retmode="xml", id=",".join(batch)))
        rows.extend(record(item, by_doi, by_title) for item in xml)
        print("EFetch", len(rows), "/", total, flush=True)
    fetched = {row["id_base"] for row in rows}
    if len(rows) != len(fetched) or fetched != set(ids):
        raise RuntimeError("Os PMIDs da exportação divergem dos PMIDs da busca.")
    save("resultados_busca.csv", rows)
    print("Incluídos distintos reencontrados:",
          len({row["id_estudo_incluido"] for row in rows} - {""}), flush=True)


if __name__ == "__main__":
    try:
        main()
    finally:
        if LOG:
            save("log_busca.csv", LOG)
