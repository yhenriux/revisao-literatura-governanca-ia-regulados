# Etapa 05 | Fechamento ainda pendente

> **Registro histórico.** A atribuição humana das classificações do piloto e do Lote 01 não está demonstrada por registro. As classificações são preservadas como material assistido, não como adjudicação formal nem como referência humana independente. Ver [auditoria corrente](05_auditoria_triagem.md).

**Escopo executado:** enriquecimento de metadados, priorização computacional integral e auditoria estrutural. Não equivale a leitura qualitativa completa, a triagem formal, nem a decisões verificadas de elegibilidade.

## Reconciliação

7.209 ocorrências de bases + 228 de citações = 7.437 ocorrências. Após as 2.121 remoções da Etapa 04 foram recebidos **5.316 IDs**. A auditoria de pré-triagem vinculou **13 IDs redundantes em 12 grupos de DOI**, conferindo título, autoria, ano e veículo e preservando cada ocorrência. O novo balanço é **7.437 - 2.134 = 5.303 relatos canônicos** para decisão. As 13 remoções são duplicatas, não exclusões científicas. Não se reescreveu o snapshot de origem. No congelamento inicial eram **0 decisões formais, 0 exclusões e 0 encaminhamentos formais**. A Etapa 06 não foi liberada.

## Metadados

Foram examinadas 1057 linhas com pelo menos um alerta inicial, abrangendo todos os 575 alertas de DOI. O procedimento cruza ocorrências da mesma publicação, retornos previamente preservados, respostas Europe PMC e lote PubMed pelo PMID. O DOI só é propagado com vínculo independente suficiente e sem já estar associado a outro relato da base.

| Campo | Ausentes na entrada | Recuperados | Ausentes ou sem confirmação agora |
|---|---:|---:|---:|
| Título | 3 | 1 | 2 |
| Resumo | 515 | 8 | 507 |
| DOI confirmado | 575 | 0 | 575 |

Europe PMC: 288 avaliações por registro com resposta completa e 228 com falha ou incompletude; um registro pode corresponder a mais de uma consulta. Falha de consulta não implica ausência. PubMed inclui recursos de Bookshelf: quando recuperado pelo identificador, o título do recurso não o torna artigo primário elegível. Nenhuma identidade duvidosa foi forçada, e nenhuma linha foi perdida. Foram preservados dossiês por ID e hashes dos arquivos brutos consultados. Resumos originais e revisados não são redistribuídos no repositório público.

**Reconsulta de metadados (04/12/2026).** Foram retentadas 234 cláusulas dos lotes incompletos, sem repetir cláusulas que já tinham resposta completa preservada nem reconsultar registros sem lacuna relevante. As cláusulas corresponderam a 225 relatos canônicos: 78 tiveram pelo menos uma resposta completa e 147 tiveram apenas falhas ou respostas incompletas. Dos 39 lotes, 13 foram completos. Não foi recuperado novo título, resumo ou DOI com vínculo bibliográfico suficiente. Foram preservados recibos, respostas brutas e situação por ID; a base, o piloto e a triagem formal permaneceram inalterados.

## Calibração, processamento e qualidade

Após o processamento inicial, os 30 relatos foram avaliados pelo pesquisador em piloto cego: quatro potenciais, três incertos e 23 exclusões. A [calibração de 5 de dezembro](05_relatorio_calibracao.md) registra a comparação por categoria e os ajustes operacionais. A fila computacional abaixo é um retrato da pré-triagem; o piloto não constitui decisão formal.

As 5.316 linhas foram processadas por regras documentadas para sinalizar evidência textual, lacunas e tipos documentais. Propostas de exclusão exigem DOI confirmado e concordância de tipo entre catálogo e fonte, não ausência de palavras-chave. Indícios de LLM, governança, setor e regime não demonstram inclusão nem substituem análise de sentido do texto. A segunda passagem assistida examinou títulos e trechos de resumos de 12 relatos fora do piloto. A leitura mostrou que revisões secundárias e preprints podiam receber prioridade por força dos termos temáticos; a regra foi ajustada para preservar esses casos como incertos, e capítulos com possível vínculo a anais não recebem proposta de exclusão automática. A matriz guarda as 12 notas e uma amostra reprodutível mais ampla de 98 registros para auditoria. Foram verificados unicidade canônica, cobertura, pré-condições e partições. Não houve segundo avaliador independente.

**Fila de apoio (não é PRISMA):**
- incerto: 4005
- metadados insuficientes: 1045
- duplicata administrativa: 13
- potencialmente elegivel: 62
- piloto cego: 30
- exclusao proposta: 161

## Checklist (24 controles)

- verificado: 11
- parcial: 11
- condicional: 1
- preparado: 1

A auditoria estrutural passou; a leitura científica e a verificação das exclusões continuam abertas. O pesquisador mantém as decisões formais. Para concluir, aplicar o manual calibrado ao primeiro lote formal, revisar as propostas por registro e resolver ou encaminhar os metadados pendentes. Só depois gerar as disposições formais e os encaminhamentos.

[Checklist](05_checklist_final.csv) · [Contagens](05_prisma_atualizado.json) · [Fluxo atual](05_prisma_flow.svg)


## Progresso formal após o Lote 01 · 05/12/2026

O pesquisador devolveu as 50 decisões do primeiro lote. Conferiram-se todos os IDs, metadados de origem e justificativas; não há sobreposição com o piloto. **32 exclusões** (23 CE-05, 8 CE-01 e 1 CE-02); **18 relatos encaminhados para futura leitura integral** (11 potencialmente elegíveis e 7 incertos). São **50/5.303 triados**, com **5.253 ainda sem decisão formal**. Encaminhamento não significa inclusão ou início da Etapa 06. A matriz nominal e a planilha recebida são privadas.
