# Calibração das consultas acadêmicas

As consultas exploratórias foram executadas em 3 de dezembro de 2026, no horário de Brasília. A data/hora UTC consta nos resultados. O piloto não é a busca formal e não define inclusões.

| Consulta núcleo | Total informado pela fonte | Limite da observação |
|---|---:|---|
| OpenAlex | 3.468 | Três IDs amostrados; não se trata de exportação integral. |
| PubMed | 496 | Consulta interpretada sem avisos; três PMIDs amostrados. |
| Europe PMC | 536 | Três IDs amostrados; inclui tipos documentais a conferir na seleção. |
| DOAJ | 376 | Três IDs amostrados; janela precisa ser verificada no relato. |

Os braços complementares retornaram 1.218 (setorial) e 66 (português/espanhol) no OpenAlex e 108 e 3 no DOAJ. O OpenAlex respondeu 429 na primeira consulta setorial e 200 em uma repetição espaçada. Não somar totais, que podem se sobrepor e mudar.

## Controle de indexação e recuperação

- [Observação em produção](https://pubmed.ncbi.nlm.nih.gov/42761851/): recuperada pela expressão temática em PubMed e Europe PMC, ambas confirmadas por busca de identificador.
- [Avaliação prospectiva de segurança por simulação](https://ai.jmir.org/2026/1/e101912): indexada nas três fontes testadas. Recuperada pela expressão temática no PubMed; não recuperada pela expressão temática do OpenAlex ou Europe PMC.
- [Comparador conceitual](https://doi.org/10.1109/TKDE.2026.3682862): recuperado e indexado no OpenAlex; é comparador de fronteira, não registro de inclusão.
- Estes controles não validam a sensibilidade geral nem a cobertura de setores não amostrados. Uma resposta vazia após indexação confirmada não equivale à ausência do estudo na base.

Para reproduzir, executar `python testar_consultas.py`, `python testar_controles.py` e `python testar_buscas_complementares.py` nesta pasta. Os JSON preservam consultas, resultados e falhas. A repetição setorial está em `repeticao_setorial.json`. A [estratégia formal](../../02_protocolo/03_estrategia_busca.md) descreve a coleta prevista.
