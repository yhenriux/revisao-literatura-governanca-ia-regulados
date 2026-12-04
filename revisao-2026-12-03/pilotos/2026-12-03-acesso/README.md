# Piloto de acesso, paginação e exportação de identificadores

**Execução:** 3 de dezembro de 2026, horário de Brasília. As requisições registram data e hora UTC. Foram usadas amostras de até três resultados por página. Nada deste teste integra o PRISMA formal ou constitui decisão de inclusão. Os totais expressam buscas com índices, campos e janelas não idênticos: não devem ser somados ou comparados como medida de cobertura.

| Fonte | Resultado observado | Implicação |
|---|---|---|
| [OpenAlex](https://help.openalex.org/api/searching/) | 2.102 resultados reportados; três IDs na primeira página. Próximo cursor sem chave devolveu HTTP 401. A segunda página básica devolveu três IDs diferentes. | Manter como fonte candidata principal. Testar coleta integral com paginação suportada, chave pessoal gratuita se necessária e exportação recuperável, sem depender de assinatura. |
| [PubMed](https://pubmed.ncbi.nlm.nih.gov/about/) | 122 resultados reportados; duas páginas por deslocamento, com três PMIDs distintos em cada. | Rota candidata para saúde. Alinhar a data-limite exata com as outras plataformas antes da busca. |
| [Europe PMC](https://europepmc.org/RestfulWebService) | 114 resultados reportados; duas páginas por cursor, com três IDs distintos em cada. Uma página trouxe preprint. A checagem por DOI de uma revisão secundária teve timeout, não zero resultados. | Rota complementar. Preservar a procedência dos registros e medir sobreposição com PubMed; preprint não é elegível por si. |
| [DOAJ](https://doaj.org/api/v4/docs) | 101 resultados reportados; duas páginas numeradas, com três IDs distintos em cada. | Complemento para periódicos de acesso aberto. Validar sintaxe de campos e intervalo de data. O piloto não aplicou o mesmo filtro temporal das outras rotas. |
| [SciELO](https://search.scielo.org/) | HTTP 403 tanto na consulta temática quanto na consulta de controle. | A rota automatizada testada não foi verificada. Isso não significa zero estudos ou impossibilidade de exportação por uma rota oficial. |
| [DBLP](https://dblp.org/faq/13501473.html) | HTTP 202 sem JSON utilizável para a consulta `LLMOps`. | Candidata complementar da computação, sem exportação validada no teste. O índice não substitui busca por resumo. |
| [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/) | Resolução bem-sucedida de `10.2196/69006`. | Usar para conferência bibliográfica; não equivale à recuperação temática. |

## Reprodução e próximos critérios

Com Python 3, executar `python testar_acesso.py` (grava `acesso_resultados.json`); depois `python controle_recuperacao.py > controle_resultados.json`. Os arquivos publicados contêm URLs de consulta sem credenciais, horários, totais devolvidos, status e identificadores bibliográficos de amostra. O conteúdo dos índices pode mudar.

Antes de fixar a estratégia, testar separadamente: recuperação de artigos primários candidatos em mais de um setor; indexação por DOI/ID versus recuperação pela string; variações como avaliação de segurança, escalonamento e monitoramento; e recuperação completa sem limite arbitrário. Exemplos para essa verificação, não inclusões: [observação de chatbot em uso real em Parkinson](https://pmc.ncbi.nlm.nih.gov/articles/PMC13587714/), [avaliação prospectiva simulada de segurança](https://ai.jmir.org/2026/1/e101912) e [mensageria clínica com revisão humana](https://bmjopen.bmj.com/content/16/10/e119071), este último um caso de fronteira quanto à interface conversacional. Avaliar controles de outros setores e distinguir literatura contextual não revisada por pares. Documentar o que cada fonte adiciona após a deduplicação.
