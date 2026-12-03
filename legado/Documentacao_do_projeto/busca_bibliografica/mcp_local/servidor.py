"""Servidor MCP local para diagnósticos de acesso às bases."""

import asyncio
from datetime import date
from html import unescape

import httpx
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel

from filtro_scielo import avaliar_metadados

ARTICLEMETA = "https://articlemeta.scielo.org/api/v1/article/"
COLECAO = "scl"

mcp = FastMCP("busca-bibliografica")


class ArtigoSciELO(BaseModel):
    colecao: str
    identificador_scielo: str
    titulo: str
    doi: str | None
    data_publicacao: str
    data_processamento: str | None
    url_fonte: str
    url_metadados: str


class LoteSciELO(BaseModel):
    metodo: str
    url_lote: str
    meta_listagem: dict
    registros: list[dict]


@mcp.tool()
async def listar_pagina_scielo(
    processamento_de: date, processamento_ate: date, limite: int = 50,
    deslocamento: int = 0, somente_identificadores: bool = False,
) -> LoteSciELO:
    """Enumera SciELO Brasil sem filtro de periódico e avalia os metadados em lote."""
    if not 1 <= limite <= 1000 or deslocamento < 0 or processamento_de > processamento_ate:
        raise ValueError("Paginação ou intervalo inválido.")
    parametros = {
        "collection": COLECAO, "from": processamento_de.isoformat(),
        "until": processamento_ate.isoformat(), "limit": str(limite),
        "offset": str(deslocamento),
    }
    endpoint = ARTICLEMETA + "identifiers/"
    if not somente_identificadores:
        endpoint = ARTICLEMETA.removesuffix("article/") + "articles/"
        parametros["body"] = "false"
    async with httpx.AsyncClient(timeout=90.0, follow_redirects=True) as cliente:
        dados, url = await ler_articlemeta(cliente, "Página SciELO Brasil", endpoint, parametros)
    registros = []
    for artigo in dados["objects"]:
        if not artigo.get("code") or artigo.get("collection") != COLECAO:
            raise RuntimeError("Página retornou identificador ausente ou de outra coleção.")
        registro = {
            "identificador_scielo": artigo["code"], "doi": artigo.get("doi") or "",
            "data_processamento": artigo.get("processing_date") or "",
        }
        if not somente_identificadores:
            fontes = (artigo.get("title") or {}).get("v100") or (artigo.get("article") or {}).get("v100") or [{}]
            registro.update(avaliar_metadados(artigo))
            registro["periodico"] = unescape(fontes[0].get("_") or "")
            registro["tipo"] = artigo.get("document_type") or ""
        registros.append(registro)
    return LoteSciELO(
        metodo="articlemeta_identificadores" if somente_identificadores else "articlemeta_lote_filtro_local",
        url_lote=url, meta_listagem=dados["meta"], registros=registros,
    )


async def ler_articlemeta(
    cliente: httpx.AsyncClient, etapa: str, url: str, params: dict[str, str]
) -> tuple[dict, str]:
    try:
        resposta = await cliente.get(url, params=params)
        resposta.raise_for_status()
    except httpx.HTTPStatusError as erro:
        raise RuntimeError(f"{etapa}: ArticleMeta retornou HTTP {erro.response.status_code}.") from erro
    except httpx.RequestError as erro:
        raise RuntimeError(f"{etapa}: falha na conexão com o ArticleMeta ({erro}).") from erro

    try:
        dados = resposta.json()
    except ValueError as erro:
        raise RuntimeError(f"{etapa}: a resposta do ArticleMeta não é JSON válido.") from erro
    if not isinstance(dados, dict):
        raise RuntimeError(f"{etapa}: formato inesperado na resposta do ArticleMeta.")
    return dados, str(resposta.url)


@mcp.tool()
async def verificar_acesso_scielo() -> ArtigoSciELO:
    """Teste a API ArticleMeta com um artigo da SciELO Brasil, fora do PRISMA."""
    async with httpx.AsyncClient(timeout=20.0, follow_redirects=True) as cliente:
        dados, _ = await ler_articlemeta(
            cliente, "Listagem de identificadores", ARTICLEMETA + "identifiers/",
            {"collection": COLECAO, "limit": "1", "from": "2024-01-02", "until": "2024-01-05"},
        )
        objetos = dados.get("objects")
        if not isinstance(objetos, list) or not objetos or not isinstance(objetos[0], dict):
            raise RuntimeError("Listagem de identificadores: nenhum registro utilizável retornado.")
        amostra = objetos[0]
        identificador = amostra.get("code")
        if not identificador or amostra.get("collection") != COLECAO:
            raise RuntimeError("Listagem de identificadores: código ou coleção inválidos.")

        artigo, url_metadados = await ler_articlemeta(
            cliente, "Recuperação do artigo", ARTICLEMETA,
            {"collection": COLECAO, "code": identificador, "format": "xylose", "body": "false"},
        )

    if artigo.get("code") != identificador or artigo.get("collection") != COLECAO:
        raise RuntimeError("Recuperação do artigo: código ou coleção diverge da listagem.")
    metadados = artigo.get("article") or {}
    idiomas = metadados.get("v40") or [{}]
    idioma_original = idiomas[0].get("_")
    titulos = [item for item in metadados.get("v12", []) if item.get("_")]
    titulo_original = next((item["_"] for item in titulos if item.get("l") == idioma_original), None)
    titulo = titulo_original or (titulos[0]["_"] if titulos else None)
    if not titulo or not artigo.get("publication_date"):
        raise RuntimeError("Recuperação do artigo: título ou data de publicação ausente.")

    doi = artigo.get("doi") or amostra.get("doi") or None
    links = (artigo.get("fulltexts") or {}).get("html") or {}
    url_fonte = links.get(idioma_original) or next((link for link in links.values() if link), None)
    return ArtigoSciELO(
        colecao=COLECAO,
        identificador_scielo=identificador,
        titulo=unescape(titulo),
        doi=doi,
        data_publicacao=artigo["publication_date"],
        data_processamento=artigo.get("processing_date") or amostra.get("processing_date") or None,
        url_fonte=url_fonte or (f"https://doi.org/{doi}" if doi else url_metadados),
        url_metadados=url_metadados,
    )


@mcp.tool()
async def buscar_tema_scielo(
    issn: str, processamento_de: date, processamento_ate: date, limite: int = 30,
    deslocamento: int = 0,
) -> LoteSciELO:
    """Percorre uma página de um periódico da SciELO Brasil e aplica a estratégia v2.2."""
    if not 1 <= limite <= 50 or deslocamento < 0 or processamento_de > processamento_ate:
        raise ValueError("Informe limite de 1 a 50, deslocamento não negativo e datas em ordem.")

    parametros = {
        "collection": COLECAO, "issn": issn, "from": processamento_de.isoformat(),
        "until": processamento_ate.isoformat(), "limit": str(limite),
        "offset": str(deslocamento),
    }
    registros = []
    vistos = set()
    async with httpx.AsyncClient(timeout=20.0, follow_redirects=True) as cliente:
        dados, url_lote = await ler_articlemeta(
            cliente, "Listagem de identificadores", ARTICLEMETA + "identifiers/", parametros,
        )
        objetos = dados.get("objects")
        if not isinstance(objetos, list):
            raise RuntimeError("Listagem sem a lista de identificadores.")
        for item in objetos:
            codigo = item.get("code")
            if not codigo or item.get("collection") != COLECAO or codigo in vistos:
                raise RuntimeError(f"Identificador ausente, duplicado ou de outra coleção: {codigo}")
            vistos.add(codigo)
            await asyncio.sleep(0.35)
            artigo, url = await ler_articlemeta(
                cliente, f"Recuperação de {codigo}", ARTICLEMETA,
                {"collection": COLECAO, "code": codigo, "format": "xylose", "body": "false"},
            )
            if artigo.get("code") != codigo or artigo.get("collection") != COLECAO:
                raise RuntimeError(f"Metadados divergentes da listagem: {codigo}")
            registros.append({
                "colecao": COLECAO, "identificador_scielo": codigo,
                "doi": artigo.get("doi") or item.get("doi"),
                "data_processamento": artigo.get("processing_date") or item.get("processing_date"),
                "url_metadados": url, **avaliar_metadados(artigo),
            })
    return LoteSciELO(
        metodo="articlemeta_filtro_local", url_lote=url_lote,
        meta_listagem=dados["meta"], registros=registros,
    )


if __name__ == "__main__":
    mcp.run(transport="stdio")
