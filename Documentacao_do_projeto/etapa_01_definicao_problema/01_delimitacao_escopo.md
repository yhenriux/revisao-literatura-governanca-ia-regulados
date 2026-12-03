# Etapa 01 — Delimitação e pressupostos de escopo

**Versão 0.1 · 2026-12-03 · Proposta.** O protocolo da Etapa 02 converterá estas fronteiras em critérios formais, rotas de busca, filtros e razões de exclusão. Não há busca formal executada nesta etapa.

## Fronteiras operacionais

| Eixo | Regra preliminar | Caso-limite e tratamento |
|---|---|---|
| LLM | O sistema usa um LLM de forma material para gerar, interpretar, recuperar ou encaminhar conteúdo numa interação. O estudo identifica a tecnologia pelo modelo ou por descrição suficiente. | “AI chatbot” sem indicação de LLM: marcar incerto no título/resumo; buscar confirmação no texto. Chatbot puramente determinístico: fora. |
| Conversacional | Troca em linguagem natural por texto ou voz, com interação com usuário/operador e possibilidade de diálogo, esclarecimento ou transferência contextual. | RAG que só indexa documentos ou sistema de decisão sem interface conversacional: fora do núcleo. Um agente com ferramentas entra somente se a mediação conversacional for material à governança investigada. |
| Governança | Arranjo observável que orienta, restringe, monitora, autoriza, revisa, responsabiliza ou modifica a operação. Registrar atores, decisão e artefato quando houver. | Benchmark de acurácia sem consequência de governança: fora. Avaliação vinculada a aprovação, interrupção, supervisão ou correção formal: candidata. |
| Ambiente regulado | Evidenciar setor, jurisdição ou regime identificável e vínculo da obrigação com a função operada: instrumento, autoridade, supervisão formal, dever setorial ou condição regulatória relatada. | Setor “sensível” por si só não basta. Se o regime é identificável, mas o artigo não mostra vínculo com o mecanismo, classificar como contexto setorial sem vínculo confirmado; não sustenta conclusão sobre conformidade. |
| Maturidade | Diferenciar produção em operação, piloto no ambiente pretendido, protótipo/simulação e proposta sem implementação. | Banco com chatbot hipotético: conceptual; teste em ambiente bancário com fluxo regulado simulado: protótipo; não misturar com produção. |
| Alcance | Sem restrição geográfica a priori. Setores prioritários para teste de cobertura: saúde, finanças/banca, seguros e serviços públicos. Jurídico, telecomunicações, energia e outros entram se cumprirem o critério regulatório. | “Multissetorial” não é proxy de implementação regulada. Registrar contextos individualmente se houver dados, caso contrário “não demonstrado”. |
| Tempo | De 2020-01-01 até a data efetiva da última busca formal, inclusiva. Fundamentos anteriores a 2020 podem enquadrar conceitos, sem contar como corpus. | Fixar na Etapa 02 a precedência entre data online-first e edição e aplicar uniformemente. Atualização terá data e log próprios. |
| Publicações | Pré-proposta: artigos e trabalhos completos de conferência com revisão por pares para a síntese elegível; separar empíricos e conceituais. | Preprint sem publicação confirmada não entra no núcleo. Revisões são comparadores e fonte para busca por citações, sem dupla contagem. Normas e leis contextualizam; não contam como estudos primários. Idiomas e tratamento de textos indisponíveis serão protocolados sem exclusão retroativa por conveniência. |

## Unidade de análise e denominadores

- **Ocorrência recuperada:** uma linha por fonte, consulta e resultado. Mantém proveniência mesmo quando duplicada.
- **Relato/publicação:** veículo documental após agrupamento de registros duplicados. Diferentes relatos de um mesmo estudo são ligados e não contados como evidências independentes.
- **Estudo:** unidade de inclusão e denominador principal, quando for possível reconhecer que os relatos compartilham o mesmo desenho/dados.
- **Instância analítica:** mecanismo de governança × implementação/arranjo × contexto, ligado a estudo, relato e excerto. Um estudo pode descrever várias instâncias. A instituição ou sistema é unidade contextual; não equacionar número de instâncias, de relatos e de estudos.

## Dimensões provisórias e pressupostos

- **Técnica:** ação no sistema ou infraestrutura, p. ex. trilha, política de ferramentas, teste de liberação e rollback.
- **Organizacional:** direitos de decisão, papéis, responsabilidade, política, tratamento de incidentes e coordenação entre unidades.
- **Sociotécnica:** relação entre configuração técnica, interação humana e prática institucional, p. ex., alerta compreensível que chega a um operador autorizado e gera decisão contestável. É interseção analítica e pode coexistir com as outras. Não é categoria residual.
- **Regulatória:** atributo do contexto e/ou origem de uma obrigação, não sinônimo de toda governança. Distinguir lei/regulamento, norma de gestão, guia voluntário e política interna. A [lei europeia](https://eur-lex.europa.eu/eli/reg/2024/1689/oj), a [ISO/IEC 42001](https://www.iso.org/standard/81230.html) e o [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) são comparadores de natureza diferente, não fontes intercambiáveis. Não inferir conformidade nem aplicabilidade jurídica sem exame específico.
- **Pressupostos testáveis:** a terminologia pode variar por setor; estudos empíricos e conceituais têm força distinta; evidência de produção pode ser escassa; a recorrência pode refletir cobertura da busca, indexação ou desenho. Nenhuma dessas expectativas será apresentada como resultado.

**Dúvida na triagem:** se um critério material não puder ser resolvido com título/resumo, encaminhar para texto integral; se o texto não for recuperado, registrar não obtido em vez de excluir por falta de aderência. A decisão final e o motivo pertencem ao protocolo de seleção.
