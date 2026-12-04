# Etapa 04. Identificação, recuperação e deduplicação

**Objetivo:** recuperar todas as ocorrências das 12 rotas e das buscas complementares previstas, preservar os originais e vincular cada número à base. Correspondência de relato: PRISMA 2020, itens 6, 7, 8, 16a e 27, e PRISMA-S. Consultar [checklist](04_checklist.csv), [critérios de aceite](04_criterios_aceite.json), [modelo de dados](04_modelagem_dados.md) e [relatório de reconciliação](04_relatorio_reconciliacao.md).

## Fluxo reproduzível

1. Fixar o protocolo, a emenda A03, a decisão A04-01 e as 12 consultas no mesmo commit público antes da primeira busca formal. Conferir o SHA no coletor. Informar posteriormente ao OSF a data real de início e o estágio da pesquisa. Não chamar aprovação posterior de aprovação prévia.
2. Executar a partir da raiz datada: python 03_coleta/coletar.py formal --protocolo-commit SHA_COMPLETO --out PASTA_PRIVADA_COLETA. Todas as rotas ficam documentadas; retenha a execução incompleta para recuperar falhas sem perder proveniência.
3. Resolver DOI: python 04_identificacao/04_scripts/verificar_dois.py --entrada PASTA_PRIVADA_COLETA --saida PASTA_PRIVADA_DOI. A resolução não prova que o DOI pertence ao relato; a auditoria confronta títulos e gera alertas. Um DOI ausente ou inconclusivo não equivale à exclusão.
4. Reconciliar: python 04_identificacao/04_scripts/reconciliar.py --entrada PASTA_PRIVADA_COLETA --saida PASTA_PRIVADA_AUDITORIA --doi-auditoria PASTA_PRIVADA_DOI/doi_verificados.json. O programa recusa arquivo bruto alterado, identificador sem origem ou consulta que não corresponde à configuração. Conflitos e similaridades vão para conferência.
5. Registrar decisões de identidade em um CSV com occurrence_id, candidate_occurrence_id, status, reason, actor, evidence. Status possíveis: mesmo_registro, relatos_mesmo_estudo, distintos. Reexecutar o relatório em nova pasta com --decisoes. Não usar essa regra para tomar decisões de elegibilidade.
6. Com sementes verificadas, executar python 04_identificacao/04_scripts/coletar_citacoes.py --sementes SEMENTES.csv --saida PASTA_PRIVADA_CITACOES --protocolo-commit SHA_COMPLETO. O arquivo registra record_id, openalex_id, verificacao e criterio. Integre com --citacoes na auditoria; enquanto a rota não foi executada, o total de citações fica indeterminado, não zero.
7. Executar QA: na pasta 04_scripts, python -m unittest -v test_etapa04.py. Nenhuma amostra ou massa sintética entra no fluxo formal.

## Entregáveis e acesso

O código é público em [04_scripts](04_scripts/). Os resultados da busca são gerados em pasta privada. A saída inclui 04_raw_search_results/, 04_auditoria_buscas.csv, 04_requisicoes.csv (uma linha por requisição), 04_registros_identificados.csv, 04_duplicatas.csv, 04_registros_unicos.csv, 04_inconsistencias_metadados.csv, 04_manifesto_sha256.json, 04_prisma_contagens.json, 04_prisma_inicial.mmd e 04_relatorio_reconciliacao.md. Publicar somente método, contagens verificadas e metadados redistribuíveis. Não publicar em GitHub aberto os retornos integrais ou resumos sem licença de redistribuição.

**Critério de encerramento:** cada ocorrência aponta para a consulta, data, base, ID original e hash; toda fusão tem justificativa; toda rota planejada tem desfecho; os números recontam a partir dos arquivos. As caixas de triagem e inclusão permanecem nulas nesta etapa. Relatos distintos de um mesmo estudo permanecem distintos no nível bibliográfico.
