# Protocolo da revisão sistemática e fluxo de seleção

**Tema:** Governança conversacional de sistemas baseados em LLM em ambientes regulados  
**Responsável pelas decisões científicas:** Yago Henrique Andrade Almeida

Questões, objetivos e escopo constam na [definição da pesquisa](../v2.1/DEFINICAO_E_FUNDAMENTACAO_DA_PESQUISA.md). O protocolo está documentado no GitHub após o início das buscas. Registro externo ainda não confirmado.

## Método

Revisão sistemática interdisciplinar com mapeamento descritivo e síntese temática. PRISMA-P orienta a documentação do protocolo, PRISMA-S o relato das buscas e PRISMA 2020 o relato da revisão. A avaliação crítica usa ferramentas JBI conforme o desenho e rubrica explícita para trabalhos técnicos ou conceituais sem instrumento compatível. A síntese qualitativa segue codificação dos achados, temas descritivos e temas analíticos (Thomas e Harden, DOI 10.1186/1471-2288-8-45).

## Busca e corpus único

A rodada documentada ocorreu em 22 de agosto de 2026, com corte de publicação em 31 de julho de 2026. Foram pesquisadas cinco famílias de consulta sobre governança, observabilidade, conversação, ambientes regulados e supervisão/contestabilidade. O limite solicitado foi de até 100 posições por combinação. As consultas e as falhas estão no [log de busca](../v2.1/busca_de_sensibilidade/Log_de_execucao_das_consultas_v2.1.csv).

| Fonte com execução utilizável | Ocorrências recuperadas |
| --- | ---: |
| OpenAlex | 341 |
| Crossref | 500 |
| Europe PMC | 500 |
| arXiv | 1 |
| DOAJ | 0 |
| **Total da rodada** | **1.342** |

PubMed, Semantic Scholar e CORE tiveram tentativas sem resultado utilizável. Buscas em Scopus, Web of Science, ACM Digital Library, IEEE Xplore e SciELO não estão comprovadas aqui. Se forem executadas, seus registros entram na mesma lista, com fonte e consulta preservadas, e passam pela mesma deduplicação e seleção.

| Etapa | Contagem | Evidência |
| --- | ---: | --- |
| Ocorrências recuperadas na rodada documentada | 1.342 | Soma conferida no log |
| Registros únicos dentro dessa rodada | 1.074 | 1.342 menos 268 duplicatas internas, conforme relatório de busca |
| Registros adicionais encaminhados à triagem assistida | 992 | Total documentado no relatório. A relação entre este total, a deduplicação e as 139 ocorrências de sobreposição com registros já conhecidos ainda precisa ser fechada por identificador |
| Total global identificado, triado e excluído antes do texto completo | A apurar | Faltam contabilização e vínculo por identificador entre as entradas e as decisões |
| Registros com decisão de elegibilidade documentada | 383 | IDs distintos no registro de decisões |
| Fora do corpus | 25 | 24 exclusões contextuais e 1 versão redundante vinculada |
| **Corpus analítico único documentado** | **358** | 30 contribuições centrais e 328 de apoio |

O [registro de decisões](../v2.1/triagem_texto_completo/REGISTRO_DECISOES_CORPUS_V2.1.csv) é a fonte do fechamento. A adjudicação dos 206 registros produziu 182 inclusões (7 centrais e 175 de apoio) e 24 exclusões contextuais, já refletidas no fechamento. Os 206 não são somados ao corpus. Para fechar o PRISMA, ligar cada ocorrência à publicação e ao estudo, registrar a passagem de cada ID pelas etapas e apurar relatórios procurados, não recuperados e excluídos por motivo. A passagem de 1.342 ocorrências da rodada para 383 decisões globais permanece aberta.

## Elegibilidade e decisão

O escopo principal abrange estudos de 2020 até o corte documentado. O início delimita a expansão recente de modelos de linguagem de grande escala. Referências fundamentais anteriores podem contextualizar a discussão. Para buscas adicionais, registrar o corte efetivamente aplicado. Na reavaliação, aplicar inglês e português e registrar incompatibilidades de idioma encontradas.

Incluir artigos e trabalhos completos de conferência com evidência empírica, avaliação técnica, análise conceitual ou normativa substantiva, ou revisão pertinente. Confirmar no texto o objeto (sistema conversacional baseado em LLM ou contribuição diretamente aplicável), pelo menos um mecanismo de governança e contexto regulado/de alto impacto ou transferência sustentada. Registrar separadamente o tipo de publicação, inclusive preprints e revisões secundárias, dentro da mesma base de dados. Vincular versões e preferir a publicação completa revisada por pares.

Excluir por objeto, mecanismo, contexto, período, idioma ou tipo inelegível, ou por conteúdo substantivo insuficiente após leitura. Registrar um motivo principal por exclusão. Textos procurados e não obtidos ficam em categoria própria. Deduplicar por DOI normalizado e conferir título, ano, autoria e relações entre versões. Na triagem de título e resumo, encaminhar dúvidas para texto completo.

O autor fará as decisões científicas com apoio de IA para organizar registros, propor classificações e localizar passagens. O autor resolverá divergências com as sugestões usando o critério explícito e o texto original. Registrar data, decisão, motivo e localizador. Relatar seleção por um revisor humano e a limitação correspondente.

## Avaliação, extração e síntese

Aplicar instrumento JBI por desenho quando compatível. Para contribuições conceituais e técnicas, verificar clareza do objetivo, adequação do método, rastreabilidade, coerência entre evidência e conclusão, contexto e limitações. Registrar avaliação por item com justificativa. Limitações influenciam a interpretação e a análise de sensibilidade.

Extrair ID do estudo e da publicação, DOI, origem, setor, desenho, tecnologia, contexto, mecanismo, evidência com página ou seção, questão de pesquisa, limitações e decisão. Marcar campos ausentes e validar no texto as evidências usadas na síntese. Contar por estudo único. Mapear mecanismos por questão e comparar contextos, desenhos e evidências divergentes. Usar as cinco camadas como categorias analíticas abertas a revisão. Examinar a sensibilidade a preprints, limitações críticas e transferibilidade indireta. A heterogeneidade prevista favorece síntese descritiva e temática, sem combinação estatística.

## Alterações metodológicas

Registrar no GitHub somente alterações efetivamente aplicadas, com data, regra anterior, regra adotada, justificativa, estudos afetados e impacto nas contagens. Atualizar decisões e fluxo quando a mudança afetar a elegibilidade. Acrescentar identificador e data quando houver registro externo.
