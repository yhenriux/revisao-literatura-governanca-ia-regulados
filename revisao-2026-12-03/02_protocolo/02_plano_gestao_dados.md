# Plano de gestão de dados — Etapa 02

## D1. Fonte canônica, acesso e retenção

O GitHub público contém protocolo, versões, scripts, dicionário, sumários e metadados com redistribuição permitida. Usar armazenamento institucional controlado para exports licenciados, textos integrais, fichas/trechos restritos, identidade de revisores e correspondências. Não transferir conteúdo restrito para serviço externo não autorizado. Segredos permanecem fora de commits e logs. O legado continua em sua árvore histórica, somente leitura; novos dados não são preenchidos em planilhas antigas.

A coordenação confirma responsáveis, permissões mínimas, locais principal e backup e política institucional de retenção antes da execução. Proposta de guarda: pelo menos cinco anos após publicação se a política institucional/licença permitir; a política aplicável prevalece. Executar backup após cada marco e restauração de teste antes de congelar o corpus. Dados brutos são imutáveis; cada transformação gera artefato e manifesto novos, e pode ser repetida a partir do insumo permitido.

## D2. Esquema mínimo versionado

| Tabela canônica | Chave e campos obrigatórios |
|---|---|
| `buscas` | query_id, fonte, plataforma/coleção, string literal, filtros, execução UTC/fuso, janela, paginação, acesso, retorno, cap, arquivo e SHA-256. |
| `ocorrencias` | occurrence_id, query_id, position/source_id, metadados brutos, hash e referência ao export. |
| `relatos` e `dedup_links` | report_id, DOI/PMID/outros, chaves; occurrence_id → report_id, regra automática/manual, decisão, data e versão do script. |
| `estudos` e `study_reports` | study_id, report_id, relação entre versões, identidade do estudo, desenho, setor, estágio, relatório principal e justificativa. |
| `triagem` | screening_id, report_id, etapa, reviewer_id, decisão, código, justificativa, data; decisões pré-consenso separadas da decisão adjudicada. |
| `textos` e `integridade` | report_id, tentativas/datas, versão, licença, localizador controlado, hash, idioma, status de correção/retração e fonte. |
| `extracao`, `qualidade` e `codificacao` | study_id/report_id, excerpt_id/localizador, context_id, outcome_id, variáveis do formulário, instrumento/versão, código/tema/RQ e responsável. |
| `sintese` e `mudancas` | claim_id, evidências associadas, tipo de inferência e confiança; change_id, versão anterior/nova, justificativa, escopo, impacto, aprovação e data. |

Armazenar CSV UTF-8 com vírgula, aspas duplas, cabeçalho e valores ausentes explícitos; JSON preserva retorno bruto quando permitido. Identificadores são persistentes, não são números de linha e não devem codificar nomes de pessoas. Guardar versão dos scripts, dependências, configuração e registro de comandos sem tokens.

## D3. Validações antes de publicar um marco

1. Chaves únicas; vínculos sem órfãos; toda ocorrência tem procedência; toda decisão final identifica uma etapa e um responsável humano.
2. Relatos não obtidos não estão no conjunto avaliado em texto completo; exclusões de texto integral têm um motivo principal; somas saem do conjunto de linhas, com testes e denominadores explícitos.
3. Cada registro de extração aponta para a versão do relato e cada afirmação para evidência ou para seu rótulo de hipótese. Afirmações de duas rotas que usam o mesmo estudo não inflacionam a contagem.
4. Manifesto público com arquivos redistribuíveis, checksums, data, licença aplicável e instrução de acesso ao material não reenviável. Não assinar autorização pela instituição ou pelo titular se ela não existir.
5. Uma pessoa que não gerou a rodada deve poder, com acesso permitido, reproduzir importação, agrupamentos, contagens e tabelas. Na ausência de verificador independente, registrar a limitação e o teste técnico efetivamente realizado.
