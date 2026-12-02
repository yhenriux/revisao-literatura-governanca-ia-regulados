"""Execute o teste de integração real com um cliente MCP stdio independente."""

import asyncio
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def testar() -> None:
    servidor = Path(__file__).with_name("servidor.py").resolve()
    params = StdioServerParameters(command=sys.executable, args=[str(servidor)])

    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            inicializacao = await sessao.initialize()
            ferramentas = [tool.name for tool in (await sessao.list_tools()).tools]
            nome = "verificar_acesso_scielo"
            if nome not in ferramentas:
                raise RuntimeError(f"{nome} ausente em tools/list.")
            resultado = await sessao.call_tool(nome, arguments={})

    saida = {
        "data_teste_utc": datetime.now(timezone.utc).isoformat(),
        "protocolo_mcp": inicializacao.protocolVersion,
        "servidor": inicializacao.serverInfo.name,
        "ferramentas": ferramentas,
        "chamada": nome,
        "isError": resultado.isError,
        "resultado": resultado.structuredContent,
    }
    if resultado.isError:
        saida["erro"] = [item.model_dump(mode="json") for item in resultado.content]
    print(json.dumps(saida, ensure_ascii=False, indent=2))
    if resultado.isError or not resultado.structuredContent:
        raise SystemExit(1)


if __name__ == "__main__":
    asyncio.run(testar())
