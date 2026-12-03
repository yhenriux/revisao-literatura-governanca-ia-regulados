# Estratégia de busca e auditoria da seleção

Pergunta: quais mecanismos governam a interação de sistemas conversacionais baseados em LLM em ambientes regulados? Publicações de 01/01/2020 a 31/07/2026, em português ou inglês. Na leitura, admitir transferência quando o estudo identifica o risco e uma ação concreta aplicável à interação. Exemplo: controlar o envio de dados identificáveis de pacientes no prompt de um chatbot. Uma citação de ChatGPT desacompanhada de vínculo entre mecanismo e uso conversacional permite somente contextualização.

## Piloto reproduzível

Entrada: [992 registros da triagem](../v2.1/triagem_assistida/TRIAGEM_ASSISTIDA_DOS_REGISTROS_V2.1.csv). Concatenar titulo, espaço e resumo, converter em minúsculas e testar presença literal de qualquer termo por bloco. Operador OR dentro do bloco e AND entre blocos. A contagem é de linhas nesse arquivo antes de aplicar período, idioma e elegibilidade. A amostra já havia sido selecionada, portanto estes totais medem o comportamento dos termos nessa amostra.

- Tecnologia: large language model | generative ai | generative artificial intelligence | conversational agent | chatbot | chatgpt | llm | modelo de linguagem | ia generativa
- Governança inicial: governance | audit | oversight | accountability | contestability | guardrail | privacy | governança | supervisão | privacidade
- Termos acrescentados: ethical | ethic | safety | data protection | risk management | compliance | segurança | proteção de dados | ética
- Setor: health | clinical | financ | bank | insurance | legal | public service | education | saúde | educação

| Variante | Sem setor obrigatório | Com setor obrigatório |
| --- | ---: | ---: |
| Inicial | 259 | 180 |
| Ampliada | 329 | 223 |

Escolha para tradução às bases: tecnologia AND governança ampliada. Aplicar escopo setorial na seleção. O artigo de Yu et al. passou a ser recuperado após ampliação. Os 106 registros que desaparecem ao exigir setor precisam da avaliação de elegibilidade antes de qualquer conclusão sobre relevância. Usar termos completos, campos de título/resumo/palavras-chave e sintaxe apropriada de cada plataforma. O teste por substring (inclusive fragmentos como financ) deve ser traduzido explicitamente. Avaliar falsos positivos em piloto nativo.

## Verificação dos quatro registros

| DOI | Evidência localizada | Encaminhamento científico assistido |
| --- | --- | --- |
| 10.1093/polsoc/puaf001 | [Sumário oficial](https://academic.oup.com/policyandsociety/issue/44/1), seção Introduction, Araz Taeihagh, Governance of Generative AI, 44(1), 1–22. O artigo e a edição têm o mesmo título. | Identidade e tipo confirmados. Avaliar a contribuição analítica do texto para elegibilidade. |
| 10.1016/j.inffus.2023.101896 | [Texto integral](https://dsp.tecnalia.com/items/fbb7c080-fd59-4937-accc-aa0a31a62da4), introdução e requisitos de IA confiável. ChatGPT exemplifica o contexto tecnológico e a análise dos mecanismos é geral. | Proposta: referência contextual. Atribuição de mecanismo especificamente conversacional requer passagem adicional. |
| 10.1186/s41239-023-00408-3 | [Artigo](https://doi.org/10.1186/s41239-023-00408-3), metodologia e conclusões. Política educacional para IA generativa textual, responsabilidades, privacidade e avaliação acadêmica. | Proposta: apoio organizacional, com evidência indireta para governança da interação. |
| 10.3390/healthcare11202776 | [Artigo](https://www.mdpi.com/2227-9032/11/20/2776), seção 3.6.2. Discute o envio de informações inseridas em prompts a servidores de terceiros e proteção de dados de pacientes. | Proposta: incluir como evidência secundária para risco, privacidade e conformidade. |

## Execução nas bases e contagem

O acesso web às páginas de busca de PubMed, SciELO, ACM DL, IEEE Xplore e Scopus e à interface Web of Science não produziu exportações nativas nesta tentativa. A consulta de acesso usada nas cinco primeiras foi ("large language model" OR "generative AI" OR chatbot OR ChatGPT) AND (governance OR oversight OR audit OR accountability OR privacy). No Web of Science a interface retornou 403 antes da consulta. Totais nativos indeterminados. As URLs de tentativa estão abaixo.

- https://pubmed.ncbi.nlm.nih.gov/?term=(%22large%20language%20model%22%20OR%20%22generative%20AI%22%20OR%20chatbot%20OR%20ChatGPT)%20AND%20(governance%20OR%20oversight%20OR%20audit%20OR%20accountability%20OR%20privacy)
- https://search.scielo.org/?q=(%22large%20language%20model%22%20OR%20%22generative%20AI%22%20OR%20chatbot%20OR%20ChatGPT)%20AND%20(governance%20OR%20oversight%20OR%20audit%20OR%20accountability%20OR%20privacy)
- https://dl.acm.org/action/doSearch?AllField=(%22large%20language%20model%22%20OR%20%22generative%20AI%22%20OR%20chatbot%20OR%20ChatGPT)%20AND%20(governance%20OR%20oversight%20OR%20audit%20OR%20accountability%20OR%20privacy)
- https://ieeexplore.ieee.org/search/searchresult.jsp?queryText=(%22large%20language%20model%22%20OR%20%22generative%20AI%22%20OR%20chatbot%20OR%20ChatGPT)%20AND%20(governance%20OR%20oversight%20OR%20audit%20OR%20accountability%20OR%20privacy)
- https://www.scopus.com/results/results.uri?src=s&s=TITLE-ABS-KEY((%22large%20language%20model%22%20OR%20%22generative%20AI%22%20OR%20chatbot%20OR%20ChatGPT)%20AND%20(governance%20OR%20oversight%20OR%20audit%20OR%20accountability%20OR%20privacy))
- https://www.webofscience.com/wos/woscc/basic-search

[Auditoria dos 358 incluídos](ORIGEM_DOS_ESTUDOS_INCLUIDOS.csv): 238 IDs reaparecem entre as 1.342 ocorrências documentadas e 120 precisam de origem adicional. O cruzamento usa o cadastro e a matriz de vínculos existentes. As quatro propostas acima não alteram as decisões do autor. Não há fluxo final da busca refeita até obter as exportações e decisões correspondentes.
