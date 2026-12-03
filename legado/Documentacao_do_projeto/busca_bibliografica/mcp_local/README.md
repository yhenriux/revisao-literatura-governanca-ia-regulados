# MCP busca-bibliografica no Windows

Servidor Python com transporte stdio. A ferramenta `verificar_acesso_scielo` recebe argumentos vazios e realiza um diagnóstico de acesso ao ArticleMeta. Ela solicita um identificador da coleção `scl` e recupera os metadados do mesmo artigo. O intervalo fixo de 2 a 5 de janeiro de 2024 delimita a data de processamento da amostra, independentemente da data de publicação e do idioma. O diagnóstico fica fora das contagens do PRISMA.

## Instalação e registro

Execute no PowerShell, a partir da raiz do repositório. Ambiente testado com Python 3.14.3, Codex CLI 0.169.0 e MCP Python SDK 1.30.0. O arquivo de requisitos fixa também as dependências transitivas usadas no Windows.

```powershell
python -m venv .venv
$mcpPython = (Resolve-Path .\.venv\Scripts\python.exe).Path
$mcpServidor = (Resolve-Path .\Documentacao_do_projeto\busca_bibliografica\mcp_local\servidor.py).Path
& $mcpPython -m pip install -r .\Documentacao_do_projeto\busca_bibliografica\mcp_local\requirements-windows.txt
& $mcpPython -m pip check
codex mcp add busca-bibliografica -- $mcpPython $mcpServidor
codex mcp list
```

O comando registra caminhos absolutos na configuração local do Codex. O ambiente `.venv` é ignorado pelo Git. A ferramenta consulta a API pública e dispensa credenciais. [Configuração MCP do Codex](https://learn.chatgpt.com/docs/extend/mcp?surface=cli)

## Teste com cliente MCP independente

```powershell
& .\.venv\Scripts\python.exe -X utf8 .\Documentacao_do_projeto\busca_bibliografica\mcp_local\testar_cliente.py
```

O cliente inicia o subprocesso, negocia o protocolo, lista as ferramentas e chama `verificar_acesso_scielo`. A execução exige HTTPS de saída para `articlemeta.scielo.org`. O servidor informa a etapa e o erro de conexão ou HTTP quando uma requisição falha. [Cliente oficial ArticleMeta](https://github.com/scieloorg/articlemetaapi/blob/master/articlemeta/client.py) · [SDK MCP v1](https://py.sdk.modelcontextprotocol.io/v1/)

Para abrir uma sessão do Codex com a configuração atualizada, rode este comando na raiz do repositório. Na nova sessão, `/mcp` lista as ferramentas disponíveis.

```powershell
codex --cd (Get-Location).Path
```

## Relatório do teste

Em 2 de dezembro de 2026, `pip check` confirmou as dependências, `codex mcp list` exibiu `busca-bibliografica` como habilitado e `codex mcp get busca-bibliografica` confirmou o transporte stdio. O cliente independente negociou o protocolo `2025-11-25`. A primeira chamada, em ambiente com rede restrita, alcançou a ferramenta e falhou na conexão ao listar identificadores. Com acesso de rede, as duas requisições responderam HTTP 200. Ajustei a leitura do título para o campo `article.v12`, priorizando o idioma original de `article.v40`, e repeti o teste com sucesso.

A chamada final retornou `isError: false` e o registro `S0100-15742023000100520`, DOI `10.1590/1980531410319`. O ArticleMeta informou apenas o ano de publicação, **2023**, e a data de processamento **2024-01-02**. O CSV com os 7.464 registros do PubMed foi preservado. [Resposta JSON capturada](resultado_teste.json)
