# Busca-piloto: governança conversacional em ambientes regulados
Data da execução: 03/12/2026 UTC. Esta é uma busca exploratória, não o corpus final, e não alimenta o PRISMA formal.

| Consulta | Objetivo | Total informado pela fonte | Recuperados nesta amostra |
|---|---|---:|---:|
| OA1 | OpenAlex, LLM + sistema conversacional + governança | 2.153 | 25 |
| OA2 | OpenAlex, LLM + governança + setor | 6.133 | 25 |
| PM1 | PubMed, mesma lógica geral adaptada a título/resumo | 164 | 25 |
| CR1 | Crossref, teste de metadados de um DOI conhecido | Não se aplica | 1 |
| SS1 | Semantic Scholar, busca por palavras-chave | Desconhecido: HTTP 429 | 0 retornados; não equivale a zero ocorrências |

Os totais não são somáveis. Os 50 IDs do OpenAlex são distintos, mas há versões diferentes da mesma obra, e os resultados não foram deduplicados bibliograficamente ou triados. O total de Crossref é uma verificação de identidade, não uma busca de literatura. A consulta setorial ampla recuperou revisões gerais, capítulos e pré-prints; desdobrar por setor e conferir precisão em amostras antes da busca final. Avaliar separadamente a recuperação de sementes elegíveis, com identidade e indexação verificadas.

## Arquivos
- run_pilot.py: consultas e filtros, Python 3 sem dependências externas. Execute em um diretório novo para preservar a rodada.
- log_piloto.json: URLs, horários UTC, status, contagens e limites.
- amostra_piloto.csv: IDs recuperados e metadados mínimos. A linha CR1 é teste de DOI; em PM1 constam os PMIDs retornados.
- O log registra a rodada final e a falha 429 do Semantic Scholar. Antes dela, houve um limite em consulta ampla no OpenAlex e uma consulta de DOI malformada; a segunda rodada espaçou as consultas e corrigiu o DOI para 10.2196/69006.
- Respostas JSON brutas estão preservadas no pacote de execução, separado deste índice público. Podem ser reproduzidas com o script, sujeito a mudanças no índice das bases.

Scopus, Web of Science, IEEE Xplore e ACM DL não foram pesquisadas nesta rodada. O repositório anterior foi consultado em leitura; seus corpora e heurísticas não foram incorporados a este piloto.
