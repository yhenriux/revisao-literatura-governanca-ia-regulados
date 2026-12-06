# Registro do protocolo e critérios de conclusão — Etapa 02

## R1. Identificador e localização

| Campo | Valor |
|---|---|
| Identificador interno | CGCF-RSL-2026-E02 |
| Data de referência | 03/12/2026, horário de Brasília, ciclo aberto nesse dia |
| Documento de referência | [Protocolo da revisão](02_protocolo_rsl.md) |
| Localização no GitHub | `revisao-2026-12-03/02_protocolo/`; o histórico Git registra a data UTC do commit |
| Registro formal externo | Registrado no OSF em 03/12/2026 às 21h50 de Brasília (04/12 às 00h50 UTC); acesso público confirmado em 06/12/2026 |
| Verificação metodológica final | Prevista após a síntese; não integra a seleção |
| Identificador do OSF | [zv3ar](https://osf.io/zv3ar/overview), DOI [10.17605/OSF.IO/ZV3AR](https://doi.org/10.17605/OSF.IO/ZV3AR) |
| Licença no OSF | CC BY 4.0 |
| Commit de referência do depósito | [`070d1e9`](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/070d1e9b4ff78c3bfbe8f13dcfcdc7653f3f3169) |
| Emendas no GitHub | A03 (cobertura) e A04-01 (marco de início) anteriores à busca; A04-02 (critério DOI) após a identificação em bases e antes da triagem. Emendas publicadas no mesmo registro OSF em 06/12/2026, com a cronologia real e o risco de subcobertura por DOI. O registro original permanece acessível no histórico. |
| Regra de início da busca | Commit público anterior à execução contém protocolo, emenda e consultas; a publicação OSF é relatada separadamente. |
| Execução formal | Iniciada em 04/12/2026 às 01:34:24 UTC (03/12 às 22:34:24 em Brasília), após conferir o [commit público](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/43cfc7825456592dae265dfd4a529538d1e2987a) que fixa o protocolo e as 12 consultas. As 12 rotas em bases foram reconciliadas em 04/12 às 02:03:04 UTC (03/12 às 23:03:04 em Brasília). A rodada contextual de citações também foi executada. Naquele aceite inicial, constavam 7.437 ocorrências, 2.121 duplicações e 5.316 relatos únicos. [Aceite da Etapa 04](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/ca99d97014141a4190b83c1a6b3eb7d204b4b565). A triagem não havia começado naquele aceite; na atualização de 06/12 a recuperação de textos completos estava em andamento, sem corpus final. Para as contagens correntes, consultar o [fluxo reconciliado](../06_elegibilidade/06_prisma_intermediario.json). |

## R2. Preparação para registro prospectivo

Rota preferida: [OSF, template Generalized Systematic Review](https://help.osf.io/article/330-welcome-to-registrations). A escolha do template não corresponde a depósito, pré-registro ou publicação em OSF. O histórico Git documenta o trabalho no mesmo arquivo; um commit não substitui o registro formal.

Antes de depositar, usar a [estratégia formal documentada](03_estrategia_busca.md), conferir elegibilidade e revisar a visibilidade e a licença antes do envio. Identificar explicitamente a revisão anterior e as consultas exploratórias, sem retroagir datas ou chamá-las de busca formal. Registrar o commit de referência, data e identificador atribuídos pelo registro.

## R3. Controle de mudanças e portões

- **Antes do congelamento:** atualizar o protocolo diretamente, sem criar cópias numeradas. Registrar decisões metodológicas relevantes no [log](02_registro_alteracoes.csv).
- **Depois do congelamento:** cada emenda registra commits de referência antes/depois, campo alterado, motivo, data, quem deliberou, estado da coleta/seleção, possibilidade de viés e ação sobre dados já processados. Mudança após acesso aos resultados é desvio ou emenda pós-observação, rotulada e analisada, não regra original. Não sobrescrever snapshots.
- **Condição de execução:** usar as fontes e consultas fixadas no anexo e reconciliar a recuperação integral. A verificação metodológica final incide sobre o processo e os resultados, após a síntese.

## R4. Checklist operacional (37 pontos na ordem de trabalho)

| # | Verificação | Estado | Onde |
|---|---|---|---|
| 01 | Definir e fixar o protocolo de execução | Conferido antes da primeira execução: `43cfc7825456592dae265dfd4a529538d1e2987a` | Protocolo, cabeçalho |
| 02 | Identificar autores, instituições e responsabilidades | Documentado como proposta | Protocolo §1 |
| 03 | Registrar histórico | Documentado | Protocolo §2 |
| 04 | Declarar reconstrução metodológica | Documentado | Protocolo §2 |
| 05 | Definir inclusão | Documentado | Protocolo §3; critérios CI |
| 06 | Definir exclusão | Documentado | Protocolo §§3, 5; critérios CE |
| 07 | Definir desenhos elegíveis | Documentado | Protocolo §3; análise A2 |
| 08 | Definir tipos de publicação | Documentado | Protocolo §3 |
| 09 | Definir idiomas e justificar | Documentado | Protocolo §3 |
| 10 | Definir período | Documentado | Protocolo §§3–4 |
| 11 | Definir setores e contextos elegíveis | Documentado | Protocolo §3; CI-03 |
| 12 | Regrar multidisciplinaridade | Documentado | Protocolo §3 |
| 13 | Tratar preprints, literatura cinzenta e normas | Documentado | Protocolo §3; TR-01 |
| 14 | Tratar revisões secundárias | Documentado | Protocolo §3 |
| 15 | Regrar versões e relatos | Documentado | Protocolo §§3, 5; FL-01 |
| 16 | Identificar retrações e correções | Documentado | Protocolo §3; CE-04 |
| 17 | Definir fontes previstas | Recuperação formal reconciliada na [Etapa 04](../04_identificacao/04_relatorio_reconciliacao.md) | Protocolo §4 |
| 18 | Definir a triagem | Documentado | Protocolo §5 |
| 19 | Prever número e papéis de revisores | Definido: seleção por um pesquisador | Protocolo §§1, 5 |
| 20 | Regrar dúvidas e conflitos | Documentado | Protocolo §5; FL-03 |
| 21 | Avaliar textos completos | Documentado | Protocolo §5 |
| 22 | Tratar textos indisponíveis | Documentado | Protocolo §5; FL-02 |
| 23 | Avaliar qualidade metodológica | Documentado | Plano de análise A2 |
| 24 | Definir o instrumento de extração | Documentado | Plano de análise A1 |
| 25 | Definir desfechos/fenômenos e variáveis | Documentado | Plano de análise A1 |
| 26 | Codificar e categorizar | Documentado | Plano de análise A3 |
| 27 | Estabelecer síntese temática | Documentado | Plano de análise A3 |
| 28 | Definir condições para síntese quantitativa | Documentado, condicional | Plano de análise A4 |
| 29 | Tratar ausência e heterogeneidade | Documentado | Plano de análise A4–A5 |
| 30 | Planejar análises de sensibilidade | Documentado | Plano de análise A5 |
| 31 | Avaliar vieses de relato e confiança | Documentado | Plano de análise A5 |
| 32 | Documentar IA e automação | Documentado | Política de IA I1–I2 |
| 33 | Definir armazenamento e versões | Documentado | Plano de dados D1–D3 |
| 34 | Regrar alterações | Documentado | R3 e CSV de alterações |
| 35 | Declarar financiamento e conflitos | Declarações na seção editorial ou em campos próprios do registro, quando exigidas | Relato editorial |
| 36 | Registrar ou depositar o protocolo | Publicado no OSF com DOI; emendas disponíveis no mesmo registro | R2 |
| 37 | Verificação metodológica final | Após a síntese; não condiciona busca ou depósito | R3 |

A matriz de relato mapeia os subitens do PRISMA-P. A documentação das regras não comprova que a revisão já foi executada.
