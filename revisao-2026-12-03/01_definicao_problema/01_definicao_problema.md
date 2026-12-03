# Etapa 01 — Definição e fundamentação do problema

**Versão:** 0.1, 2026-12-03. **Estado:** proposta para apreciação; não é registro de aprovação. **PRISMA 2020:** item 3 (justificativa) e item 4 (objetivos/questões). O PRISMA orienta o relato, não substitui o desenho metodológico [S01].

## 1. Tema, objeto e problema

**Tema:** governança da operação de sistemas conversacionais baseados em modelos de linguagem de grande escala (LLMs) em ambientes organizacionais regulados.

**Objeto científico:** mecanismos, práticas e arranjos de governança que orientam, observam, limitam, supervisionam e modificam um sistema conversacional baseado em LLM. O objeto não é o LLM isolado, uma lista de princípios éticos, a qualidade de uma resposta sem vínculo com governança ou a conformidade presumida de uma tecnologia.

**Problema:** em serviços como assistência ao paciente, orientação ao cliente de uma instituição financeira ou atendimento público, uma resposta plausível pode ultrapassar o que a organização está autorizada a comunicar ou fazer. Um registro técnico ajuda a investigar a resposta, mas não define quem pode interromper o serviço, corrigir a política ou justificar a decisão. Falta determinar o que as evidências publicadas permitem afirmar sobre a articulação entre mecanismos técnicos, decisões humanas, responsabilidades organizacionais e condições regulatórias; e em que circunstâncias essa articulação foi efetivamente observada.

**Pergunta-síntese:** o que a literatura mostra sobre como mecanismos de governança de sistemas conversacionais com LLM são implementados, articulados e avaliados em ambientes regulados, e quais capacidades organizacionais podem ser sustentadas por essa evidência?

## 2. Enquadramento epistemológico

A revisão é sistemática e a síntese é interpretativa, informada por teoria. Trataremos descrições empíricas, modelos conceituais e instrumentos normativos como tipos distintos de conhecimento. Um estudo observacional pode documentar uma prática em contexto; um experimento pode avaliar um mecanismo sob condições limitadas; um modelo conceitual pode sugerir uma relação; uma norma ou regulação pode prescrever uma conduta. Um tipo não serve automaticamente como prova do outro.

Nosso ponto de partida conceitual distingue mecanismo, rotina, camada e capacidade, mas não fixa categorias de chegada. Um mecanismo é um arranjo observável, como um procedimento de escalonamento. Uma capacidade é a aptidão organizacional sustentada por recursos, papéis e rotinas coordenados. Uma camada é um lugar analítico em que se observa a governança. Não inferiremos eficácia da frequência de citação nem causalidade de coocorrência de códigos.

## 3. O que as revisões próximas já cobrem

O mapeamento é exploratório e não exaustivo. Foram consultadas páginas de editoras, registros institucionais dos autores e documentos oficiais em 2026-12-03. Usamos consultas indicativas como `LLMOps in Action governing chatbots`, `health care AI chatbot evaluation systematic review`, `AI governance systematic literature review` e `healthcare AI governance maturity systematic review`, além de DOI/título para comparadores conhecidos. Não houve etapa formal de seleção nem contagem de estudos desta fundamentação.

| Vizinhança | O que a fonte cobre | Pergunta ainda aberta para esta revisão |
|---|---|---|
| Governança geral de IA [S04, S10] | Conceituação e organização de elementos de governança de IA. | Quais mecanismos são observáveis em uma interação conversacional baseada em LLM sob uma obrigação identificável? |
| LLMOps de chatbots [S06, S22] | Práticas e estruturas para desenhar, implantar, operar ou proteger aplicações. S06 é o comparador mais próximo identificado para o ciclo de chatbots. | O que acrescentamos ao ligar controles em operação a atribuição de responsabilidade, interação humana e evidência em mais de um setor? A resposta é provisória até cotejar o texto integral de todos os comparadores relevantes. |
| Saúde conversacional [S07, S08] | Aplicações, preocupações e avaliação de chatbots de saúde. HAICEF já inclui dimensões de segurança e eficácia operacional. | Que padrões são específicos da saúde, quais atravessam setores e em que contexto há evidência de operação? |
| Maturidade de governança em saúde [S09] | Modelo de maturidade de governança de IA em saúde apoiado numa revisão. | Como separar requisitos de maturidade organizacional de práticas observadas em serviços conversacionais com LLM? |
| Auditoria, supervisão e controle [S03, S05, S12, S13] | Fundamentos de responsabilização, níveis de auditoria e propriedades de supervisão significativa. | Que evidência vincula essas funções em um mesmo fluxo operacional, quando e para quem? |
| Taxonomias de risco [S23] | Estruturam classes de risco em modelos de linguagem. | O que transforma o reconhecimento de um risco em controle executado e verificável num serviço regulado? |
| Operação e adaptação [S11, S14] | Artefatos de governança em analytics; experiência etnográfica com LLM em ambiente de experimentação organizacional. | Correções pontuais se tornam mudanças duráveis de rotina? Evidência de teste interno não confirma produção regulada. |

## 4. Justificativas

- **Científica:** avaliar a cobertura e os limites dos mecanismos por desenho, setor e estágio operacional. A utilidade está em comparar a qualidade e a transferibilidade das evidências, não só ampliar a lista de temas.
- **Tecnológica:** distinguir componentes que deixam rastros e permitem intervenção (p. ex., versão de política, fonte de recuperação, limiar de escalonamento) da resposta do LLM em si. Um artefato de auditoria sem vínculo com uma interação não demonstra que o controle funcionou.
- **Organizacional:** tornar visível quem tem informação, competência, autoridade e responsabilidade quando uma interação falha ou é contestada. Uma política de supervisão sem meios efetivos de agir pode não produzir supervisão significativa [S03, S12, S13, S20].
- **Social:** usuários expostos a orientações erradas ou inconsistentes precisam de vias de correção e contestação, especialmente quando o serviço medeia acesso a informação ou benefícios. A revisão investigará se esses arranjos são relatados e avaliados; não presumirá redução de dano.

## 5. Originalidade potencial e teste de refutação

A contribuição pretendida é uma síntese que ligue **mecanismo → ator/decisão → evidência operacional → contexto regulatório → alcance da inferência**. O diferencial só se sustenta se os comparadores não oferecerem integração equivalente ou se a nova revisão acrescentar evidência, condições de fronteira ou divergências relevantes. Se um comparador já cobrir a mesma combinação, a contribuição será redimensionada para extensão, teste de transferência ou síntese de evidências de implementação, conforme o corpus. Não se afirma pioneirismo nem que nenhum framework atende às dimensões examinadas.

O CGCF é um produto possível da síntese, não um critério de elegibilidade. A revisão admite manter, fundir, separar ou abandonar dimensões; não exige sete capacidades, seis camadas, dez proposições ou uma CAP-7. Um modelo sintético só será defendido com rastreabilidade entre estudos, excertos, códigos e argumentos.

## 6. Registro e encaminhamento

Consultar [questões e objetivos](01_questoes_pesquisa.md), [delimitação](01_delimitacao_escopo.md), [glossário](01_glossario_conceitual.csv), [matriz de lacunas](01_matriz_lacunas.csv), [comparadores](01_frameworks_existentes.csv) e [relatório de validação](01_relatorio_validacao.md). A aprovação dos orientadores ainda não ocorreu. Esta etapa não inicia a busca formal.

## Fontes consultadas

[S01] [Page et al. (2021), PRISMA 2020](https://www.bmj.com/content/372/bmj.n71)

[S02] [Shanahan, Talking About Large Language Models](https://doi.org/10.1145/3624724)

[S03] [Busuioc, Accountable Artificial Intelligence](https://doi.org/10.1111/puar.13293)

[S04] [Mäntymäki et al., Defining organizational AI governance](https://doi.org/10.1007/s43681-022-00143-x)

[S05] [Mökander et al., Auditing large language models: a three-layered approach](https://link.springer.com/article/10.1007/s43681-023-00289-2)

[S06] [Raghavan et al., LLMOps in Action (registro institucional)](https://research.tue.nl/p/en/research-outputs/llmops-in-action-a-framework-for-designing-deploying-and-governin)

[S07] [Hua et al., Standardizing and Scaffolding Health Care AI-Chatbot Evaluation](https://ai.jmir.org/2025/1/e69006)

[S08] [Wang et al., Applications and Concerns of ChatGPT and Other Conversational Large Language Models in Health Care](https://www.jmir.org/2024/1/e22769)

[S09] [Hussein et al., Advancing healthcare AI governance](https://www.nature.com/articles/s41746-026-02418-7)

[S10] [AI governance: a systematic literature review](https://link.springer.com/article/10.1007/s43681-024-00653-w)

[S11] [Desai & Desai, From Models to Metrics](https://www.mdpi.com/2813-2203/5/1/8)

[S12] [Cavalcante Siebert et al., Meaningful human control](https://link.springer.com/article/10.1007/s43681-022-00167-3)

[S13] [Zhu et al., Designing meaningful human oversight in AI](https://link.springer.com/article/10.1007/s43681-026-01147-7)

[S14] [Nabben, AI as a constituted system](https://www.cambridge.org/core/journals/data-and-policy/article/ai-as-a-constituted-system-accountability-lessons-from-an-llm-experiment/AA89E6ABD5189CBFF02FFECF4ED4F750)

[S20] [Green, The flaws of policies requiring human oversight of government algorithms](https://doi.org/10.1016/j.clsr.2022.105681)

[S22] [Secure LLMOps: A Systematic Survey of Large Language Model Lifecycle Management, Production Architectures, Governance, and Best Practices](https://ieeexplore.ieee.org/abstract/document/11779590)

[S23] [Weidinger et al., Taxonomy of Risks posed by Language Models](https://doi.org/10.1145/3531146.3533088)
