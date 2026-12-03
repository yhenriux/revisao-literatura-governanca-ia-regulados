"""Tradução dos blocos temáticos da estratégia v2.2 para metadados SciELO."""

import re
import unicodedata
from datetime import date
from html import unescape

TECNOLOGIA = (
    "large language model", "generative ai", "generative artificial intelligence",
    "conversational agent", "chatbot", "chatgpt", "llm", "modelo de linguagem", "ia generativa",
)
GOVERNANCA = (
    "governance", "audit", "oversight", "accountability", "contestability", "guardrail",
    "privacy", "governança", "supervisão", "privacidade", "ethical", "ethic", "safety",
    "data protection", "risk management", "compliance", "segurança", "proteção de dados", "ética",
)


def normalizar(texto):
    return " ".join(unicodedata.normalize("NFC", unescape(texto)).casefold().split())


def localizar(campos, termos):
    return [
        f"{campo}[{idioma}]:{termo}"
        for campo, idioma, texto in campos
        for termo in termos
        if re.search(rf"(?<!\w){re.escape(termo)}(?!\w)", texto)
    ]


def verificar_periodo(publicacao):
    if re.fullmatch(r"[0-9]{4}", publicacao):
        ano = int(publicacao)
        if ano == 2026:
            return "pendente_corte_31_julho"
        return "dentro" if 2020 <= ano < 2026 else "fora"
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}", publicacao):
        publicacao += "-01"
    try:
        valor = date.fromisoformat(publicacao)
    except ValueError:
        return "data_ausente_ou_invalida"
    return "dentro" if date(2020, 1, 1) <= valor <= date(2026, 7, 31) else "fora"


def avaliar_metadados(artigo):
    dados = artigo.get("article") or {}
    idiomas = dados.get("v40") or [{}]
    idioma = normalizar(idiomas[0].get("_") or "")
    idioma_base = idioma.replace("_", "-").split("-")[0]
    idioma_valido = idioma_base in {"pt", "en", "por", "eng"}
    campos = [
        (campo, item.get("l") or "indefinido", normalizar(item[chave]))
        for campo, tag, chave in (
            ("titulo", "v12", "_"), ("resumo", "v83", "a"), ("palavras_chave", "v85", "k"),
        )
        for item in (dados.get(tag) or [])
        if item.get(chave) and normalizar(item[chave])
    ]
    presentes = {campo for campo, _, _ in campos}
    titulos = [item for item in (dados.get("v12") or []) if item.get("_")]
    originais = [item for item in titulos if item.get("l") == idioma]
    titulo = unescape((originais or titulos or [{}])[0].get("_", ""))
    tecnologia = sorted(set(localizar(campos, TECNOLOGIA)))
    governanca = sorted(set(localizar(campos, GOVERNANCA)))
    publicacao = artigo.get("publication_date") or ""
    periodo = verificar_periodo(publicacao)
    insuficientes = sorted({"titulo", "resumo", "palavras_chave"} - presentes)
    if not idioma:
        insuficientes.append("idioma")
    if periodo == "data_ausente_ou_invalida":
        insuficientes.append("data_publicacao")
    tema = bool(tecnologia and governanca)
    return {
        "titulo": titulo, "idioma_publicacao": idioma, "idioma_pt_en": idioma_valido,
        "data_publicacao": publicacao, "situacao_periodo": periodo,
        "metadados_insuficientes": "|".join(insuficientes),
        "tecnologia": "|".join(tecnologia), "governanca": "|".join(governanca),
        "corresponde_tema": tema,
        "corresponde_consulta": tema and idioma_valido and periodo == "dentro",
    }
