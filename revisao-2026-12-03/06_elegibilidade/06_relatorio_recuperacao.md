# Operação de recuperação, Etapa 06

## Escopo

São 4.610 relatos únicos encaminhados para busca do texto completo. A reserva da Etapa 05 (348 para metadados e 8 para retriagem) é auditada separadamente, sem entrada automática. A busca de acesso não decide elegibilidade e não substitui a avaliação humana. O registro do protocolo no OSF não foi alterado.

## Lote persistente

O executor em `06_pipeline_recuperacao/` reimporta os recibos sem repetir URLs já processadas, prioriza registros, limita concorrência por fonte e conserva fila, estados e resultados no SQLite. Os textos integrais validados são guardados sem alteração e com SHA-256. Novas cópias de redistribuição inequívoca, após checagem separada, vão aos pacotes do GitHub.

A primeira execução conciliou os 4.610 relatos, testou 56 rotas em paralelo e validou mais 15 PDFs em 168 segundos de processamento. O teste de retomada reimportou 2.374 recibos canônicos sem duplicá-los; o banco e as matrizes individuais permanecem privados. Consultas de descoberta são contabilizadas separadamente de tentativas de obter texto. Os agregados atualizados estão em `06_operacao_pipeline.json`, `06_cobertura_agregada.json` e `06_prisma_intermediario.json`.

## Limites e continuidade

A primeira adaptação automatiza URLs públicas já catalogadas e verifica bibliografia com o Crossref. OpenAIRE e Europe PMC ampliam a descoberta; PMC, arXiv, editoras e repositórios têm estratégias complementares e limites próprios. Uma rota não executável por este primeiro adaptador não foi abandonada: permanece identificada para busca complementar. Uma recusa, timeout, versão inconclusiva ou licença desconhecida não equivale a exclusão. Nenhum documento foi dado por definitivamente não recuperado nesta rodada.

O ambiente retoma o estado nas janelas agendadas a cada 30 minutos. Isso não implica que um processo fique rodando entre janelas.
