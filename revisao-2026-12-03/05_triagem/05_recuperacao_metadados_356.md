# Recuperação complementar de metadados dos 356 relatos

Consulta realizada em 05/12/2026 (horário de Brasília). O conjunto é a fila de metadados insuficientes do aceite anterior, não uma busca bibliográfica nova. A identificação de origem e as 335 exclusões aprovadas em bloco não foram alteradas.

- **356** relatos tiveram tentativas registradas.
- **8** resumos recuperados e encaminhados para nova triagem.
- **348** relatos preservados com dados ainda insuficientes. Nenhuma exclusão adicional.

Foram consultados OpenAlex, Semantic Scholar, Europe PMC, DataCite, Crossref e páginas públicas das editoras. Cada tentativa e sua resposta foram registradas, inclusive acesso negado, limite de requisições e falhas de conexão. As buscas por título foram empregadas quando o DOI não estava informado. Casos de título ausente também foram investigados por DOI declarado e pelo texto inicial do resumo quando disponível.

O resumo só foi incorporado quando era identificável como resumo e a publicação correspondia aos campos documentais. Trechos editoriais e registros de fascículo não foram tratados como resumos ou artigos válidos. Os dois DOIs declarados nos relatos sem título eram de fascículos no Crossref. Em um caso, uma página de editora traz um artigo cujo resumo coincide com parte do registro, mas seu DOI e ano divergem; o vínculo foi preservado como hipótese na matriz privada, sem substituição.

Nenhum relato foi excluído por não ter sido recuperado. Os registros com metadados recuperados aguardam retriagem; os demais ficam preservados para eventual recuperação por texto integral. Os 4.610 candidatos anteriores não são textos já procurados ou estudos incluídos. A Etapa 05 permanece aberta.

Contagens por resposta às consultas (não por relato):

```json
{
  "datacite:URLError": 4,
  "datacite:200": 13,
  "direcionada:200": 3,
  "doi_crossref_direto:200": 2,
  "editora:URLError": 95,
  "editora:429": 155,
  "editora:403": 57,
  "editora:200": 46,
  "editora:202": 2,
  "editora:410": 1,
  "europe_pmc:404": 19,
  "europe_pmc_corrigido:TimeoutError": 11,
  "europe_pmc_corrigido:200": 8,
  "openalex:200": 11,
  "semantic_scholar:429": 1,
  "semantic_scholar:200": 1,
  "semantic_scholar_reconsulta:429": 1,
  "titulo_crossref:200": 2,
  "titulo_crossref:429": 1
}
```
