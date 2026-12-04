# Validação da estratégia de busca

**Escopo desta verificação:** examinar a execução das consultas, a recuperação de referências conhecidas e as fontes de perda ou ruído. Não é validação estatística da sensibilidade, estimativa de precisão ou revisão por pares independente. A busca formal ainda não foi executada nesta etapa documental. Ver [PRISMA 2020](https://www.prisma-statement.org/prisma-2020) itens 6 e 7, [PRISMA-S](https://doi.org/10.1186/s13643-020-01542-z) e [PRESS](https://doi.org/10.1016/j.jclinepi.2016.01.021) para a distinção entre verificação técnica e avaliação por outro profissional.

## Conceitos e campos

**RQ1:** sistemas conversacionais baseados em LLM e mecanismos. **RQ2:** riscos, desafios, requisitos e nexo organizacional/regulatório. **RQ3:** setores, jurisdições, atores e camadas sociotécnicas. **RQ4:** aplicação, efetividade e limitações entram na extração; não se exige vocabulário de desfecho para encontrar a obra. **RQ5–RQ6:** capacidades, lacunas e proposições são resultados da síntese; não se usam como filtro de inclusão na busca. O [dicionário](03_dicionario_termos.csv) distingue termos realmente usados, descritores conferidos e consulta de comparadores.

Agrupar sinônimos com OR, cruzar os blocos com AND e tratar a regulação com seleção por nexo e busca setorial complementar. Usar PubMed em título/resumo evita depender de indexação MeSH tardia ou não uniforme; não implica que o uso de MeSH seria desvantajoso em qualquer revisão. Europe PMC e OpenAlex têm regras de campos próprias; DOAJ não é equivalente a um campo TIAB. Não se aplicou filtro metodológico de terceiros ou de idioma. 

## O que os testes mostram

1. **Refinamento e repetição.** O [piloto de acesso](../pilotos/2026-12-03-acesso/README.md) usou um núcleo curto; a [calibração](../pilotos/2026-12-03-calibracao/README.md) estendeu variações de modelo, conversação e mecanismos (p. ex. monitoramento e escalonamento), acrescentou braços de setor e PT/ES e testou as expressões. O [ensaio](QA_etapa_03.md) confirmou paginação limitada e preservação da procedência nas oito rotas. As contagens não são somáveis nem medem cobertura relativa, porque as coleções, filtros e campos diferem.
2. **Recuperação diagnóstica.** O [conjunto de referências](03_estudos_referencia.csv) diferencia indexado, recuperado e elegível. Dois estudos de saúde foram recuperados no PubMed; um deles não passou pelo núcleo em Europe PMC e OpenAlex, apesar de indexado. Em Europe PMC, a checagem isolada de título/resumo recuperou o DOI de simulação pelos blocos conversação e governança, mas não pelo bloco de modelos. Um timeout inicial não foi interpretado como zero: a repetição do bloco retornou HTTP 200 e total zero.
3. **Finanças e setor público.** O comparador bancário 10.1057/s41261-026-00371-9 estava indexado no OpenAlex e dentro da janela, mas não apareceu nem no núcleo nem no braço setorial quando cruzados com o DOI. No título e resumo indexados, havia termos de conversação, governança e finanças, mas nenhuma das expressões do bloco LLM. Trata-se de um comparador de fronteira, não de um estudo primário com elegibilidade estabelecida. O artigo de compras públicas 10.1051/epjconf/202638100023 apareceu na amostra setorial DOAJ; não é controle independente. O relato institucional GOV.UK Chat e o working paper da Banca d'Italia são fronteiras de literatura cinzenta. Não se estimou sensibilidade setorial com esses exemplos.
4. **Ruído observado.** A amostra trouxe revisões secundárias em saúde (10.2196/98889 e 10.2196/105599) e educação (10.52641/cadcajv11i17.132), além de preprint (10.48550/arxiv.2309.03748). Os resumos mostram por que tecnologias, avaliação e governança podem aparecer mesmo quando o tipo de publicação ou o contexto não satisfaz o núcleo da revisão. O estudo 10.2196/106543 ilustra um caso distinto: avaliar qualidade de respostas não basta para provar um mecanismo de governança em operação. Não se tomou decisão de inclusão/exclusão. Identificação documental dessas obras: [revisão de saúde 1](https://doi.org/10.2196/98889), [revisão de saúde 2](https://doi.org/10.2196/105599), [revisão em educação](https://doi.org/10.52641/cadcajv11i17.132), [preprint](https://doi.org/10.48550/arxiv.2309.03748), [estudo de avaliação](https://doi.org/10.2196/106543).
5. **Frameworks.** A consulta F01 foi executada em OpenAlex com LLMOps/framework/taxonomia, conversação e modelos, sem adicionar rota ao corpus. Retornou 927 resultados reportados e três itens amostrados. Um foi um [framework de avaliação clínica](https://doi.org/10.1038/s41591-024-03328-5); os demais não comprovam pertinência só pelo título. A verificação por DOI de LLMOps in Action foi mantida como comparador. Rastrear referências e citações pela regra já registrada reduz, mas não elimina, lacunas terminológicas.
6. **Limite explícito.** Não ampliar retrospectivamente a string sem documentar emenda. A recuperação parcial de controles justifica declarar dependência da indexação, rastrear citações conforme o protocolo e testar o ganho real por fonte após deduplicação. Páginas de editoras foram usadas apenas para confirmar fontes, não como busca formal. A lista candidata não obriga usar fontes que requeiram acesso institucional para a coleta pretendida.

As requisições, data UTC quando preservada, retornos e erros estão em [03_resultados_piloto.csv](03_resultados_piloto.csv). Os hashes e o total reconciliado da coleta integral só serão reportados depois da execução. Os [16 itens PRISMA-S](03_prisma_s_checklist.csv) já estão mapeados; os itens que dependem da execução ou de revisão por pares estão marcados separadamente.

## Melhoria aplicada após o diagnóstico

A [emenda A03](03_melhoria_cobertura.md) acrescenta quatro consultas testadas nas mesmas bases abertas. O diagnóstico original acima foi preservado. O novo plano, o coletor e os resultados de teste são reproduzíveis; a busca formal exige confirmação de um commit público antes da execução; a atualização do OSF é registrada separadamente. A validação técnica não equivale a revisão independente ou cobertura exaustiva.

## Checklist da Etapa 03

| # | Verificação | Estado | Evidência/limite |
|---|---|---|---|
| 01 | Mapear conceitos das questões | Documentado | RQs 1–4 fundamentam objeto, mecanismo e contexto; RQs 5–6 são saídas, não filtros obrigatórios. |
| 02 | Identificar sinônimos | Documentado | Dicionário: grupos em inglês, português e espanhol. |
| 03 | Identificar variantes ortográficas e terminológicas | Documentado | Singular/plural, termos com/sem hífen e variantes em PT/ES. |
| 04 | Identificar descritores controlados | Documentado | Quatro MeSH conferidos; não requeridos nem acrescentados às consultas fixadas. |
| 05 | Mapear termos de LLM | Documentado | Blocos LLM e LLM_PT_ES. |
| 06 | Mapear termos de governança | Documentado | Governança, supervisão, auditoria, monitoramento, escalonamento e avaliação de segurança. |
| 07 | Mapear termos conversacionais | Documentado | Blocos de chatbot, agente e assistente virtual. |
| 08 | Mapear ambientes regulados | Documentado | Braços por setor; nexo regulatório exigido na elegibilidade, não como palavra obrigatória. |
| 09 | Construir blocos | Documentado | Três blocos no núcleo; braço setorial alternativo e braço multilíngue. |
| 10 | Construir expressões booleanas | Documentado | Sinônimos via OR; blocos via AND; ver JSON. |
| 11 | Definir campos de busca | Documentado | Título/resumo nas rotas aplicáveis; DOAJ no índice de artigos; sem obrigar palavras-chave isoladas. |
| 12 | Selecionar bases | Documentado | Quatro bases formais da estratégia; inventário de fontes. |
| 13 | Identificar plataformas e interfaces | Documentado | E-utilities, REST Search, Works e API de artigos. |
| 14 | Mapear cobertura temática | Documentado | Multidisciplinar, saúde, periódicos abertos e braços complementares; não se mediu cobertura real do universo. |
| 15 | Identificar limitações | Documentado | Sobreposição, metadados, paginação, limites e não equivalência entre acesso a base e a texto. |
| 16 | Adaptar sintaxe por plataforma | Documentado | Parâmetros e expressão literal verificados por rota. |
| 17 | Construir consulta para frameworks | Documentado | Sondagem F01 da auditoria; não é rota de inclusão, não altera a estratégia registrada. |
| 18 | Definir referências e citações | Documentado | Uma geração nos dois sentidos após identificar sementes verificadas; regra no anexo. |
| 19 | Definir literatura cinzenta, se elegível | Não aplicável ao corpus primário | Não aplicável como rota de evidência primária. Fontes institucionais podem contextualizar ou orientar referências. |
| 20 | Identificar referências de teste | Documentado | Oito controles e referências de fronteira no CSV; nem todos servem como controle positivo. |
| 21 | Executar pilotos | Documentado | Acesso, calibração, ensaio de integração e sondagem adicional documentados. |
| 22 | Examinar amostras | Documentado | Triagem diagnóstica de títulos/resumos, sem tomar decisões formais ou estimar precisão. |
| 23 | Avaliar recuperação das referências | Documentado | Testes separam indexação por identificador e recuperação pela expressão. |
| 24 | Investigar falsos positivos/negativos potenciais | Documentado | Comparações de escopo e testes do bloco de modelo documentados; não se infere elegibilidade final. |
| 25 | Refinar e testar novamente | Documentado | Núcleo ampliado e braços complementares testados antes do congelamento. |
| 26 | Registrar mudanças de consulta | Documentado | Acesso inicial e calibração preservados; novas sondagens separadas. |
| 27 | Justificar filtros e limites | Documentado | Campos e intervalo explicitados; sem filtro de idioma/desenho nem cota de resultados. |
| 28 | Documentar reutilização de buscas anteriores | Documentado | Nenhuma expressão de outra revisão incorporada; material legado e piloto não viram corpus. |
| 29 | Realizar revisão técnica | Documentado | Conferência de sintaxe e coerência entre parâmetros, código e logs; não houve revisão por pares independente. |
| 30 | Definir buscas de atualização | Documentado | Reexecução e corte novo com preservação dos registros e data; não realizada. |
| 31 | Congelar consultas antes da busca definitiva | Documentado | Commit de referência consignado no rascunho enviado ao OSF; sem busca formal iniciada nesta auditoria. |

**Balanço:** 30 verificações documentadas e um item condicional não aplicável à evidência primária (literatura cinzenta). Isso não indica que as buscas foram executadas formalmente, que a cobertura é exaustiva ou que houve revisão por pares da estratégia.
