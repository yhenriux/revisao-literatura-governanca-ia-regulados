# Etapa 01 — Relatório de validação e decisões

**Versão 0.1 · 2026-12-03.**  
**Execução interna:** 23/24 itens documentados no pacote de preparação.  
**Apreciação externa:** 0 pareceres recebidos sobre esta versão; item 24 pendente.  
“Documentado” significa que o artefato e o critério estão localizáveis; não equivale a aceite dos orientadores. Esta nota não encerra a apreciação do P0 nem autoriza, por si, a Etapa 02 ou a busca formal.

## Checklist na ordem solicitada

| # | Item | Estado | Evidência/checagem |
|---|---|---|---|
| 01 | Delimitar o tema central | Documentado | [Problema, §1](01_definicao_problema.md): governança da operação conversacional com LLM sob contexto regulado. |
| 02 | Definir o objeto científico | Documentado | [Problema, §1](01_definicao_problema.md): mecanismos, práticas e arranjos; modelo isolado fora do objeto. |
| 03 | Definir o problema de pesquisa | Documentado | [Problema, §1](01_definicao_problema.md): tensão entre evidência técnica, autoridade humana e responsabilidade institucional. |
| 04 | Contextualizar na literatura | Documentado | [Problema, §§2–3](01_definicao_problema.md): mapa de vizinhanças e consulta exploratória identificada. |
| 05 | Justificar científica, tecnológica, organizacional e socialmente | Documentado | [Problema, §4](01_definicao_problema.md): quatro justificativas distintas e ligadas ao recorte. |
| 06 | Identificar revisões anteriores | Documentado, exploratório | [Comparadores](01_frameworks_existentes.csv): F02–F06 e F14; fontes primárias/registro institucional e limites explicitados. |
| 07 | Mapear frameworks, modelos e taxonomias | Documentado, exploratório | [Comparadores](01_frameworks_existentes.csv): F01–F15; categorias e critérios de comparação separados de normas. |
| 08 | Identificar lacunas preliminares | Documentado, provisório | [Lacunas](01_matriz_lacunas.csv): L01–L07 com condição de refutação/redução. |
| 09 | Verificar originalidade potencial | Documentado, provisório | [Problema, §§3 e 5](01_definicao_problema.md): contrapontos concretos e teste; nenhuma reivindicação definitiva de pioneirismo. |
| 10 | Definir objetivo geral | Documentado | [Questões](01_questoes_pesquisa.md): objetivo guarda-chuva compatível com revisão sistemática. |
| 11 | Definir objetivos específicos | Documentado | [Questões](01_questoes_pesquisa.md): um objetivo e produto por questão. |
| 12 | Elaborar RQs | Documentado | [Questões](01_questoes_pesquisa.md): seis RQs nominais com limites de interpretação. |
| 13 | Definir unidade de análise | Documentado | [Escopo](01_delimitacao_escopo.md): ocorrência, relato, estudo e instância distintos. |
| 14 | Operacionalizar governança de IA | Documentado | [Glossário](01_glossario_conceitual.csv): C01, C02, C06 e indicadores. |
| 15 | Operacionalizar LLM e sistema conversacional | Documentado | [Glossário](01_glossario_conceitual.csv): C03–C04; casos-limite no escopo. |
| 16 | Definir ambiente regulado | Documentado | [Escopo](01_delimitacao_escopo.md): dever/regime identificável e nexo com o uso. |
| 17 | Delimitar dimensões técnica, organizacional e sociotécnica | Documentado | [Escopo](01_delimitacao_escopo.md): exemplos e tratamento de sobreposição. |
| 18 | Delimitar tempo preliminar | Documentado | [Escopo](01_delimitacao_escopo.md): 2020 até data da última busca formal; regra de publicação por definir antes da execução. |
| 19 | Definir setores potenciais | Documentado | [Escopo](01_delimitacao_escopo.md): saúde, finanças, seguros e serviços públicos prioritários; entrada condicional dos demais. |
| 20 | Escolher estrutura das RQs | Documentado | [Questões](01_questoes_pesquisa.md): PCC como estrutura de formulação, não como desenho da revisão. |
| 21 | Verificar coerência problema–objetivos–RQs | Documentado | [Questões](01_questoes_pesquisa.md): seis vínculos completos com unidade de extração e saída. |
| 22 | Definir contribuição sem antecipar conclusões | Documentado | [Problema, §5](01_definicao_problema.md): contribuição condicional; arquitetura do CGCF não fixada. |
| 23 | Registrar pressupostos e delimitações | Documentado | [Escopo](01_delimitacao_escopo.md): pressupostos testáveis, tipos de evidência, limites e dúvida na triagem. |
| 24 | Submeter a delimitação à apreciação dos orientadores | **Pendente** | Pacote pronto. Registrar meio, data, versão/commit apreciado e respostas individuais após o envio. Nenhum e-mail enviado e nenhum aceite presumido. |

## Decisões técnicas propostas nesta versão

| Decisão | Proposta | Alternativa e consequência | Estado |
|---|---|---|---|
| E01-D01 | Unidade principal: evidência do estudo; extração por instância de mecanismo em contexto. | Contar só papers é mais simples, mas mistura relatos duplicados e mecanismos diferentes. | Para apreciação |
| E01-D02 | Governança exige função operacional identificável; regulação exige nexo com a função. | Aceitar qualquer “setor sensível” aumenta cobertura, mas reduz validade do recorte. Registrar casos incertos separadamente. | Para apreciação |
| E01-D03 | Produção, piloto, simulação e conceito separados; secundários e normas fora do denominador primário. | Revisão mista pode incorporar secundários em eixo próprio, com controle explícito de sobreposição. | Para apreciação |
| E01-D04 | Seis RQs propostas; PCC como apoio. RQ5 e RQ6 dependem do que emergir das anteriores. | Consolidar perguntas se houver sobreposição não resolvível; registrar versão e cruzamento entre IDs. | Para apreciação |
| E01-D05 | CGCF aberto a confirmação, redução, alteração ou abandono. | Fixar o modelo antes da síntese produziria confirmação por desenho. Manter ancoragens prévias separadas de códigos emergentes. | Para apreciação |
| E01-D06 | Preservar P0 histórico com lacunas explícitas; não transportar contagens ao novo PRISMA. | Recuperação posterior pode mudar apenas o diagnóstico histórico; qualquer reuso exige vínculo por registro e documentação. | Apresentar na apreciação do P0 |

## Verificações e transferência à Etapa 02

1. A justificativa explicita o que as revisões próximas já oferecem e onde há uma hipótese testável de lacuna (PRISMA 3).
2. O objetivo geral, as seis questões e o recorte são mutuamente compatíveis e têm produtos verificáveis (PRISMA 4).
3. O mapa de comparadores é preliminar. Cobertura integral, equilíbrio setorial e novidade definitiva não foram demonstrados. O desenho ainda precisa fixar bases, sintaxe, idiomas, versão da data-limite, revisão independente, instrumentos por desenho e gestão de emendas.
4. **Próximo portão:** encaminhar a versão aos orientadores, registrar suas respostas e fechar a apreciação do P0 e a delimitação. Preparação não equivale a protocolo aprovado nem a execução formal.
5. **Proveniência:** documentos redigidos com assistência de IA para organização, consulta exploratória de fontes públicas e redação; sem triagem de corpus nem atribuição de decisões científicas aos orientadores. O repositório é público; o pacote só contém sínteses novas, links públicos e propostas, sem pareceres privados, PDFs de terceiros, credenciais ou dados sensíveis.
