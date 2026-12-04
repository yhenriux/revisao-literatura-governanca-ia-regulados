# Etapa 03. Ampliação e teste de cobertura

**Emenda A03, antes da coleta formal.** As oito rotas inicialmente enviadas ao OSF e os critérios de elegibilidade foram preservados. Quatro rotas complementares nas mesmas quatro bases abertas entraram no plano e no coletor. Os testes não constituem execução formal. Conforme decisão A04-01, a execução depende do commit público verificável; a publicação da emenda no OSF é relatada separadamente.

| Rota acrescentada | Retorno no teste amplo → refinado | Resultado diagnóstico |
|---|---:|---|
| OpenAlex: finanças e governança | 504 → 275 | A variante refinada manteve o comparador bancário perdido pelo núcleo e pelo braço setorial iniciais. |
| OpenAlex: seguros e avaliação | 301 → 114 | Recuperou dois relatos candidatos de seguro-saúde; não recuperou no painel o estudo de adoção de chatbot sem LLM estabelecido. |
| OpenAlex: serviços públicos | 1.332 → 491 | Recuperou o estudo sobre sistema conversacional de transparência governamental. Dois controles de fronteira sem LLM estabelecido só apareceram na busca ampla. |
| Europe PMC: segurança clínica | 58 | Recuperou, nesta base, o controle de segurança clínica perdido pelo núcleo. Esse controle já havia sido recuperado no PubMed. |

O painel OpenAlex contém dez DOIs indexados: quatro candidatos diagnósticos e seis casos de fronteira. As três rotas OpenAlex anteriores não recuperaram os quatro candidatos na sondagem por DOI; as três rotas adicionais refinadas recuperaram os quatro. Um dos quatro orientou a construção da busca, e os demais foram localizados externamente. Dois relatos de seguros podem estar relacionados; o painel não afirma quatro estudos elegíveis ou independentes. Os totais por consulta não são registros únicos, medidas de precisão nem estimativas de sensibilidade global.

A amostra de dez resultados por rota inclui documentos cujo tipo, mecanismo ou nexo regulatório precisam ser conferidos. A [amostra diagnóstica](03_amostra_relevancia.csv) não contém decisão de inclusão. O refinamento reduz o volume por consulta: finanças e segurança clínica mantêm rotas sem LLM obrigatório no título ou resumo; seguros e governo exigem pelo menos um sinal tecnológico ampliado, como RAG ou GenAI. Elegibilidade continua exigindo confirmação do LLM, do uso conversacional e do nexo regulatório.

## Teste do rastreamento por citações

O OpenAlex reportou, na janela, **2** citantes para a referência bancária, **7** para a de seguros e **7** para a de serviços públicos. A amostra de seguros localizou InsuranceRAG e [um trabalho sobre sinistros com LLM](https://doi.org/10.1109/ICIC3S72305.2026.11737288). O segundo também apareceu no braço setorial OpenAlex: o teste demonstra funcionamento e sobreposição, não ganho marginal em relação ao conjunto integral de bases. Na direção retrospectiva, o teste de seguros recuperou quatro registros entre seis IDs amostrados. A consulta retrospectiva de governo sofreu timeout; não interpretar como ausência de referências. A regra formal de uma geração em ambos os sentidos foi mantida.

## Reprodução

[Matriz de recuperação](03_comparacao_cobertura.csv) · [consultas exatas](03_strings_busca.json) · [resultados exploratórios](03_resultados_piloto.csv) · [scripts e evidências](../pilotos/2026-12-03-cobertura/) · [registro da emenda](../02_protocolo/02_registro_alteracoes.csv). Nenhum retorno desta calibração entra no PRISMA. A verificação não é revisão independente por pares.
