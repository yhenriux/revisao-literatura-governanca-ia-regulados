# Coleta e preparação da triagem

A estratégia vive no [anexo do protocolo](../02_protocolo/03_estrategia_busca.md). O plano preserva oito rotas de base e acrescenta quatro rotas testadas, conforme a [emenda A03](03_melhoria_cobertura.md). Os scripts exigem Python 3.10+ e somente a biblioteca padrão.

## Teste e execução

- Testes locais: python -m unittest -v test_coleta.py
- Amostra técnica isolada: python coletar.py piloto --pages 2 --out /caminho/privado/piloto
- Coleta formal: python coletar.py formal --out /caminho/privado/busca. Requer o registro público e ativo OSF zv3ar e comprovação pública da emenda A03 com o SHA-256 do JSON de consultas. Sem isso, a busca para antes de consultar as bases. Não criar o comprovante com base em mera aprovação do registro inicial.
- Fila: python preparar_fila.py --in /caminho/privado/busca --out /caminho/privado/fila. O script recusa rotas faltantes ou parciais e resultados exploratórios. A opção --somente-teste é exclusiva para exercitar a preparação sobre uma amostra.

Cada rota guarda os retornos originais, suas URLs sem credenciais, hashes e um manifesto com total informado e efetivamente recuperado. IDs repetidos dentro de uma rota, alteração do total no meio da coleta, respostas inválidas e exportação truncada são erros, não totais reconciliados. Se uma consulta do PubMed ou OpenAlex ultrapassar 10.000 registros, a execução trava para particionamento documentado, em vez de aceitar um recorte. Manter dados brutos e resumos cuja redistribuição não esteja autorizada fora do GitHub público.

A fila une registros por DOI ou PMID somente quando os identificadores não entram em conflito. As ocorrências e suas origens permanecem rastreáveis. Títulos iguais ou conflitos de identidade geram pares para conferência, não exclusões. Campos de triagem, leitura integral e sugestão começam vazios. A fila de bases não é o PRISMA final: a busca por citações precisa ser executada e vinculada separadamente, e só o pesquisador decide elegibilidade.

Ver [verificação técnica](QA_etapa_03.md) para o escopo e os limites do ensaio de integração.

## Entregáveis da Etapa 03: construção e validação da busca

| Artefato | Uso |
|---|---|
| [Dicionário de termos](03_dicionario_termos.csv) | Blocos, variações e descritores controlados |
| [Fontes bibliográficas](03_fontes_bibliograficas.csv) | Bases, interfaces e limitações |
| [Consultas literais](03_strings_busca.json) | Oito rotas, campos, limites e paginação |
| [Referências de teste](03_estudos_referencia.csv) | Controles de recuperação e casos de fronteira |
| [Resultados do piloto](03_resultados_piloto.csv) | Requisições exploratórias e retornos observados |
| [Validação das buscas](03_validacao_buscas.md) | Evidência, lacunas conhecidas e checklist dos 31 itens |
| [PRISMA-S](03_prisma_s_checklist.csv) | Relato dos 16 itens e pendências da execução |
| [Estratégia final](03_estrategia_final.md) | Índice para o anexo único do protocolo e seu commit de referência |

Ver a [melhoria de cobertura](03_melhoria_cobertura.md) e a [matriz diagnóstica](03_comparacao_cobertura.csv).
