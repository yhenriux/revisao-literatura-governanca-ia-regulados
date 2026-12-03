# Coleta ampliada na SciELO Brasil

O servidor `busca-bibliografica` expõe `listar_pagina_scielo`. O cliente `coletar_scielo.py` usa o SDK MCP com transporte stdio e grava o resultado de cada página em SQLite antes de avançar o offset. O [relatório de execução](../RESULTADO_SCIELO_BRASIL.md) informa até onde a coleta chegou.

## Escolha da fonte

A documentação do ArticleMeta recomenda `articles.json.zip` para a carga inicial. Em 02/12/2026, o endereço oficial testado via HTTP e HTTPS devolveu uma página HTML de 964 bytes, com a mensagem “Are you lost?”. O cliente oficial também implementa a listagem de metadados em lote em `/api/v1/articles/`, confirmada em uma requisição real. A coleta usa esse endpoint com `body=false` e consulta `/article/identifiers/` com limite 1 para conferir o total da coleção e de cada janela. [Documentação oficial](https://github.com/scieloorg/articles_meta/blob/master/docs/source/index.rst) · [Cliente oficial](https://github.com/scieloorg/articlemetaapi/blob/master/articlemeta/client.py) · [Implementação HTTP](https://github.com/scieloorg/articles_meta/blob/master/articlemeta/articlemeta.py)

## Cobertura e paginação

A seleção na API usa exclusivamente a coleção `scl` e janelas de processamento. As janelas cobrem de 01/01/1500 a 02/12/2026, o corte operacional desta execução, sem filtro de ISSN. O intervalo começa no limite histórico documentado da API e se estende além de julho de 2026 para abranger depósitos tardios. A primeira janela percorre todo o dia de processamento do controle, em todos os periódicos. A segunda cobre os registros processados após julho de 2026. A rotina valida a continuidade das janelas no calendário e aplica o período de inclusão de 01/01/2020 a 31/07/2026 somente à data de publicação.

O cliente confronta cada página com a coleção, a janela, o offset e o total que o servidor ecoa. Avança pelo número de objetos efetivamente recebido. A última página é aquela em que o offset acumulado alcança `meta.total` da janela. Páginas vazias ou curtas antes desse ponto, mudanças no total e PIDs repetidos interrompem a coleta antes do próximo checkpoint. A conclusão exige que todas as janelas tenham sido percorridas e que a soma dos seus offsets seja igual ao total global e ao número de PIDs distintos. A listagem é dinâmica e ordenada por data de processamento na API. A reconciliação detecta divergências de contagem e PIDs repetidos, com cobertura limitada ao que o ArticleMeta disponibilizava durante a coleta. Processamentos posteriores a 02/12/2026, registros ausentes do ArticleMeta e as demais coleções da rede ficam fora desse alcance. [Listagem de identificadores](https://github.com/scieloorg/articles_meta/blob/master/docs/source/api/article_identifiers.rst) · [Ordenação e filtros](https://github.com/scieloorg/articles_meta/blob/master/articlemeta/controller.py)

## Aplicação da estratégia e exportação

O filtro reaproveita os blocos, a busca por termos completos e a extração por campo e idioma do [piloto](PILOTO_SCIELO_BRASIL.md). Idioma original e data de publicação são avaliados separadamente da correspondência temática. Registros de 2026 com precisão de ano vão para a conferência do corte, inclusive quando o tema ainda não foi identificado. Também ficam pendentes os registros potencialmente elegíveis em que lacunas nos campos de busca, no idioma ou na data impedem decidir. Uma correspondência positiva permanece válida quando os campos disponíveis demonstram os dois blocos e o idioma e o período são confirmados.

O cache SQLite guarda PIDs, metadados bibliográficos avaliados, estado do filtro e o próximo offset por janela. O cliente usa uma chamada por vez, pausa 0,45 segundo antes de cada requisição e repete falhas com espera e página menor. O cache e o conteúdo bruto da API ficam locais. Os CSVs publicados contêm metadados bibliográficos, rótulos de campo e de idioma dos termos, pendências e vínculos. A busca principal recupera o controle pela enumeração e o PID é chave única do cache. O controle do piloto serve apenas para verificar o resultado.

## Retomada

Na raiz do projeto, com o mesmo cache local:

```powershell
& .\.venv\Scripts\python.exe -X utf8 .\Documentacao_do_projeto\busca_bibliografica\mcp_local\coletar_scielo.py
```

Use `--paginas N` para executar um número determinado de páginas ou `--somente-exportar` para gerar os CSVs e o relatório a partir dos checkpoints existentes. O cache fica em `mcp_local/.cache_scielo/scl_2026-12-02.sqlite3`. Preserve esse arquivo para continuar do próximo offset. A exportação substitui somente as linhas da execução SciELO e preserva as ocorrências do PubMed.
