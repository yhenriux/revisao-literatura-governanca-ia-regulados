# Etapa 03. Estratégia final da busca

Este arquivo é o índice de execução da estratégia registrada, não um segundo protocolo. A fonte normativa é o [anexo de busca do protocolo](../02_protocolo/03_estrategia_busca.md); o OSF recebeu como referência o [commit de congelamento](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/070d1e9b4ff78c3bfbe8f13dcfcdc7653f3f3169). A [emenda A03](03_melhoria_cobertura.md) acrescenta quatro rotas após o teste de cobertura e antes da coleta formal. Preserva as oito rotas originais; a publicação no OSF tem cronologia própria.

- **Fontes:** OpenAlex, PubMed, Europe PMC e DOAJ, consultadas separadamente e sem acesso institucional. O [inventário](03_fontes_bibliograficas.csv) diferencia bases de busca, fontes auxiliares e opções não usadas.
- **Doze rotas planejadas:** oito originais e quatro complementares da emenda A03. As [consultas e parâmetros](03_strings_busca.json) reproduzem o conjunto fixado. A segunda rodada usa os mesmos blocos confirmados, não o número de registros do piloto.
- **Corte:** de 2020-01-01 a 2026-12-03, inclusive, conforme a regra de publicação do protocolo. Sem restrição de idioma na recuperação. No DOAJ, a janela é conferida na elegibilidade.
- **Citações:** uma geração retrospectiva e prospectiva, sem expansão recursiva, a partir de incluídos e revisões diretamente relacionadas. Identificar semente, direção, fonte, data e resultados; não confundir essa rota com a fila inicial das bases.
- **Execução:** só depois de verificar o protocolo, a emenda e as consultas em um commit público. Preservar consulta literal, data e hora UTC, filtros, paginação, quantidade indicada e quantidade efetivamente recuperada, hashes e procedência. Divergência ou truncamento não é resultado completo.
- **Atualização:** reexecutar rotas documentadas com uma nova data de corte, registrar a data efetiva, reconciliar duplicações e justificar desvios. Mudanças substantivas de fonte, bloco ou critério após o congelamento são emendas identificáveis, não edições silenciosas.

Ver [validação e checklist](03_validacao_buscas.md) e o [mapa PRISMA-S](03_prisma_s_checklist.csv). Testes e auditorias adicionais são exploratórios: não acrescentam estudos nem novas rotas ao protocolo.
