# Protocolo metodológico da v2.1

## Objetivo deste protocolo

Responder aos seis pontos do terceiro parecer sem reestruturar o artigo: abrangência da recuperação, origem das cinco camadas, regra de evidência central, validação da adjudicação assistida por LLM, papel de JBI/CERQual e rastreabilidade do corpus.

## Definição do problema e delimitação do estudo

Documento completo de definição e fundamentação, incluindo comparação com sínteses relacionadas, justificativa, escopo, objetivos, questões e critérios de aceite: [DEFINICAO_E_FUNDAMENTACAO_DA_PESQUISA.md](DEFINICAO_E_FUNDAMENTACAO_DA_PESQUISA.md).

**Tema.** Governança conversacional de sistemas baseados em grandes modelos de linguagem (LLMs) em ambientes regulados.

**Problema de pesquisa.** Sistemas conversacionais baseados em LLMs vêm sendo considerados em setores como saúde, finanças, governo, serviços jurídicos, seguros e educação regulada. Nesses contextos, respostas podem afetar orientação clínica, decisões financeiras, acesso a serviços e exercício de direitos. A literatura relevante está distribuída entre governança de IA e Responsible AI, accountability algorítmica, riscos de modelos fundacionais, interação humano-IA e estudos setoriais. Essa dispersão dificulta compreender como os mecanismos de controle do sistema se conectam à governança da interação, à atribuição de responsabilidades, à demonstração de conformidade e à aprendizagem com o uso.

**Lacuna científica delimitada.** A lacuna adotada pelo estudo é a falta de uma síntese integrada que explique como esses mecanismos se articulam especificamente na interação conversacional ao longo do ciclo de vida de sistemas baseados em LLM em ambientes regulados. A lacuna envolve a conexão entre controles técnicos, interação com usuários, responsabilidades organizacionais, exigências regulatórias e correção/aprendizagem operacional. Essa formulação corresponde ao enquadramento da introdução da versão v2.2 do manuscrito; não afirma que inexistam princípios, controles ou estudos individuais.

**Objetivo geral.** Identificar e organizar os mecanismos técnicos, interacionais, organizacionais, regulatórios e evolutivos que orientam, controlam, monitoram, justificam e corrigem sistemas conversacionais baseados em LLM em ambientes regulados, sintetizando-os em um modelo conceitual de governança conversacional.

**Objetivos específicos.**

1. Identificar os mecanismos de governança conversacional relatados na literatura elegível.
2. Examinar como os mecanismos tratam riscos, accountability, supervisão humana, auditoria, explicabilidade e conformidade.
3. Caracterizar as capacidades associadas às dimensões técnica, interacional, organizacional, regulatória e evolutiva.
4. Identificar lacunas metodológicas, setoriais e operacionais na literatura.
5. Analisar como explicabilidade, contestabilidade, reparação e aprendizagem operacional são articuladas.

**Delimitação.** O enquadramento refere-se a sistemas conversacionais baseados em LLM em ambientes regulados, conforme o manuscrito v2.2. A matriz de 206 decisões tem uma coluna de alinhamento proposto às questões; esse vínculo organiza registros já decididos e não comprova, por si só, elegibilidade final, cobertura do corpus ou codificação temática validada por leitura integral. As contagens de universos de versões distintas devem permanecer separadas até sua reconciliação documental.

## Questões de pesquisa

O estudo é guiado pelas seguintes questões, em alinhamento com a versão v2.2 do manuscrito:

1. **RQ1.** Quais mecanismos de governança conversacional são relatados na literatura sobre sistemas baseados em LLM em ambientes regulados?
2. **RQ2.** Como esses mecanismos abordam riscos, accountability, supervisão humana, auditoria, explicabilidade e conformidade?
3. **RQ3.** Quais capacidades técnicas, interacionais, organizacionais, regulatórias e evolutivas estão associadas à governança conversacional?
4. **RQ4.** Quais lacunas metodológicas, setoriais e operacionais persistem na literatura?
5. **RQ5.** Como a literatura articula explicabilidade, contestabilidade, reparação e aprendizagem operacional em sistemas baseados em LLM?

### Regra de vínculo na matriz dos 206 registros

A coluna `alinhamento_questoes_pesquisa_proposto` registra um vínculo preliminar baseado somente nos campos existentes da matriz: decisão final do autor, mecanismos e camadas assistidos, setor, desenho do estudo, título e trecho de evidência já extraído. RQ1 é atribuída aos registros incluídos; RQ2 acompanha mecanismos de risco, accountability, supervisão, auditoria, conformidade ou observabilidade; RQ3 acompanha as camadas registradas; RQ4 acompanha registros com setor e desenho identificados; RQ5 acompanha mecanismos de feedback/ciclo de vida ou menções explícitas nos campos textuais disponíveis. Registros com decisão `excluir_contextual` recebem `FORA_DA_SINTESE`.

Os vínculos são propostas de organização para a matriz e não constituem codificação temática validada por leitura integral para cada RQ. A síntese final deve confirmar a pertinência do vínculo na evidência primária e distinguir ausência de menção de evidência de ausência.

## Governança da revisão

- Revisor humano: Yago Henrique.
- Não houve e não é alegada dupla revisão humana independente.
- O LLM é instrumento auxiliar; não é revisor científico nem árbitro da decisão final.
- A decisão humana foi registrada por estudo, com data, justificativa e evidência localizada.
- Divergências entre sugestão do LLM e decisão humana foram reexaminadas no texto integral. A decisão humana fundamentada prevaleceu.

## Evidência central

Um estudo será classificado como `evidência central` somente quando os três critérios forem confirmados:

1. **Objeto direto:** governança, supervisão, risco, accountability, auditoria, compliance ou operação controlada de LLMs, IA generativa ou sistemas conversacionais.
2. **Contexto:** relação explícita com ambiente regulado, de alto impacto ou mecanismo demonstravelmente transferível para esse contexto.
3. **Contribuição substantiva:** resultado empírico, síntese sistemática, mecanismo avaliado ou arquitetura conceitual relevante para pelo menos uma questão da revisão.

Um estudo elegível será `evidência de apoio` quando contribuir de modo periférico, contextual ou transferível, sem cumprir simultaneamente os três critérios. Confiança do LLM e escores automatizados não determinam essa classificação.

## Origem das cinco camadas

O relato metodológico adotará um processo híbrido e iterativo, condicionado à confirmação factual do autor:

1. perguntas de pesquisa e dimensões sensibilizadoras;
2. codificação aberta;
3. agrupamento axial;
4. comparação e refinamento iterativos;
5. consolidação das cinco camadas;
6. aplicação do vocabulário normalizado ao corpus;
7. contabilização descritiva.

As frequências caracterizam a incidência dos mecanismos no esquema consolidado. Elas não validam empiricamente o modelo.

## Adjudicação assistida por LLM

Fluxo documentado:

`triagem determinística → sugestão do LLM → localização automática de evidência → validação humana por Yago → decisão final`

A correspondência literal automática comprova apenas que um trecho foi localizado. Ela não comprova, isoladamente, que o trecho sustenta uma inferência científica. A planilha de validação separa essas duas operações.

## Avaliação crítica

- CASP/JBI foram usados como apoio crítico para identificar limitações metodológicas e qualificar a interpretação.
- Esses instrumentos não determinaram elegibilidade nem a distinção entre evidência central e de apoio.
- Não haverá escore agregado entre desenhos heterogêneos.
- As dimensões CERQual orientaram a reflexão sobre coerência, adequação, relevância e limitações dos achados qualitativos compatíveis.
- Não foram atribuídos níveis formais de confiança a contagens quantitativas ou achados incompatíveis.

## Recuperação ampliada e análise de sensibilidade

A v2.1 relata no corpo do artigo o procedimento final consolidado de recuperação, e não parâmetros transitórios de implementações anteriores. A recuperação foi realizada em múltiplas fontes e famílias de consulta, ampliada por faixas de resultados e complementada por rastreamento de referências, citações, autoria e veículos. Os registros foram deduplicados por DOI e, subsidiariamente, por título normalizado, ano e autoria.

A abrangência foi examinada por análise de sensibilidade, explicitamente datada e com corte de publicação em 31 de julho de 2026. Ela documenta o comportamento das fontes, a contribuição das posições posteriores e a cobertura do corpus tratado. Detalhes operacionais permanecem no suplemento e no registro técnico para preservar a proveniência sem sobrecarregar a narrativa científica.

- Fontes utilizadas na recuperação ampliada: OpenAlex, Crossref, Europe PMC, arXiv e DOAJ. Fontes sem execução utilizável não serão apresentadas como componentes efetivos da busca final; suas tentativas e falhas permanecem no log técnico.
- Famílias: governança de LLMs; LLMOps e observabilidade; governança conversacional; ambientes regulados; supervisão humana e contestabilidade.
- Faixas sucessivas examinadas até a centésima posição por combinação.
- Deduplicação: DOI normalizado; subsidiariamente título normalizado, ano e autoria.
- Todo registro incorporado recebeu decisão final do autor antes de integrar o corpus.

### Redação autorizada para o corpo do artigo

> A recuperação bibliográfica foi realizada em múltiplas fontes e famílias de consulta, com posterior ampliação por faixas de resultados e rastreamento de referências, citações, autoria e veículos. Os registros foram deduplicados por identificadores persistentes e, subsidiariamente, por título normalizado, autoria e ano. A abrangência foi examinada por análise de sensibilidade das posições recuperadas e pelo confronto entre fontes, mantendo-se no corpus apenas estudos elegíveis segundo os critérios definidos.

### Redação autorizada para as limitações

> Mecanismos de ordenação, indexação e disponibilidade das fontes podem influenciar a recuperação. A combinação de buscas em múltiplas bases, expansão por rastreamento bibliográfico, análise de posições posteriores e deduplicação reduziu a dependência de uma única fonte ou ordenação. O corpus deve ser interpretado como síntese sistemática de registros documentados, e não como enumeração exaustiva de toda a literatura existente.

## Critério de encerramento

A definição do problema está formalizada neste protocolo e alinhada às cinco questões de pesquisa da versão v2.2 do manuscrito: tema, problema, lacuna delimitada, objetivo geral e objetivos específicos estão explicitados. Para esta etapa de planejamento, o enquadramento está documentado. O alinhamento dos 206 registros na matriz permanece proposto e sujeito à confirmação por evidência primária; a reconciliação entre universos e versões do corpus, o fluxo PRISMA e as etapas de busca, seleção e síntese são verificações metodológicas separadas. Não se devem combinar contagens de versões diferentes sem cadeia documental que demonstre sua relação.
