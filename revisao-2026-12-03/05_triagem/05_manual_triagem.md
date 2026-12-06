# Manual de triagem de títulos e resumos

> **Situação atual:** consultar [a auditoria e a correção de proveniência](05_auditoria_triagem.md). As contagens deste manual registram a preparação anterior; o total corrente está no PRISMA. Nenhuma nova regra de elegibilidade foi adotada.

**Fase do protocolo:** Etapa 05. **Unidade:** um relato bibliográfico por `record_id`, não um estudo independente. Aplicar a matriz oficial de elegibilidade, sem introduzir novos critérios. O congelamento da identificação está no commit `ca99d97014141a4190b83c1a6b3eb7d204b4b565`.

## Como decidir

| Valor no CSV | Quando usar | Ação |
|---|---|---|
| `potencialmente_elegivel` | Título/resumo sustentam plausibilidade de LLM material, interação, governança e contexto da revisão. | Encaminhar para texto integral; não é inclusão. |
| `incerto` | O relato merece exame, mas não se pode confirmar um elemento da elegibilidade. | Encaminhar para texto integral e indicar a dúvida. |
| `metadados_insuficientes` | Título, resumo ou evidência bibliográfica indispensável ausentes ou não confiáveis. | Recuperar informação e preservar o registro até decisão fundamentada. Não é exclusão. |
| `excluido` | Falha inequívoca, com justificativa científica verificável. | Registrar um código CE principal e motivo com evidência. |

1. **CI-01 / CE-01.** Separar a função material de um LLM na interação de sua aplicação meramente offline. “Chatbot” e “IA” não provam LLM. Se a modalidade ou a tecnologia não estiver clara, registrar a dúvida.
2. **CI-02 / CE-05.** Verificar contribuição plausível para pelo menos uma RQ. Resultado negativo ou crítico não é motivo de exclusão. No texto integral, ligar o achado a trecho, página ou seção.
3. **CI-03 / CE-05.** Procurar vínculo entre o uso investigado e autoridade, dever ou regime. O nome do setor não basta. Nexo plausível, mas não explicado no resumo, é razão para encaminhar, não para excluir.
4. **CI-04 / CE-02 / CE-03.** Diferenciar controle, avaliação ou decisão de apenas desempenho técnico. Diferenciar desenho empírico, engenharia avaliada, proposta conceitual fundamentada e opinião. Não atribuir efeito real ao que só foi simulado nem tratar uma salvaguarda recomendada como já implementada.
5. **CI-05 / CE-05 / TR-01.** Período: primeira publicação revisada publicamente de 2020-01-01 a 2026-12-03, inclusive. Artigo revisado de periódico ou trabalho completo de congresso. Protocolo, preprint isolado, tese, norma, dataset ou revisão secundária podem informar o contexto conforme a regra TR-01, mas não contam como inclusão primária. Se houver indicação de versão revisada, manter a dúvida e procurar o vínculo. Não excluir só por idioma ou resumo ausente.
6. **CI-06 / CE-06.** DOI tem de corresponder à publicação elegível. Na entrada da Etapa 05, 4.741 dos 5.316 IDs tinham DOI confirmado. Após vincular 13 IDs redundantes (nenhuma exclusão por elegibilidade), a fila canônica contém 4.728 relatos com DOI confirmado e 575 relatos com alerta, totalizando 5.303. Os alertas continuam no inventário e exigem disposição individual. DOI ausente na base ou divergente não é exclusão automática. CE-06 exige consulta delimitada documentada e decisão do pesquisador.
7. **CE-04.** Aplicar apenas quando retratação e identidade da publicação estiverem confirmadas por aviso oficial. Correção ou manifestação de preocupação não equivale a retratação.
8. Se mais de um CE se aplicar, usar a prioridade do protocolo: CE-04, CE-01, CE-02, CE-03, CE-06, CE-05. Justificativa contém o fato observável e a razão de o critério falhar; não usar “fora do escopo” sozinho.

## Calibração, responsabilidades e controle de viés

A amostra intencional contém 30 registros, dez em cada estrato léxico (provável, fronteira, improvável). A ordenação reproduzível usa SHA-256 de uma semente e do `record_id`, com cobertura deliberada de saúde, finanças, seguros e serviços públicos e casos de DOI/resumo ausentes quando disponíveis. Essa amostra não estima prevalência ou sensibilidade da busca.

O formulário privado apresenta títulos e resumos sem mostrar a classificação automática. Registrar primeiro o julgamento humano; só então comparar com as propostas reservadas. Verificar falsos negativos sugeridos, falsos positivos, tipo de publicação, nexo, materialidade do LLM, mecanismos só propostos e limitações dos metadados. Não calcular concordância entre revisores com IA. O piloto não produz contagens formais; um registro da amostra só conta depois de decisão formal na matriz principal, uma vez por ID.

Rotina formal: ler, registrar decisão/critério/motivo/responsável/data; encaminhar potencial e incerto para texto integral; recuperar e adjudicar metadados insuficientes. Toda proposta de exclusão precisa de confirmação humana explícita. Emendas, se necessárias, entram com data no registro canônico, não são ajustes silenciosos. Para fechar a fase, reconciliar a base única, as decisões, a recuperação pendente e as listas de encaminhamento com o PRISMA, sem contar a Etapa 06 como iniciada.

Os dados bibliográficos e as sugestões por registro ficam no pacote privado. No GitHub entram método, código, checklist e números agregados.

## Ajustes operacionais após a calibração (05/12/2026)

- Começar a leitura pelo tipo documental e pela versão. Confirmar com o depósito, a editora ou os anais quando houver ambiguidade; a etiqueta do índice ou o único DOI do preprint não demonstram revisão por pares. Não usar taxa, velocidade declarada ou ausência de indexação como motivo independente de exclusão.
- Separar LLM material da IA genérica e interação conversacional de extração offline; só excluir por CE-01 quando inequívoco. Uma referência a um setor não demonstra nexo regulatório; citar a obrigação, autoridade ou regime aplicável e sua ligação com a função. Para aconselhamento escolar, aplicar CI-03 caso a caso, sem inclusão ou veto setorial automático.
- Não excluir por ausência de menção a governança no resumo. Usar CE-02 quando o caráter exclusivamente técnico estiver claro; se a avaliação puder fundamentar controle, supervisão ou responsabilidade, manter e verificar no texto completo. Em cada classificação incerta, registrar o critério duvidoso e o que verificar.
- A ordem de inspeção não altera a hierarquia oficial dos motivos; rótulos auxiliares não substituem os códigos CE e CI. Revisões secundárias e preprints isolados seguem TR-01 quando úteis como contexto. Vincular versões sem substituir identificadores ou duplicar o relato. Não aplicar regras novas de elegibilidade com base só no piloto.
