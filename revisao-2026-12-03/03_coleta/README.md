# Coleta e preparação da triagem

A estratégia vive no [anexo do protocolo](../02_protocolo/03_estrategia_busca.md). As oito rotas de base reutilizam os parâmetros registrados na calibração. Os scripts exigem Python 3.10+ e somente a biblioteca padrão.

## Teste e execução

- Testes locais: python -m unittest -v test_coleta.py
- Amostra técnica isolada: python coletar.py piloto --pages 2 --out /caminho/privado/piloto
- Coleta formal: python coletar.py formal --out /caminho/privado/busca. Requer confirmação pública, aprovada e ativa do registro OSF zv3ar. Na ausência dessas três condições o programa interrompe antes de consultar as bases.
- Fila: python preparar_fila.py --in /caminho/privado/busca --out /caminho/privado/fila. O script recusa rotas faltantes ou parciais e resultados exploratórios. A opção --somente-teste é exclusiva para exercitar a preparação sobre uma amostra.

Cada rota guarda os retornos originais, suas URLs sem credenciais, hashes e um manifesto com total informado e efetivamente recuperado. IDs repetidos dentro de uma rota, alteração do total no meio da coleta, respostas inválidas e exportação truncada são erros, não totais reconciliados. Se uma consulta do PubMed ou OpenAlex ultrapassar 10.000 registros, a execução trava para particionamento documentado, em vez de aceitar um recorte. Manter dados brutos e resumos cuja redistribuição não esteja autorizada fora do GitHub público.

A fila une registros por DOI ou PMID somente quando os identificadores não entram em conflito. As ocorrências e suas origens permanecem rastreáveis. Títulos iguais ou conflitos de identidade geram pares para conferência, não exclusões. Campos de triagem, leitura integral e sugestão começam vazios. A fila de bases não é o PRISMA final: a busca por citações precisa ser executada e vinculada separadamente, e só o pesquisador decide elegibilidade.

Ver [verificação técnica](QA_etapa_03.md) para o escopo e os limites do ensaio de integração.
