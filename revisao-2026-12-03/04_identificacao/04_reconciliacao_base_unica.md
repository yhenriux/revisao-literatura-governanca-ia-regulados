# Base unificada de identificação: bases e citações

**Resultado parcial de identificação.** As consultas em bases e a rodada contextual de citações alimentam uma única base bibliográfica. A origem de cada ocorrência permanece registrada para reproduzir o fluxo. Não há contagem de triagem ou de inclusões.

| Semente contextual, verificada na publicação | Referências retrospectivas | Trabalhos citantes |
| --- | ---: | ---: |
| [Avaliação de chatbots em saúde (HAICEF)](https://ai.jmir.org/2025/1/e69006) | 33 | 57 |
| [LLMs em serviços de governo digital](https://www.mdpi.com/2079-8954/14/7/823) | 54 | 0 |
| [Ética de IA em serviços bancários](https://link.springer.com/article/10.1007/s44163-025-00432-4) | 40 | 44 |
| **Total** | **127** | **101** |

Foi executada uma geração para cada semente, nas duas direções, pela API OpenAlex, com a janela registrada no protocolo. Zero para a rota prospectiva de governo digital é resultado observado na consulta, não dado ausente nem prova de ausência de citantes fora do índice ou da janela. As revisões serviram à descoberta, não foram contadas como estudos incluídos. A busca não expande recursivamente os trabalhos que ela própria descobriu.

**Reconciliação:** 7.209 ocorrências das bases + 228 das citações = 7.437; 7.437 − 1.674 duplicações comprovadas pelas regras em uso = 5.763 relatos provisoriamente únicos. Dentre os relatos rastreados por citações, 28 também aparecem nas bases e 200 entraram somente pela busca complementar após a deduplicação disponível. O número 200 não representa inclusão nem antecipação de elegibilidade.

Foram verificados 92 arquivos originais por SHA-256 e a correspondência entre as contagens por consulta e os identificadores. Entre 1.174 pares sinalizados no recálculo, 209 têm DOIs distintos e não devem ser fundidos; 44 não têm evidência suficiente para fusão; 12 têm correspondência forte de título, autoria, ano e veículo; 909 compartilham DOI e aguardam confirmação da identidade. Descartar uma suspeita de duplicação não exclui o relato.

O primeiro enriquecimento confirmou três DOIs que faltavam por consulta bibliográfica, preservando os originais. Ter DOI declarado no índice não equivale a confirmação. O [critério A04-02](../02_protocolo/02_protocolo_rsl.md) entra antes da triagem, mas depois de executada a busca em bases. Os resultados ausentes ou inconclusivos são mantidos no histórico de identificação. A validação DOI e o acabamento da deduplicação ainda não liberam a triagem. Nenhum dado bruto foi publicado.

[Contagens verificáveis da base unificada](04_prisma_contagens_unificadas_preliminares.json) · [Fluxo inicial unificado](04_prisma_unificado_preliminar.mmd)
