# Piloto de busca temática na SciELO Brasil

Em 02/12/2026, às 03:57 UTC, o cliente Python executou `buscar_tema_scielo` no servidor `busca-bibliografica` via MCP stdio (protocolo 2025-11-25). Os números são do piloto da SciELO Brasil e ficam fora do total definitivo do PRISMA.

## Método e lote

A API ArticleMeta documenta a listagem por coleção, ISSN, intervalo de processamento e paginação, além da recuperação de metadados por PID. Como esses endpoints não oferecem consulta temática, o servidor listou os PIDs e aplicou um filtro local aos metadados Xylose de cada registro. [Listagem do ArticleMeta](https://github.com/scieloorg/articles_meta/blob/master/docs/source/api/article_identifiers.rst) · [Consulta de metadados](https://github.com/scieloorg/articles_meta/blob/master/docs/source/api/article.rst)

O lote intencional cobre a Revista de Administração Mackenzie (ISSN 1678-6971) na coleção SciELO Brasil (`scl`), com processamento entre 09 e 13/12/2024, inclusive. A janela contém o controle localizado previamente. Uma página com limite 30 e deslocamento 0 retornou os três registros informados em `meta.total`. [Listagem usada](https://articlemeta.scielo.org/api/v1/article/identifiers/?collection=scl&issn=1678-6971&from=2024-12-09&until=2024-12-13&limit=30&offset=0)

A [estratégia v2.2](../../v2.2/ESTRATEGIA_DE_BUSCA_TESTADA.md) foi aplicada como tecnologia AND governança ampliada, com OR dentro de cada bloco. O filtro busca termos completos, sem flexões automáticas, com normalização de caixa, espaços e entidades HTML. Examina título, resumo e cada palavra-chave, incluindo as traduções disponíveis, e registra o idioma original separadamente. A consulta exige idioma original português ou inglês e publicação entre 01/01/2020 e 31/07/2026. Para 2026 com precisão de ano, o corte fica pendente de conferência. O escopo setorial fica para a seleção.

## Resultado

| Medida | Registros |
| --- | ---: |
| Examinados | 3 |
| Com metadados insuficientes | 1 |
| Com correspondência nos dois blocos | 2 |
| Com correspondência temática, idioma e período confirmados | 2 |
| Com corte de 31/07/2026 pendente | 0 |

O CSV contém os três registros. A insuficiência indica ausência de ao menos um dos campos pesquisáveis, do idioma original ou de uma data de publicação válida. O registro `S1678-69712024000600707` tinha título, idioma e ano, com lacunas no resumo e nas palavras-chave. [CSV do lote](piloto_scielo_brasil.csv)

## Controle positivo

Matos et al., PID `S1678-69712024000600706`, DOI `10.1590/1678-6971/ERAMD240061`. O idioma original é inglês (`en`), com metadados também em português. O ArticleMeta informa **2024** como data da edição, com precisão de ano, e **09/12/2024** como data de processamento. A página SciELO informa **13/12/2024** como publicação na coleção. [Artigo na SciELO](https://www.scielo.br/j/ram/a/RCpShzzn5Zqh6pQSWpgbBJR/?lang=en)

- **Tecnologia** — `generative ai` no título, resumo e palavras-chave em inglês, `chatgpt` no resumo e nas palavras-chave em inglês e português e `ia generativa` nas palavras-chave em português.
- **Governança** — `ethical` no resumo em inglês e `ética` no título, resumo e palavras-chave em português.

O PID veio da listagem do lote. O cliente comparou o identificador de controle com os resultados somente após o retorno da ferramenta MCP.

## Reprodução

Execute na raiz do projeto com a instalação MCP existente.

```powershell
& .\.venv\Scripts\python.exe -X utf8 .\Documentacao_do_projeto\busca_bibliografica\mcp_local\executar_piloto_scielo.py
```
