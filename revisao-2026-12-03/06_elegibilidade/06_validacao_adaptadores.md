# Validação operacional da Etapa 06 · 6 de dezembro de 2026

A trilha de auditoria confirmou 728 cópias de 4.610 relatos encaminhados, com
277 arquivos de redistribuição autorizada. As 31 leituras públicas sem cópia
permanecem separadas. Não houve decisão de elegibilidade.

| Rota | Resultado observado no executor |
| --- | --- |
| PMC pela API OAI-PMH oficial | 17 tentativas em documentos ainda sem cópia validada: 6 textos completos em XML, 11 sem correspondência inequívoca entre DOI e PMCID. |
| Verificação auxiliar de identidade PMC | Nos 10 PMCIDs distintos das 11 ocorrências rejeitadas, a consulta auxiliar retornou DOI diferente do esperado para cada candidato consultado. Não houve substituição de DOI, nem exclusão do relato. |
| Zenodo REST | Três redirecionamentos sem metadados verificáveis; o domínio entrou em espera individual, com a fila restante preservada. |
| HTML editorial | Adaptador integrado à fila, 13 testes automatizados no conjunto e nenhuma cópia nova atribuída ao adaptador neste corte. |

Fontes: [serviço PMC OAI-PMH](https://pmc.ncbi.nlm.nih.gov/tools/oai/),
[conversor oficial de identificadores PMC](https://pmc.ncbi.nlm.nih.gov/tools/id-converter-api/),
[API oficial do Zenodo](https://developers.zenodo.org/). O corte do acervo é
13h48 UTC; verificações de diagnóstico posteriores não mudam as contagens do corte.

### Busca complementar de identificadores

Após o corte de 13h48, consultas em blocos ao conversor identificaram seis rotas
novas DOI–PMCID com correspondência exata. Quatro resultaram em XML completo
conferido no acervo; duas não retornaram documento utilizável. Apenas o
arquivo verificado entra na contagem de cópia. A auditoria das 13h52 UTC
contabiliza 732 cópias e 31 leituras sem cópia; os três campos de elegibilidade
permanecem sem decisões finais.

### Corte das 14h16 UTC

O executor registrou mais cinco XMLs pelo PMC. A busca por DOI no conversor
abrangeu mais 600 identificadores consultados. Sete tentativas de HTML
editorial devolveram redirecionamento, restrição ou HTTP 202, sem comprovar
texto integral. Três páginas editoriais canônicas identificaram documentos
como itens de suplementos de resumos; não foram contabilizadas como novos
textos integrais e a decisão de elegibilidade permanece pendente.
