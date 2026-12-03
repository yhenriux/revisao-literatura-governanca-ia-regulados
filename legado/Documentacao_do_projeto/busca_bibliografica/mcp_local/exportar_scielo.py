"""Exporta ocorrências, pendências e vínculos bibliográficos a partir do cache."""

import csv
import json
import re
from collections import defaultdict
from datetime import datetime, timezone
from itertools import chain
from urllib.parse import unquote

from filtro_scielo import GOVERNANCA, TECNOLOGIA, normalizar

BASE = "SciELO Brasil via ArticleMeta"
EXECUCAO = "scielo-brasil-articlemeta-2026-12-02"
ENDPOINT = "https://articlemeta.scielo.org/api/v1/articles/"
CAMPOS = [
    "identificador_scielo", "doi", "periodico", "titulo", "idioma_publicacao",
    "data_publicacao", "data_processamento", "situacao_periodo", "metadados_insuficientes",
    "tecnologia", "governanca", "corresponde_tema",
]
CAMPOS_VINCULO = ["pid_scielo", "pmid", "doi_scielo", "doi_pubmed", "metodo"]


def doi_normalizado(valor):
    doi = re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", unquote(valor).strip(),
                 flags=re.IGNORECASE).strip().casefold()
    return doi if re.fullmatch(r"10\.\d{4,9}/\S+", doi) else ""


def chave_titulo(valor):
    return tuple(re.findall(r"\w+", normalizar(valor)))


def ler_csv(caminho):
    with caminho.open(encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        return leitor.fieldnames, [r for r in leitor if r["base"] != BASE]


def gravar_csv(caminho, campos, linhas):
    temporario = caminho.with_suffix(".csv.tmp")
    with temporario.open("w", encoding="utf-8-sig", newline="") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=campos, extrasaction="ignore")
        escritor.writeheader()
        escritor.writerows(linhas)
    temporario.replace(caminho)


def ocorrencia(item):
    return {
        "base": BASE, "execucao": EXECUCAO, "id_base": item["identificador_scielo"],
        "doi": item["doi"], "titulo": item["titulo"], "data_publicacao_fasciculo": item["data_publicacao"],
        "anos_publicacao": item["data_publicacao"][:4], "idiomas": item["idioma_publicacao"],
        "veiculo": item["periodico"], "tipos": item["tipo"],
        "url": "https://www.scielo.br/scielo.php?script=sci_arttext&pid=" + item["identificador_scielo"],
    }


def cruzar(pubmed, scielo):
    por_doi = defaultdict(list)
    por_titulo = defaultdict(list)
    chaves = set()
    for r in pubmed:
        doi = doi_normalizado(r["doi"])
        chaves.add(doi or ("PubMed", r["id_base"]))
        if doi:
            por_doi[doi].append(r)
        titulo = chave_titulo(r["titulo"])
        if titulo:
            por_titulo[titulo].append(r)
    certos, incertos = [], []
    for s in scielo:
        doi = doi_normalizado(s["doi"])
        pid = s["identificador_scielo"]
        chaves.add(doi or ("SciELO", pid))
        for p in por_doi.get(doi, []):
            certos.append(dict(zip(CAMPOS_VINCULO, (pid, p["id_base"], doi, doi, "doi_normalizado"))))
        titulo = chave_titulo(s["titulo"])
        for p in por_titulo.get(titulo, []):
            outro = doi_normalizado(p["doi"])
            ano = s["data_publicacao"][:4]
            anos = [int(a) for a in re.findall(r"\b\d{4}\b", p["anos_publicacao"])]
            if doi and doi == outro:
                continue
            if len(titulo) >= 4 and (not anos or any(abs(int(ano) - a) <= 1 for a in anos)):
                incertos.append(dict(zip(CAMPOS_VINCULO,
                                         (pid, p["id_base"], doi, outro, "titulo_normalizado_ano_compativel"))))
    return certos, incertos, len(chaves)


def publicar(banco, pasta, janelas, controle):
    caminho = pasta / "resultados_busca.csv"
    campos, base = ler_csv(caminho)
    pubmed = [r for r in base if r["base"] == "PubMed"]
    if len(pubmed) != 7464 or len({r["id_base"] for r in pubmed}) != 7464:
        raise RuntimeError("A exportação de referência deve conter os 7.464 PMIDs distintos.")
    listas = {
        estado: [json.loads(r[0]) for r in banco.execute(
            "SELECT dados FROM registros WHERE estado = ? ORDER BY pid", (estado,),
        )]
        for estado in ("correspondencia", "pendente")
    }
    scielo, pendentes = listas["correspondencia"], listas["pendente"]
    certos, incertos, unicas = cruzar(pubmed, scielo)
    cruzadas = len({r["doi_scielo"] for r in certos})
    examinados = banco.execute("SELECT COUNT(*) FROM registros").fetchone()[0]
    periodicos = banco.execute("""
        SELECT COUNT(DISTINCT json_extract(dados, '$.periodico')) FROM registros
        WHERE json_extract(dados, '$.periodico') <> ''
    """).fetchone()[0]
    progresso = {i: (f, t, p) for i, f, t, p in banco.execute("SELECT * FROM janelas")}
    listados = sum(p for _, _, p in progresso.values())
    total = banco.execute("SELECT valor FROM config WHERE chave = 'total_api'").fetchone()
    total = total[0] if total else None
    restam = [(i, f, progresso.get(i, (f, None, 0))[2]) for i, f in janelas
              if i not in progresso or progresso[i][1] != progresso[i][2]]
    fim_validado = not restam and examinados == listados == total
    estado = "completa_listagem_definida" if fim_validado else "parcial"
    retomada = (f"{restam[0][0]} a {restam[0][1]}, offset {restam[0][2]}" if restam
                else "janela final alcançada; conferir reconciliação com o total global")
    if fim_validado:
        retomada = "coleta conciliada"
    controle_item = next((item for item in scielo if item["identificador_scielo"] == controle), None)
    controle_status = "recuperado uma vez" if controle_item else "ainda sem correspondência registrada"
    agora = datetime.now(timezone.utc).isoformat()
    log = pasta / "log_busca.csv"
    campos_log, logs = ler_csv(log)
    logs.append({
        "base": BASE, "etapa": "principal", "execucao": EXECUCAO, "data_utc": agora,
        "endpoint": ENDPOINT, "campos": "título; resumo; palavras-chave",
        "consulta": f"({' OR '.join(TECNOLOGIA)}) AND ({' OR '.join(GOVERNANCA)})"
                    " | pt/en | publicação 2020-01-01 a 2026-07-31",
        "total": len(scielo), "ids_retornados": listados, "estado": estado,
        "detalhes": f"scl; total API {total}; examinados {examinados}; pendentes {len(pendentes)}; "
                    f"DOIs compartilhados {cruzadas}; únicas por DOI/ID {unicas}; retomada {retomada}",
    })
    gravar_csv(caminho, campos, chain(base, map(ocorrencia, scielo)))
    gravar_csv(log, campos_log, logs)
    gravar_csv(pasta / "scielo_brasil_correspondencias.csv", CAMPOS, scielo)
    gravar_csv(pasta / "scielo_brasil_pendencias.csv", CAMPOS, pendentes)
    gravar_csv(pasta / "scielo_pubmed_doi.csv", CAMPOS_VINCULO, certos)
    gravar_csv(pasta / "scielo_pubmed_incertas.csv", CAMPOS_VINCULO, incertos)
    linhas = [
        "# SciELO Brasil via ArticleMeta",
        "",
        f"Estado da coleta: **{estado}**. Atualização UTC: {agora}.",
        "",
        "| Medida | Contagem |", "| --- | ---: |",
        f"| Total da listagem definido pelo ArticleMeta | {total if total is not None else 'indeterminado'} |",
        f"| Identificadores efetivamente listados em páginas de metadados | {listados} |",
        f"| Registros distintos examinados | {examinados} |",
        f"| Periódicos identificados entre os registros examinados | {periodicos} |",
        f"| Correspondências à consulta | {len(scielo)} |",
        f"| Correspondências processadas após julho de 2026 | {sum(r['data_processamento'] >= '2026-08-01' for r in scielo)} |",
        f"| Pendentes de conferência | {len(pendentes)} |",
        f"| Pendentes pelo corte de julho de 2026 | {sum(r['situacao_periodo'] == 'pendente_corte_31_julho' for r in pendentes)} |",
        f"| Excluídos pelos critérios aplicados | {examinados - len(scielo) - len(pendentes)} |",
        f"| Ocorrências SciELO que coincidem com PubMed por DOI | {len({r['pid_scielo'] for r in certos})} |",
        f"| DOIs compartilhados com PubMed | {cruzadas} |",
        f"| Pares incertos SciELO–PubMed | {len(incertos)} |",
        f"| Publicações únicas provisórias após cruzamento | {unicas} |",
        "",
        f"Controle `{controle}`: {controle_status}. Retomada: {retomada}.",
        "",
        "As 7.464 ocorrências PubMed permanecem no CSV principal. A contagem de publicações "
        "únicas agrupa DOIs normalizados e usa a chave base + identificador para ocorrências "
        "sem DOI válido. Pares com título normalizado idêntico e ano compatível (±1 ou indisponível) "
        "são registrados como incertos quando o DOI não confirma o par. Os pares incertos não são fundidos.",
        "",
        "O alcance é SciELO Brasil. As demais coleções da rede ainda precisam ser consideradas "
        "para fechar a busca SciELO prevista no protocolo. Veja o [método e a retomada](mcp_local/COLETA_SCIELO_BRASIL.md).",
        "",
        "## Janelas visitadas", "",
        "| Processamento inicial | Processamento final | Próximo offset | Total API da janela |",
        "| --- | --- | ---: | ---: |",
    ]
    linhas.extend(f"| {i} | {f} | {p} | {t} |" for i, (f, t, p) in progresso.items())
    linhas.append("")
    relatorio = pasta / "RESULTADO_SCIELO_BRASIL.md"
    temporario = relatorio.with_suffix(".md.tmp")
    temporario.write_text("\n".join(linhas), encoding="utf-8")
    temporario.replace(relatorio)
    print(f"SciELO Brasil {estado}: {listados} listados, {examinados} examinados, "
          f"{len(scielo)} correspondências, {len(pendentes)} pendências. Retomada: {retomada}.")
