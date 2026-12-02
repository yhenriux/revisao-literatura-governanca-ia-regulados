# Busca externa e recuperação de textos

## Busca complementar por índice web

Consulta: `site:pubmed.ncbi.nlm.nih.gov large language model chatbot governance human oversight audit healthcare systematic review`. Dez resultados exibidos. Busca restrita por domínio, sem exportação nativa do PubMed, sem contagem total do índice e sem filtro de data no motor. Aplicar corte de 31 de julho de 2026 e deduplicação antes de contabilizar candidatos. Resultados em conferência, sem inclusão autorizada no corpus.

- Large language models in healthcare: applications, evaluation frameworks, and governance pathways - a scoping review and multidimensional framework. https://pubmed.ncbi.nlm.nih.gov/42828300/
- Generative Artificial Intelligence for Systematic Literature Reviews: A Good Practices Report of an ISPOR Special Task Force. https://pubmed.ncbi.nlm.nih.gov/42763092/
- Accountability for large language models in health care. https://pubmed.ncbi.nlm.nih.gov/42819652/
- Governance for safe and responsible AI in healthcare organisations: a scoping review of frameworks. https://pubmed.ncbi.nlm.nih.gov/42062453/
- Is a human in the loop all you need? A systematic review of trust, oversight, and accountability in AI-assisted decision making. https://pubmed.ncbi.nlm.nih.gov/43077888/
- Safety Mechanisms and Risk Mitigation in Generative AI Mental Health Chatbots: A Systematic Scoping Review. https://pubmed.ncbi.nlm.nih.gov/42194487/
- Artificial Authority: The Promise and Perils of LLM Judges in Healthcare. https://pubmed.ncbi.nlm.nih.gov/41596039/
- A framework for human evaluation of large language models in healthcare derived from literature review. https://pubmed.ncbi.nlm.nih.gov/39333376/
- Ethical Risks of Medical AI Agents and a Governance Framework: A Systematic Review of Current Applications and Policy Responses. https://pubmed.ncbi.nlm.nih.gov/43048115/
- Beyond Model Development in Healthcare AI: Post-Development Robustness, Post-Deployment Monitoring, and Lifecycle Governance-A Scoping Review of Reviews. https://pubmed.ncbi.nlm.nih.gov/42278712/

Também foram submetidas consultas restritas aos domínios ACM e SciELO na mesma solicitação. A resposta recebida exibiu resultados da consulta PubMed. Cobertura ACM e SciELO continua indeterminada.

## Recuperação de textos da fila existente

Chave de junção com VINCULOS_BUSCA_SELECAO.csv: DOI. Em cada tentativa foi usada a consulta `"DOI" "título" full text`, seguida de abertura da página localizada. A disponibilidade em HTML é distinta da leitura integral para elegibilidade.

| DOI | Resultado da tentativa | Decisão |
| --- | --- | --- |
| [10.1186/s41239-023-00408-3](https://doi.org/10.1186/s41239-023-00408-3) | Texto aberto no editor, com acesso integral indicado | Pendente |
| [10.3390/healthcare11202776](https://doi.org/10.3390/healthcare11202776) | Página HTML do editor aberta | Pendente |
| [10.1093/polsoc/puaf001](https://doi.org/10.1093/polsoc/puaf001) | DOI e referência localizados. Acesso integral não confirmado nesta tentativa | Pendente |
| [10.1016/j.inffus.2023.101896](https://doi.org/10.1016/j.inffus.2023.101896) | Referência localizada. Acesso integral não confirmado nesta tentativa | Pendente |

As tentativas de acesso direto a Europe PMC, Crossref, OpenAlex e PubMed E-utilities neste ambiente terminaram em erro HTTP ou tempo limite. Elas não produziram exportações desta rodada.
