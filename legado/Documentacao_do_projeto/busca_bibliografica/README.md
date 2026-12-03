# Busca bibliográfica nas bases do protocolo v2.2

## Retomada das cinco bases pendentes

A partir do commit `e515496`, foram testados o portal legado, o ArticleMeta e o OAI-PMH da SciELO e repetidos os testes de acesso às outras quatro bases. O ArticleMeta listou identificadores da coleção brasileira por data de processamento. O OAI-PMH do PePSIC identificou apenas seu próprio repositório. A busca integrada SciELO retornou HTTP 403. A ACM DL retornou HTTP 403. O IEEE Xplore retornou HTTP 418 na interface e HTTP 403 na API. Scopus e Web of Science retornaram HTTP 401 nas APIs. A interface do Scopus retornou HTTP 403 e a do Web of Science entregou apenas o HTML inicial do aplicativo.

Nenhuma dessas tentativas produziu uma exportação bibliográfica. O [log](log_busca.csv) registra as novas respostas e conserva os totais dessas bases em branco. O CSV de ocorrências permanece com os 7.464 registros conferidos do PubMed. As [consultas completas e instruções de exportação](CONSULTAS_PARA_IMPORTACAO.md) indicam os campos, os filtros e a pasta de importação para cada base.

O protocolo e a estratégia foram consultados na revisão `2356ba7b5671de2cb9689ff9001fbf5593e298ee` de `main`, conferida no GitHub. Os registros de referência são a [tabela de origens](../v2.2/ORIGEM_DOS_ESTUDOS_INCLUIDOS.csv), o [cadastro de decisões](../v2.1/triagem_texto_completo/REGISTRO_DECISOES_CORPUS_V2.1.csv) e os logs [da rodada anterior](../v2.1/busca_de_sensibilidade/Log_de_execucao_das_consultas_v2.1.csv) e [de recuperação externa](../v2.2/LOG_BUSCA_E_RECUPERACAO_EXTERNA.md).

## Arquivos

- [resultados_busca.csv](resultados_busca.csv) contém uma linha por PMID exportado pela consulta principal no PubMed. A coluna `id_estudo_incluido` identifica reencontros no cadastro. Os resultados são registros para triagem.
- [log_busca.csv](log_busca.csv) contém os testes, a consulta principal e as sondagens de acesso. Totais em branco indicam que a plataforma não forneceu contagem bibliográfica.

Na exportação final, o ESearch informou **7.464** resultados. O EFetch retornou os mesmos **7.464 PMIDs distintos**, todos presentes no CSV. O cruzamento reencontrou **145 dos 358** estudos incluídos, todos com DOI coincidente. Os outros **213** IDs do cadastro ficaram sem vínculo nesta exportação do PubMed.

## PubMed

A consulta usou `[tiab]` em ambos os blocos. Esse campo abrange título, resumo e palavras-chave de autoria. Os filtros nativos foram `[la]` para inglês ou português e `[dp]` de 1º de janeiro de 2020 a 31 de julho de 2026, inclusive, segundo a data de publicação indexada pelo PubMed. A restrição setorial fica para a triagem. A data de fascículo exportada pode diferir da data eletrônica considerada pelo índice.

Usei truncamento para plurais de expressões e variantes como `audit*` e `ethic*`. O piloto inicial retornou aviso para “modelo de linguagem” e “modelos de linguagem”. O segundo piloto usou `[tiab:~0]` nessas duas expressões para exigir palavras adjacentes, em qualquer ordem, e eliminou o aviso. Ambos os pilotos retornaram 479 resultados na janela curta de 1 a 3 de janeiro de 2025. O DOI `10.3390/healthcare11202776` retornou o PMID 37893850 tanto na consulta isolada por identificador quanto em combinação com a estratégia principal. Os outros três DOIs testados não retornaram PMID na consulta isolada.

A busca principal usou ESearch. Na primeira tentativa de exportação, a leitura do XML retornou 7.459 de 7.464 registros porque processava apenas `PubmedArticle`. A exportação final inclui `PubmedBookArticle` e recupera os metadados por PMID com EFetch, em lotes de até 150. A conferência exige igualdade entre o total informado, a quantidade de PMIDs distintos e o conjunto de PMIDs exportados. O cruzamento prioriza DOI normalizado e usa título normalizado e ano quando a correspondência é única e os DOIs não conflitam. O script confere a identidade dos 358 IDs antes de cruzar as bases.

Fontes de sintaxe e execução: [Ajuda do PubMed](https://pubmed.ncbi.nlm.nih.gov/help/) e [documentação das E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25501/).

## Acesso às demais bases

As sondagens destas bases antecederam o piloto bibliográfico. O log registra o endpoint, a consulta enviada e o retorno disponível.

| Base | Retorno observado |
| --- | --- |
| Scopus | A Search API devolveu HTTP 401 com erro de chave. A interface pública devolveu HTTP 403. |
| Web of Science Core Collection | A Starter API devolveu HTTP 401 por ausência de chave. O endereço da interface devolveu o HTML inicial do aplicativo, sem resultados. |
| ACM Digital Library | A interface oficial de busca devolveu HTTP 403. |
| IEEE Xplore | A Metadata API devolveu HTTP 403 com “Developer Inactive”. A interface de busca devolveu HTTP 418. |
| SciELO | O portal oficial de busca devolveu HTTP 403. O endpoint ArticleMeta consultado respondeu com identificadores de coleções, sem busca textual de artigos. |

Os totais dessas cinco bases permanecem indeterminados. O controle do Chrome também foi interrompido porque a ferramenta não conseguiu determinar com segurança a URL ativa.

## Adaptações para o próximo piloto

As expressões abaixo descrevem como aplicar os blocos de tecnologia e governança, identificados como `T` e `G`. A validação nativa de cada expressão depende de acesso à busca. Aplicar inglês ou português e a janela de publicação do protocolo. Quando houver apenas filtro anual, buscar 2020 a 2026 e conferir o corte de julho nos metadados.

| Base | Estrutura proposta |
| --- | --- |
| Scopus | `TITLE-ABS-KEY((T) AND (G))`. Verificar por DOI com `DOI(...)` e medir a recuperação acrescentando a expressão principal. [Scopus Search API](https://dev.elsevier.com/documentation/SCOPUSSearchAPI.wadl) |
| Web of Science Core Collection | `(TI=(T) OR AB=(T) OR AK=(T)) AND (TI=(G) OR AB=(G) OR AK=(G))` no Query Builder. Usar `DO=` nas verificações por DOI. [Construtor de consultas](https://webofscience.zendesk.com/hc/en-us/articles/20130361503249-Advanced-Search-Query-Builder) |
| ACM Digital Library | Agrupar cada bloco com OR entre os campos disponíveis de título, resumo e palavras-chave na busca avançada. Combinar os grupos com AND e conferir os operadores na sintaxe exportada pela interface. |
| IEEE Xplore | Agrupar cada bloco com OR entre os campos de título, resumo e termos de indexação, quando disponíveis na interface. Se for necessário usar `meta_data` na API, registrar que esse campo também cobre outros metadados. [Parâmetros da API](https://developer.ieee.org/docs/read/Metadata_API_details) |
| SciELO | `subject:(T) AND subject:(G) AND (la:pt OR la:en) AND publication_year:[2020 TO 2026]`. O índice `subject` reúne título, resumo e palavras-chave. Usar `doi:` no teste de indexação. [Índices de pesquisa da SciELO](https://github.com/scieloorg/search-journals/wiki/%C3%8Dndices-de-pesquisa) |

Para o piloto SciELO, testar as seguintes expressões bilíngues. As variantes em português são extensões propostas para essa base.

```text
T = "large language model" OR "large language models" OR "generative AI" OR "generative artificial intelligence" OR "conversational agent" OR "conversational agents" OR chatbot OR chatbots OR ChatGPT OR LLM OR LLMs OR "modelo de linguagem" OR "modelos de linguagem" OR "modelo linguístico de grande escala" OR "modelos linguísticos de grande escala" OR "IA generativa" OR "inteligência artificial generativa" OR "agente conversacional" OR "agentes conversacionais" OR "assistente conversacional" OR "assistentes conversacionais" OR "robô de conversação" OR "robôs de conversação"
G = governance OR audit OR audits OR auditing OR oversight OR accountability OR contestability OR guardrail OR guardrails OR privacy OR ethics OR ethical OR safety OR "data protection" OR "risk management" OR compliance OR governança OR auditoria OR auditorias OR supervisão OR "supervisão humana" OR responsabilização OR "prestação de contas" OR contestabilidade OR privacidade OR ética OR ético OR segurança OR "proteção de dados" OR "gestão de riscos" OR "gerenciamento de riscos" OR conformidade
```
