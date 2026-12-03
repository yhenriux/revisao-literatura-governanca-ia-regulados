"""Coleta retomável dos metadados da SciELO Brasil pelo servidor MCP stdio."""

import argparse
import asyncio
import json
import sqlite3
import sys
from datetime import date, timedelta
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from exportar_scielo import publicar

PASTA = Path(__file__).resolve().parent
CACHE = PASTA / ".cache_scielo"
FIM = "2026-12-02"
INICIO = "1500-01-01"
CONTROLE = "S1678-69712024000600706"

# Janelas disjuntas. A primeira inclui o dia de processamento conhecido do controle.
JANELAS = [("2024-12-09", "2024-12-09"), ("2026-08-01", FIM),
           ("2024-12-10", "2024-12-31"), ("2024-01-01", "2024-12-08"),
           ("2026-01-01", "2026-07-31")]
JANELAS += [(f"{ano}-01-01", f"{ano}-12-31") for ano in range(2025, 1997, -1) if ano != 2024]
JANELAS.append((INICIO, "1997-12-31"))


def abrir_cache():
    CACHE.mkdir(exist_ok=True)
    banco = sqlite3.connect(CACHE / "scl_2026-12-02.sqlite3")
    banco.executescript("""
        CREATE TABLE IF NOT EXISTS janelas (
            inicio TEXT PRIMARY KEY, fim TEXT NOT NULL, total INTEGER NOT NULL,
            proximo INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS registros (
            pid TEXT PRIMARY KEY, janela TEXT NOT NULL, estado TEXT NOT NULL, dados TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS config (chave TEXT PRIMARY KEY, valor INTEGER NOT NULL);
    """)
    return banco


async def pedir_pagina(sessao, inicio, fim, limite, offset=0, somente_ids=False):
    await asyncio.sleep(0.45)
    resultado = await sessao.call_tool(
        "listar_pagina_scielo",
        arguments={
            "processamento_de": inicio, "processamento_ate": fim,
            "limite": limite, "deslocamento": offset, "somente_identificadores": somente_ids,
        },
        read_timeout_seconds=timedelta(minutes=4),
    )
    if resultado.isError or not resultado.structuredContent:
        raise RuntimeError(str(resultado.content)[:700])
    resposta = resultado.structuredContent
    meta = resposta["meta_listagem"]
    filtro = meta["filter"]
    esperado = {"collection": "scl", "processing_date": {"$gte": inicio, "$lte": fim}}
    if filtro != esperado or meta["offset"] != offset:
        raise RuntimeError(f"Paginação divergente: {meta}")
    return meta, resposta["registros"]


def classificar(item):
    periodo = item["situacao_periodo"]
    if item["corresponde_consulta"]:
        return "correspondencia"
    if periodo == "pendente_corte_31_julho":
        return "pendente"
    if periodo == "fora" or (item["idioma_publicacao"] and not item["idioma_pt_en"]):
        return "excluido"
    faltas = set(item["metadados_insuficientes"].split("|"))
    campos_faltantes = faltas & {"titulo", "resumo", "palavras_chave"}
    if item["corresponde_tema"] or campos_faltantes:
        return "pendente"
    return "excluido"


async def coletar(banco, paginas, limite):
    params = StdioServerParameters(command=sys.executable, args=[str(PASTA / "servidor.py")])
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            if "listar_pagina_scielo" not in {t.name for t in (await sessao.list_tools()).tools}:
                raise RuntimeError("Ferramenta de coleta ausente.")
            meta, _ = await pedir_pagina(sessao, INICIO, FIM, 1, somente_ids=True)
            with banco:
                banco.execute("INSERT OR REPLACE INTO config VALUES ('total_api', ?)", (meta["total"],))
            feitas = 0
            for inicio, fim in JANELAS:
                anterior = banco.execute(
                    "SELECT total, proximo FROM janelas WHERE inicio = ?", (inicio,),
                ).fetchone()
                if anterior and anterior[0] == anterior[1]:
                    continue
                meta, _ = await pedir_pagina(sessao, inicio, fim, 1, somente_ids=True)
                total = meta["total"]
                if anterior and anterior[0] != total:
                    raise RuntimeError(f"Total mudou na janela {inicio}–{fim}; requer reconciliação.")
                offset = anterior[1] if anterior else 0
                with banco:
                    banco.execute("INSERT OR IGNORE INTO janelas VALUES (?, ?, ?, ?)",
                                  (inicio, fim, total, offset))
                while offset < total:
                    tamanho = limite
                    for tentativa in range(3):
                        try:
                            meta, registros = await pedir_pagina(sessao, inicio, fim, tamanho, offset)
                            break
                        except RuntimeError as erro:
                            if tentativa == 2:
                                raise
                            print(f"Nova tentativa em {inicio}/{offset}: {erro}", file=sys.stderr)
                            await asyncio.sleep(5 * (tentativa + 1))
                            tamanho = max(1, tamanho // 2)
                    if meta["total"] != total or len(registros) != min(meta["limit"], total - offset):
                        raise RuntimeError(f"Página inconsistente em {inicio}–{fim}, offset {offset}.")
                    if not registros:
                        raise RuntimeError(f"Página vazia antes do total em {inicio}/{offset}.")
                    if any(not inicio <= r["data_processamento"] <= fim for r in registros):
                        raise RuntimeError(f"Registro fora da janela de processamento em {inicio}/{offset}.")
                    valores = [
                        (r["identificador_scielo"], inicio, classificar(r), json.dumps(r, ensure_ascii=False))
                        for r in registros
                    ]
                    try:
                        with banco:
                            banco.executemany("INSERT INTO registros VALUES (?, ?, ?, ?)", valores)
                            banco.execute("UPDATE janelas SET proximo = ? WHERE inicio = ?",
                                          (offset + len(registros), inicio))
                    except sqlite3.IntegrityError as erro:
                        raise RuntimeError(f"PID duplicado em {inicio}/{offset}; página não avançada.") from erro
                    offset += len(registros)
                    feitas += 1
                    print(f"{inicio} a {fim}: {offset}/{total}", file=sys.stderr, flush=True)
                    if paginas and feitas >= paginas:
                        return
            meta, _ = await pedir_pagina(sessao, INICIO, FIM, 1, somente_ids=True)
            with banco:
                banco.execute("UPDATE config SET valor = ? WHERE chave = 'total_api'", (meta["total"],))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--paginas", type=int, default=0, help="Máximo nesta execução. Zero percorre tudo.")
    parser.add_argument("--limite", type=int, choices=range(1, 101), default=50)
    parser.add_argument("--somente-exportar", action="store_true")
    args = parser.parse_args()
    if args.paginas < 0:
        parser.error("--paginas deve ser zero ou positivo")
    ordenadas = sorted((date.fromisoformat(i), date.fromisoformat(f)) for i, f in JANELAS)
    assert ordenadas[0][0].isoformat() == INICIO and ordenadas[-1][1].isoformat() == FIM
    assert all(a[1] + timedelta(days=1) == b[0] for a, b in zip(ordenadas, ordenadas[1:]))
    banco = abrir_cache()
    try:
        if not args.somente_exportar:
            asyncio.run(coletar(banco, args.paginas, args.limite))
    finally:
        publicar(banco, PASTA.parent, JANELAS, CONTROLE)
        banco.close()


if __name__ == "__main__":
    main()
