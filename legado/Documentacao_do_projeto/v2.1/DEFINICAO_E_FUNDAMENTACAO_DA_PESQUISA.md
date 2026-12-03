# Definição e fundamentação da pesquisa

**Estudo:** *Conversational Governance in Large Language Model-Based Systems in Regulated Environments: A Systematic Literature Review*  
**Versão de referência:** manuscrito v2.2 e protocolo metodológico v2.1  
**Atualizado em:** 2 de dezembro de 2026

## 1. Tema

Governança conversacional de sistemas baseados em grandes modelos de linguagem (LLMs) em ambientes regulados.

## 2. Delimitação conceitual

- **Sistema conversacional baseado em LLM:** sistema que utiliza um LLM para interpretar ou produzir linguagem em uma interação dialogada, inclusive quando conectado a bases de conhecimento, ferramentas, regras, registros ou revisão humana.
- **Governança conversacional:** mecanismos que orientam, limitam, monitoram, justificam, documentam, contestam ou corrigem as respostas e ações desses sistemas durante a interação e ao longo de sua operação.
- **Ambiente regulado ou de alto impacto:** contexto em que o uso pode afetar segurança, direitos, acesso a serviços ou decisões relevantes e está sujeito a deveres legais, regulatórios, profissionais ou institucionais. O protocolo considera saúde, finanças, governo, serviços jurídicos, seguros e educação regulada. A pertinência de um estudo depende de demonstrar a relação entre o sistema, o mecanismo de governança e esse contexto.
- **Unidade de análise:** mecanismos e capacidades de governança relatados nos estudos, com atenção às relações entre controle técnico, interação, responsabilidades organizacionais, conformidade regulatória e evolução operacional.

Essas definições delimitam a pergunta da revisão. A inclusão de uma área ou setor, por si só, não confirma que um estudo atenda aos critérios do protocolo.

## 3. Problema de pesquisa

Sistemas conversacionais baseados em LLM estão sendo considerados em contextos nos quais respostas podem influenciar orientação clínica, decisões financeiras, acesso a serviços públicos, interpretação jurídica e exercício de direitos. A governança desses usos envolve propriedades do modelo e da infraestrutura, escolhas feitas durante a interação, papéis humanos e organizacionais, obrigações aplicáveis e processos de monitoramento e correção.

A literatura relacionada se desenvolveu em linhas parcialmente separadas: auditoria de LLMs, avaliação de chatbots em saúde, ética de modelos e aplicações, interação humano-IA e estudos setoriais. Por isso, permanece difícil compreender, de forma integrada, quais mecanismos governam a interação conversacional, como eles distribuem responsabilidade e controle, e como sustentam explicação, contestação, reparação, conformidade e aprendizagem operacional em contextos regulados.

**Formulação do problema:** Como a literatura descreve os mecanismos que governam interações mediadas por LLMs em ambientes regulados, e como esses mecanismos se articulam entre as dimensões técnica, interacional, organizacional, regulatória e evolutiva?

## 4. Lacuna científica e comparação com sínteses relacionadas

A lacuna é delimitada como uma **integração ainda insuficiente entre mecanismos de governança especificamente ligados à interação conversacional, suas responsabilidades e controles institucionais, e sua operação ao longo do ciclo de vida em diferentes ambientes regulados**. A lacuna não pressupõe ausência de estudos ou de revisões sobre governança de LLMs.

| Síntese relacionada | Contribuição e escopo publicados | Relação com a lacuna desta revisão |
|---|---|---|
| Mökander et al. (2023/2024) | Propõe auditorias coordenadas nos níveis de governança do provedor, do modelo e da aplicação. | Oferece uma arquitetura de auditoria para LLMs; não organiza como foco principal os mecanismos específicos da interação dialogada entre usuários, sistemas e organizações reguladas. |
| Hua et al. (2025) | Revisão sistemática e framework de avaliação de chatbots em saúde, com domínios de segurança, privacidade, equidade, confiança, utilidade, desenho e operação. A cobertura de accountability assurance é indicada como limitada. | Contribui para avaliação de chatbots em um setor; não cobre comparativamente os vários setores regulados nem a integração mais ampla dos mecanismos de governança conversacional. |
| Pervez et al. (2026) | Síntese temática de questões éticas em LLMs nos níveis de modelo fundacional, artefato voltado ao usuário e aplicações em educação, saúde e negócios. | Mapeia questões éticas entre níveis e aponta coordenação e governança como agenda; seu foco não é uma síntese de mecanismos operacionais de governança conversacional em ambientes regulados. |
| Zhang et al. (2026) | Revisão sistemática de 60 estudos sobre LLMs em serviços digitais governamentais, incluindo explicação de regras, navegação de serviços, interpretação de reclamações, encaminhamento e condições de governança. | É a síntese mais próxima identificada: cobre interação e governança em serviços públicos. Seu escopo é governo digital; a lacuna proposta aqui é a comparação entre diferentes ambientes regulados e a articulação abrangente de mecanismos por dimensões e ciclo operacional. |

Essa comparação sustenta uma contribuição potencial e delimitada: **sintetizar transversalmente mecanismos de governança da interação conversacional em diferentes ambientes regulados, articulando controles técnicos, interação, responsabilidades, conformidade e aprendizagem/correção operacional**. A contribuição precisa ser demonstrada pelos resultados da revisão. Não se deve afirmar que esta é a primeira ou única síntese do tema.

### Atualização posterior ao corte indicado no protocolo

O protocolo v2.1 indica corte de busca em **31 de julho de 2026**. Foram identificadas sínteses posteriores que se aproximam do escopo: Yavuz e Seçkin (publicada em 25 de setembro de 2026), sobre sistemas de decisão apoiados por GenAI, e Ferreira e Rosa (publicada em 18 de setembro de 2026), uma revisão de escopo sobre LLMs na saúde com dimensões de avaliação e governança.

Esses trabalhos não são tratados aqui como estudos do corpus coberto pelo corte de julho. Eles sinalizam que a fundamentação da lacuna deve ser atualizada caso o corte temporal da revisão seja estendido. A data final efetiva da busca e a relação entre os universos de 206 e 358 registros precisam permanecer coerentes nos documentos, na seleção e no fluxograma PRISMA.

## 5. Justificativa e relevância científica

A relevância decorre da combinação entre interação em linguagem natural, produção probabilística de respostas e contextos nos quais erros, omissões ou encaminhamentos inadequados podem afetar pessoas e organizações. A literatura sobre auditoria de LLMs destaca que a avaliação precisa considerar provedores, modelos e aplicações; revisões de chatbots de saúde mostram necessidades de avaliação de segurança, privacidade, equidade e accountability; estudos de governo digital apontam implicações de respostas em regras e serviços públicos.

Uma síntese centrada na interação pode aproximar dimensões que são frequentemente avaliadas separadamente: o que o sistema pode responder ou executar, como limitações e incertezas são comunicadas, quando há recusa ou escalonamento, quem revisa e responde por decisões, que registros permitem auditoria e como incidentes levam a correções. Isso tem relevância científica para organizar conceitos e evidências dispersos e relevância aplicada para orientar pesquisa, avaliação e desenho institucional. A revisão produz uma síntese conceitual; ela não valida empiricamente um modelo em operação.

## 6. Objetivos

### Objetivo geral

Identificar e organizar os mecanismos técnicos, interacionais, organizacionais, regulatórios e evolutivos que orientam, controlam, monitoram, justificam e corrigem sistemas conversacionais baseados em LLM em ambientes regulados, sintetizando-os em um modelo conceitual de governança conversacional.

### Objetivos específicos

1. Identificar os mecanismos de governança conversacional relatados na literatura elegível.
2. Examinar como esses mecanismos abordam riscos, accountability, supervisão humana, auditoria, explicabilidade e conformidade.
3. Caracterizar as capacidades associadas às dimensões técnica, interacional, organizacional, regulatória e evolutiva.
4. Identificar lacunas metodológicas, setoriais e operacionais na literatura.
5. Analisar como explicabilidade, contestabilidade, reparação e aprendizagem operacional são articuladas.

## 7. Questões de pesquisa e alinhamento

| Questão | Objetivo específico correspondente |
|---|---|
| **RQ1.** Quais mecanismos de governança conversacional são relatados na literatura sobre sistemas baseados em LLM em ambientes regulados? | OE1: identificar os mecanismos relatados. |
| **RQ2.** Como esses mecanismos abordam riscos, accountability, supervisão humana, auditoria, explicabilidade e conformidade? | OE2: examinar os temas tratados pelos mecanismos. |
| **RQ3.** Quais capacidades técnicas, interacionais, organizacionais, regulatórias e evolutivas estão associadas à governança conversacional? | OE3: caracterizar as capacidades e suas dimensões. |
| **RQ4.** Quais lacunas metodológicas, setoriais e operacionais persistem na literatura? | OE4: identificar lacunas. |
| **RQ5.** Como a literatura articula explicabilidade, contestabilidade, reparação e aprendizagem operacional em sistemas baseados em LLM? | OE5: analisar esses mecanismos de interação e evolução. |

A RQ1 identifica o conjunto de mecanismos; a RQ2 examina os problemas de governança tratados; a RQ3 organiza capacidades e dimensões; a RQ4 avalia limites e lacunas da evidência; e a RQ5 aprofunda mecanismos de explicação, contestação, correção e aprendizagem. Cada RQ corresponde a um objetivo específico e todas contribuem para o objetivo geral.

## 8. Critérios de aceite da Etapa 1

| Critério | Situação documental |
|---|---|
| Tema definido | Atendido. |
| Problema delimitado | Atendido. |
| Lacuna científica fundamentada | Fundamentada por comparação de sínteses relacionadas, com sobreposição explicitada. A alegação final deve ser confirmada pela busca de estudos de revisão e pelo corte temporal efetivamente adotado. |
| Justificativa e relevância científica | Atendidas com base nos contextos de risco e nas lacunas de integração identificadas nas sínteses relacionadas. |
| Objetivo geral | Atendido. |
| Objetivos específicos | Atendidos e vinculados às RQs. |
| Questões de pesquisa | Atendidas: cinco questões estão formuladas e alinhadas aos objetivos. |
| Escopo conceitual | Atendido pelas definições de sistema, governança, contexto e unidade de análise. |
| Coerência interna | Atendida no enquadramento deste documento; coerência com o corpus final requer reconciliar as versões e datas de busca. |

**Resultado da etapa:** documento de definição e fundamentação elaborado e alinhado às questões da versão v2.2 do manuscrito. A matriz dos 206 registros contém alinhamentos propostos; esses vínculos não substituem validação temática por evidência primária. A reconciliação entre versões do corpus e a confirmação do corte final de busca são controles metodológicos subsequentes.

## Referências utilizadas para fundamentar e comparar o escopo

- Ferreira, J. C., & Rosa, I. (2026). *Large language models in healthcare: applications, evaluation frameworks, and governance pathways — a scoping review and multidimensional framework*. Frontiers in Digital Health. Publicado em 18 de setembro de 2026. https://doi.org/10.3389/fdgth.2026.1865568
- Hua, Y., et al. (2025). *Standardizing and Scaffolding Health Care AI-Chatbot Evaluation: Systematic Review*. JMIR AI, 4, e69006. https://doi.org/10.2196/69006
- Mökander, J., Schuett, J., Kirk, H. R., & Floridi, L. (2023; publicação em volume de 2024). *Auditing large language models: a three-layered approach*. AI and Ethics, 4, 1085–1115. https://doi.org/10.1007/s43681-023-00289-2
- Pervez, H., Minkkinen, M., Jylhä, H., et al. (2026). *Ethical issues of large language models: a multi-level thematic synthesis of the academic literature*. AI and Ethics, 6, 344. Publicado em 17 de junho de 2026. https://doi.org/10.1007/s43681-026-01173-5
- Yavuz, F., & Seçkin, Z. (2026). *Generative artificial intelligence-supported decision-making systems: A PRISMA 2020-based systematic literature review and thematic synthesis*. Business & Management Studies: An International Journal, 14(3), 1241–1264. Publicado em 25 de setembro de 2026. https://doi.org/10.15295/bmij.v14i3.2819
- Zhang, X., Ma, Z., Ma, Y., & Ismail, I. (2026). *Large Language Models for Interpretive Support in Digital Government Service Systems: A Systematic Review*. Systems, 14(7), 823. Publicado em 10 de julho de 2026. https://doi.org/10.3390/systems14070823

