"""Executa e exporta o lote pela ferramenta MCP, validando o controle após a busca."""

import asyncio
import csv
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

CONTROLE = "S1678-69712024000600706"
PASTA = Path(__file__).resolve().parent


async def executar():
    parametros = StdioServerParameters(command=sys.executable, args=[str(PASTA / "servidor.py")])
    argumentos = {
        "issn": "1678-6971", "processamento_de": "2024-12-09",
        "processamento_ate": "2024-12-13", "limite": 30, "deslocamento": 0,
    }
    ferramenta = "buscar_tema_scielo"
    async with stdio_client(parametros) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            inicializacao = await sessao.initialize()
            nomes = {item.name for item in (await sessao.list_tools()).tools}
            if ferramenta not in nomes:
                raise RuntimeError(f"{ferramenta} ausente em tools/list.")
            resultado = await sessao.call_tool(
                ferramenta, arguments=argumentos, read_timeout_seconds=timedelta(minutes=3),
            )
    if resultado.isError or not resultado.structuredContent:
        raise RuntimeError(str(resultado.content))

    dados = resultado.structuredContent
    registros = dados["registros"]
    if len(registros) != dados["meta_listagem"]["total"]:
        raise RuntimeError("A página retornada não cobre todo o intervalo definido para o piloto.")
    controle = next((item for item in registros if item["identificador_scielo"] == CONTROLE), None)
    if not controle or not controle["corresponde_consulta"]:
        raise RuntimeError("O lote não recuperou o controle positivo pela consulta.")

    with (PASTA / "piloto_scielo_brasil.csv").open("w", newline="", encoding="utf-8-sig") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=list(registros[0]))
        escritor.writeheader()
        escritor.writerows(registros)

    resumo = {
        "execucao_utc": datetime.now(timezone.utc).isoformat(),
        "protocolo_mcp": inicializacao.protocolVersion,
        "servidor": inicializacao.serverInfo.name,
        "ferramenta": ferramenta,
        "metodo": dados["metodo"],
        "url_lote": dados["url_lote"],
        "meta_listagem": dados["meta_listagem"],
        "examinados": len(registros),
        "metadados_insuficientes": sum(bool(item["metadados_insuficientes"]) for item in registros),
        "corresponde_tema": sum(item["corresponde_tema"] for item in registros),
        "corresponde_consulta": sum(item["corresponde_consulta"] for item in registros),
        "pendentes_corte": sum(item["situacao_periodo"] == "pendente_corte_31_julho" for item in registros),
        "controle": controle,
    }
    print(json.dumps(resumo, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(executar())
