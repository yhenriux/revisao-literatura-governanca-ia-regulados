# Modelo de dados da revisão

O modelo preserva três unidades: **ocorrência** (um retorno de uma consulta), **relato bibliográfico** (uma publicação única) e **estudo** (a unidade de evidência). Uma planilha de triagem é um modo de consultar e registrar decisões sobre relatos, não substitui os arquivos de origem. O [dicionário legível por máquina](04_modelagem_dados.json) separa a estrutura já produzida pelo coletor das relações previstas para a triagem e a síntese.

| Entidade | Chave | Vínculo e função |
|---|---|---|
| Consultas executadas | `search_id` | Uma rota literal por fonte, com corte, filtros e data efetiva de execução; as requisições identificam cada página. |
| Requisições e arquivos brutos | `raw_file` no pacote auditado | Pertencem a uma consulta; preservam URL literal sem credencial, hora UTC, bytes e SHA-256. |
| Ocorrências | `occurrence_id` | Cada linha liga uma consulta e um arquivo ao ID original da fonte e ao `record_id` canônico, quando conciliado. |
| Relatos bibliográficos | `record_id` | Uma publicação com DOI/PMID quando existentes, título, autores, ano, veículo, resumo, palavras-chave, tipo, link e estado dos metadados. Pode ter várias ocorrências. |
| Decisões de identidade | Par de `occurrence_id` e decisão registrada | Distingue duplicata, par pendente, relatos distintos do mesmo estudo e relatos sem relação. Exige justificativa e evidência quando humana. |
| Alertas de metadados | Ocorrência, campo e alerta | DOI ausente ou inconsistente, título divergente, ano, autoria ou resumo ausente. Alerta não é exclusão. |
| Seleção e recuperação | `record_id` e fase | Fases distintas: título/resumo; localização do texto; elegibilidade após leitura. Registrar decisão, responsável, data, razão principal e localizador. Campos de decisão humana começam vazios. |
| Estudos e evidências | `study_id`, vínculo `record_id + study_id` e `evidence_id` | Um estudo pode ter vários relatos e um relato pode descrever mais de um estudo. A evidência aponta para o relato, o estudo e o trecho/localizador pertinente. |

**Fila de triagem:** uma linha por relato, com ID, título, autores, ano, veículo, DOI/PMID, link, resumo, tipo, fontes e quantidade de ocorrências, alerta de metadados, indicação de texto completo e campos separados de decisão por fase. As sugestões, se usadas, podem ser registradas em colunas próprias e não preenchem a decisão do pesquisador. Se a fonte não fornece resumo, a coluna fica vazia; não inventar informação nem motivo.

**Exemplo hipotético:** um artigo que aparece em três fontes gera três ocorrências para um `record_id`; as duas duplicações têm justificativa. Se ele e outra publicação são relatos diferentes do mesmo estudo, os dois `record_id` são preservados e podem se ligar ao mesmo `study_id`. Isso evita confundir contagem de artigos com quantidade de evidências independentes.

## Aceite da identificação

1. As 12 rotas de bases precisam estar completas. Cada uma deve ter manifesto, consulta efetiva e correspondência entre os IDs do bruto e as ocorrências normalizadas. Erro, truncamento, queda de conexão ou retorno parcial não fecham uma rota.
2. As rotas complementares previstas devem ser executadas e integradas com a mesma rastreabilidade. Para as citações, usar somente sementes verificadas conforme o protocolo. Se for preciso escolher algumas sementes após conferir textos, essa verificação focal não equivale a avançar a triagem completa. Zero é aceito apenas quando a consulta foi executada e confirmou zero.
3. Todo agrupamento deve ser justificável. Pares ambíguos ficam separados até resolução; preprint e artigo revisado ou relatos complementares não são fundidos por conveniência. DOI ausente não é falha de elegibilidade.
4. As contagens de identificação recontam a partir de IDs: ocorrências = duplicações retiradas com evidência + relatos bibliográficos resultantes, antes de qualquer exclusão de conteúdo. Relatar bases e outros métodos separadamente. Não preencher caixas de fases ainda não executadas.
5. Antes de encerrar, verificar se todas as saídas previstas existem, são legíveis, consistentes entre si e reprodutíveis a partir dos originais. Não publicar material bruto restrito em GitHub público. A [lista de aceite](04_criterios_aceite.json) distingue o fechamento da Etapa 04 da primeira vista da fila.
