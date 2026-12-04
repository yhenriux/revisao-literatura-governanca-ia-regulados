# Verificação da base unificada antes da triagem

**Parecer: 24 dos 29 itens verificados; cinco não encerrados.** Os critérios de aceite 01, 02 e 03 foram comprovados no escopo desta execução. Os critérios 04 (identidade bibliográfica) e 05 (liberação do pacote final) continuam abertos. A triagem não foi iniciada.

O [verificador](04_scripts/verificar_base_unificada.py) recontou os CSVs e conferiu 18 rotas, 92 arquivos brutos por SHA-256 e os 17 campos mínimos. Os 7.437 identificadores de ocorrência são únicos e apontam para consulta, data, fonte, arquivo e registro mantido. Cada uma das 1.674 remoções por duplicação tem razão, agente, evidência e vínculo com o mesmo registro canônico; 5.763 registros provisórios permanecem. As seis rotas por citações foram verificadas contra as sementes, a direção e os resultados brutos, respeitando o recorte registrado.

| Item ainda aberto | Condição para fechamento |
|---|---|
| 14. DOI | Confirmar a correspondência bibliográfica dos DOIs e documentar os que não puderem ser recuperados, conforme A04-02. |
| 21. Pares ambíguos | Completar a adjudicação dos casos não confirmados; sem base suficiente, manter os relatos separados e justificar. |
| 22. Relatos de um estudo | Distinguir reindexação, versão e publicação complementar quando a evidência permitir, sem fundir indevidamente. |
| 24. Base única | Congelar a base final de identificação após adjudicação e conferência. A base atual é utilizável para auditoria, não uma lista de elegíveis. |
| 29. Auditoria de liberação | Reexecutar a verificação sobre o pacote final e conferir o diagrama contra as linhas. |

O [checklist](04_checklist.csv) conserva o estado da auditoria anterior e acrescenta o da base unificada. Os dez entregáveis existem como código e saídas da execução, ainda não como pacote final de triagem. Os arquivos originais e os dados bibliográficos integrais ficam em custódia privada. Os [agregados](04_prisma_contagens_unificadas_preliminares.json) e o [fluxo inicial](04_prisma_unificado_preliminar.mmd) permanecem públicos, sem números presumidos das fases seguintes.
