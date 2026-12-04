# Subtotal reconciliado da busca em bases

**Coleta em bases concluída em 04/12/2026 às 02:03:04 UTC (03/12 às 23:03:04 em Brasília).** As 12 rotas estão completas e reconciliadas com o total devolvido pela fonte. Os arquivos brutos, hashes e IDs foram verificados na auditoria local. O [protocolo público anterior ao início](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/43cfc7825456592dae265dfd4a529538d1e2987a) fixa a estratégia executada.

| Fonte | Ocorrências antes da deduplicação |
|---|---:|
| OpenAlex | 5.632 |
| Europe PMC | 594 |
| PubMed | 496 |
| DOAJ | 487 |
| **Total** | **7.209** |

A primeira reconciliação bibliográfica registrou 1.640 duplicações por regras documentadas e 5.569 relatos provisoriamente únicos, com 1.177 pares ainda sinalizados para conferência. Esses pares não equivalem a 1.177 exclusões nem a uma contagem definitiva de duplicatas. O JSON [04_prisma_contagens_preliminares.json](04_prisma_contagens_preliminares.json) explicita por rota essas medidas e usa nulo nas fases ainda não avaliadas. A auditoria DOI e a identificação por citações permanecem abertas. Nenhum desses números equivale a artigos incluídos, estudos independentes ou avanço para 200 artigos válidos. Os arquivos brutos, resumos e decisões permanecem privados.

**Atualização:** o [controle de qualidade](04_verificacao_qualidade.md) recalculou a deduplicação com evidência DOI adicional, mantendo as mesmas 7.209 ocorrências. Os números citados acima são os do primeiro subtotal.
