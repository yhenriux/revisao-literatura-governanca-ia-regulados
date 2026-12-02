"""Servidor MCP local para diagnósticos de acesso às bases."""

from html import unescape

import httpx
from mcp.server.fastmcp import FastMCP
from pydantic import BaseModel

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


if __name__ == "__main__":
    mcp.run(transport="stdio")
