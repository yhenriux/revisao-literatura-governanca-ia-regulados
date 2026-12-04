# Auditoria da Etapa 04: identificação nas bases

**Aceite parcial: 20 requisitos verificados no escopo das bases, cinco parciais e quatro pendentes.** Não libera a triagem. O [checklist](04_checklist.csv) distingue a evidência de preparação da evidência da execução.

## Evidências observadas

- 12 consultas reconciliadas com os resultados informados pelas fontes, 79 requisições e 79 arquivos originais conferidos por SHA-256. Os 7.209 IDs de ocorrência são únicos e apontam para uma consulta, fonte, data, arquivo íntegro e registro canônico. A auditoria passou a validar a expressão, filtros e paginação também após a primeira página. Um teste de alteração deliberada da segunda URL foi rejeitado mesmo com os bytes originais intactos.
- O tipo de publicação de 594 ocorrências do Europe PMC estava na lista `pubTypeList` do retorno original, mas não chegava à base. A normalização agora lê esse campo sem reescrever os arquivos brutos; a nova execução preencheu os 594 valores. O registro canônico também passou a sinalizar alertas das ocorrências associadas, não apenas da ocorrência usada como referência.
- [Contagens recalculadas](04_prisma_contagens_preliminares.json) sobre os mesmos dados brutos e um recorte de 35 DOIs com resposta na auditoria: 7.209 ocorrências = 1.644 remoções por duplicação + 5.565 relatos provisoriamente únicos. Há 1.168 pares para conferência e 513 ocorrências sem DOI. Os números diferem do primeiro subtotal pela ampliação da evidência DOI, não por mudança da busca ou pelo preenchimento do tipo documental. Resolver um DOI não equivale a confirmar toda correspondência de título ou a incluir um artigo.
- Os dez entregáveis existem como saídas preliminares ou código; os dados e comprovantes brutos não foram publicados. O [fluxo inicial](04_prisma_inicial.mmd) não atribui zero ao ramo de citações pendente nem antecipa decisões de seleção.

## Condições para fechamento

1. Consultar os demais DOIs e documentar divergências, ausência e respostas inconclusivas sem converter alertas em exclusão.
2. Adjudicar os pares sinalizados e distinguir ocorrências repetidas do mesmo relato de publicações distintas do mesmo estudo.
3. Executar e integrar citações retrospectivas e prospectivas a partir de sementes verificadas, com proveniência por semente e direção.
4. Reprocessar os dados das duas origens, validar todas as saídas e fechar a reconciliação antes da triagem.
