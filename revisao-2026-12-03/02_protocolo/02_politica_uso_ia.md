# Política de uso de IA e automação — Etapa 02

## I1. Princípio e limites

Responsabilidade científica é humana. Yago é o único responsável por cada decisão final de inclusão ou exclusão e recebe todas as sugestões com justificativa, sem descarte automático. IA não é segunda revisora nem autora, não adjudica, não decide elegibilidade final e não substitui a leitura de texto integral, a avaliação de qualidade ou a validação de excertos. Uma sugestão automática permanece marcada como não aprovada até verificação explícita. Usos futuros obedecem às condições de acesso e redistribuição e à política institucional/editorial vigente no momento de publicar.

| Etapa | Uso permitido sob verificação | Uso vedado |
|---|---|---|
| Protocolo e busca | Apoiar redação, sinônimos e tradução de strings; executar scripts determinísticos, registrar retornos e falhas. | Inventar busca executada, base consultada, período, total ou fonte. O humano aprova strings e adaptações. |
| Deduplicação e triagem | Sugerir pares e prioridades, sem retirar do universo de avaliação humana; conservar falsos positivos e divergências. | Excluir automaticamente por score, apresentar sugestões como decisões ou gerar concordância usando o modelo. |
| Textos, extração e codificação | Apoiar correspondência DOI/título, sinalizar passagens, propor código/auxiliar tradução quando autorizada; humanos verificam fonte, página e contexto. | Fabricar excerto, resultado, DOI, tradução não validada ou código atribuído como verificado; enviar PDFs restritos a fornecedor externo não autorizado. |
| Qualidade, síntese e escrita | Apoiar formatação, checar aritmética, gerar tabelas a partir de dados aprovados; apontar incoerências e candidatos a comparação. | Adjudicar risco de viés ou CERQual, substituir avaliação humana, alterar resultados para caber no modelo, apresentar linguagem causal sem evidência. |

## I2. Registro e auditoria

Guardar data/hora, etapa, ferramenta e versão/modelo quando verificável, escopo, insumo autorizado, identificadores de entrada, configuração e prompt ou resumo compartilhável, saída candidata, método de validação, erro e correção, responsável e impacto real. Dados privados ou com credenciais ficam em log restrito ou redigido. Identificar processos puramente determinísticos separadamente. Processo histórico e novo ciclo têm logs distintos: não inferir uso ou ausência de IA em atividades antigas.

**Controles de aceitação:** validar scripts com casos de teste, guardar execução, revisar toda decisão que afeta inclusão e cada excerto citado, documentar falhas e retirar resultados sem rastreabilidade. Para ajustes de triagem, inspecionar amostra de sugestões discordantes e falsos negativos antes de usar qualquer priorização. Manter os dados de avaliação humana separados das sugestões para não confundir desempenho da ferramenta com concordância entre revisores.

**Declaração sobre o trabalho já realizado:** houve assistência de IA na organização e redação do protocolo e na identificação/checagem de fontes metodológicas. Esta etapa não fez seleção, extração ou codificação de um novo corpus. Atualizar a declaração depois do trabalho real, separando proposta de execução.
