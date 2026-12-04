# Recuperação das rotas e alternativas abertas

## Europe PMC: rota original reconciliada

O núcleo da consulta reportou 536 ocorrências. Duas tentativas pelo cursor repetiram ID entre páginas. O ajuste operacional aumentou somente o tamanho da página para 1.000 no mesmo endpoint Europe PMC. A consulta literal, os campos, os filtros e a janela temporal permaneceram idênticos; o resultado foi recebido em uma única página, com 536 IDs distintos. O arquivo original, SHA-256, horário e estado foram conferidos. As tentativas com sobreposição foram preservadas, mas desconsideradas na contagem. O auditor aceita essa exceção apenas para o núcleo Europe PMC, quando documentada no manifesto, com uma única resposta e conciliação integral. Não se trata de nova fonte.

## Alternativas testadas, fora do fluxo formal

| Fonte/rota | Verificação | Decisão |
|---|---|---|
| [OpenAIRE Graph v4](https://graph.openaire.eu/docs/apis/graph-api-v4/quickstart/) | API pública devolveu 31 resultados na sondagem; duas páginas com três IDs diferentes em cada e nenhuma repetição. | Candidata a busca complementar, não equivalente à consulta do OpenAlex ou Europe PMC. Ganho de cobertura não medido; não incorporada. |
| OpenAIRE Search legado | Timeout na rota de busca testada. | Não necessário diante da rota Graph v4 operacional. |
| [HAL](https://api.archives-ouvertes.fr/docs/search/) | Endpoint retornou JSON válido e um resultado para a sondagem restrita. | Repositório complementar, não substitui índice temático e não autoriza incluir preprints. |
| [DBLP](https://dblp.org/faq/13501473.html) | HTTP 202, conteúdo HTML, sem exportação JSON verificada. | Não usar como rota formal com a evidência atual. |
| [Semantic Scholar](https://api.semanticscholar.org/api-docs/graph) | HTTP 429 sem chave na consulta de teste. | Não interpretado como zero nem usado no corpus. |

As [sondagens registradas](04_alternativas_exploratorias.json) não entram no PRISMA. A busca de conectores não identificou uma integração específica que substitua a recuperação bibliográfica rastreável pelas APIs públicas. Para acrescentar uma fonte no futuro, definir consulta, janela, teste de cobertura incremental, exportação integral e decisão explícita de alteração do protocolo; não apresentar um índice distinto como substituto equivalente.
