# Etapa 06 · Recuperação e elegibilidade em curso

A fila foi aberta com 4.610 relatos da triagem de títulos e resumos: 387 potenciais e 4.223 incertos. A ordem de busca prioriza os 387, sem excluir os incertos. Outros 348 aguardam metadados e oito aguardam retriagem. As 335 exclusões aprovadas em bloco não foram reabertas. Identificador DOC distingue publicação de registro; nenhum identificador de estudo é atribuído antes da adjudicação.

| Indicador intermediário | Número |
|---|---:|
| Relatos na fila inicial | 4.610 |
| Relatos com ao menos uma rota OA indicada pelo catálogo | 3.347 |
| Documentos com tentativa de obtenção acumulada | 3019 |
| Textos obtidos com identidade, versão e condições de acesso registradas | 1951 |
| Relatos com tentativa, ainda sem cópia validada | 1068 |
| Documentos ainda sem tentativa de obtenção | 1.591 |
| Inclusões confirmadas | 0 |

As rodadas de recuperação combinaram [Europe PMC](https://europepmc.org/RestfulWebService), [serviços para desenvolvedores do PMC](https://pmc.ncbi.nlm.nih.gov/tools/developers/) e PDFs públicos, preprints com DOI próprio e páginas editoriais abertas indicadas pelos catálogos arquivados. Consultas complementares por DOI no OpenAlex agregam apenas links quando o título também coincide. Formatos/versões conferidos nesta fase: {'xml': 489, 'pdf': 1300, 'html': 14, 'preprint': 146, 'docx': 1, 'zip': 1}. Preprint recuperado nunca equivale a versão publicada ou a inclusão. Para preprints cuja licença de redistribuição não está demonstrada, uma cópia somente para o acervo de trabalho pode ser preservada quando a versão e a identidade bibliográfica são confirmadas na [API de metadados do arXiv](https://info.arxiv.org/help/api/index.html), o PDF é oferecido publicamente pelo próprio repositório e contém o texto integral. Essas cópias não entram automaticamente no depósito público. Os JATS foram confirmados por DOI, título, autoria, ano, corpo e licença declarada; a versão editorial permanece indicada como pendente quando a fonte não a demonstra. Para PDFs: cabeçalho válido, extração de texto, título, autoria, ano, DOI ou identificador de preprint correspondente, indicador de versão e condição de acesso registrada. Licença de redistribuição exige verificação adicional no documento ou na fonte que controla os direitos. Indícios de correção ou retratação são sinalizados para confirmação no editor, não causam exclusão automática. A análise de elegibilidade fica em pausa, por orientação do pesquisador, até ampliar a recuperação. Uma falha de rota não equivale a texto definitivamente indisponível. Não houve uso de credenciais institucionais, compra ou contorno de acesso. Uma rota marcada como aberta é pista de recuperação, não confirmação de disponibilidade, licença ou versão. Respostas sem validação ficam em aberto. O arquivo de contagens separa os 387 relatos prioritários dos incertos e registra a última conferência de integridade.

A avaliação registra localizador de evidência e distingue proposta assistida da decisão efetiva do pesquisador. Duas notas de leitura dirigida da abertura foram preservadas, sem ampliar essa avaliação na rodada de recuperação: uma revisão de escopo candidata a contexto, e um protótipo para primárias partidárias cujo nexo regulatório ainda precisa ser estabelecido. Nenhuma delas constitui exclusão ou inclusão formal. Só agrupar publicações sob o mesmo identificador de estudo quando desenho, amostra, implantação ou contexto demonstram que é a mesma investigação. Não tratar coincidência de tema como duplicata.

**Corpus histórico:** comparação preliminar com o inventário atual dos 62 relatos históricos, sem forçar reentrada. Seis têm DOI coincidente com título não idêntico; os outros 56 não tiveram correspondência exata por DOI verificado ou título normalizado. Os seis têm títulos históricos abreviados ou variantes; pelo menos dois se apresentam como revisões, um como artigo de opinião e um já tem conflito de identidade assinalado no legado. Ausência de correspondência exata não é evidência de exclusão. A comparação com o corpus final só será possível após as decisões de elegibilidade.

**Fechamento:** ainda faltam recuperação complementar, verificação de versão, leitura individual dos recuperados, decisão do pesquisador, vinculação por estudo e reconciliação final. Não usar meta de quantidade como critério de inclusão. O repositório público contém método, agregados e [textos integrais com redistribuição verificada](06_fulltext/), acompanhados de atribuição. Todas as cópias recuperadas permanecem no acervo privado de trabalho; materiais com direitos restritos ou inconclusivos, identificadores internos e registros brutos não são publicados.

[Contagens intermediárias](06_prisma_intermediario.json) · [Fluxo](06_prisma_flow.svg) · [Checklist](06_checklist.csv)

### Continuidade do registro de tentativas

Na retomada de 8 de dezembro de 2026, às 14h16 UTC, o ambiente retomou um ponto de controle anterior ao corte já publicado às 13h47 UTC. As três cópias afetadas foram revalidadas: duas nas fontes institucionais e uma pelo hash do pacote público imutável. O [primeiro corte após a retomada](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/ab660dc5930acca62c20a7ead7b81f0ac6aa834d) contabilizou **3.494 recibos disponíveis**; os **3.498** do [corte anterior](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/689c7bb4c92c4770eac2c9193eda0602e59dbbdd) permanecem como observação histórica. Os totais não devem ser somados. Recibos não recuperados não foram reconstruídos por inferência. Os cortes seguintes contam apenas os recibos efetivamente auditáveis no ponto de controle correspondente.

Em 9 de dezembro, o ambiente também voltou a um ponto anterior ao [corte publicado às 19h19 UTC](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/409870f9813d24ad1c2a00937f37fb9e101d475a), com **4.422 recibos**. Duas cópias foram recuperadas novamente nas fontes e a cobertura de 1.532 cópias foi restabelecida. O corte local de 19h47 UTC contém **4.420 recibos**, incluindo novas verificações; os registros originais ausentes não foram recriados. Esses cortes de tentativas não são aditivos.

Em 10 de dezembro, na janela de 01h15 UTC, o ambiente retomou de um ponto anterior ao [corte de 00h46 UTC](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/abc58da3354537e372fa0e24c41e5525c997a203). Uma cópia foi recuperada novamente pela mesma fonte aberta e revalidada. A cobertura de 1.534 cópias foi restabelecida. O corte público preserva 4.467 recibos históricos; o corte revalidado de 01h15 UTC tem 4.465 recibos disponíveis, incluindo as novas tentativas. Esses totais não são aditivos, e os recibos originais ausentes não foram reconstruídos.

Em 10 de dezembro, na janela de 06h45 UTC, o ambiente retomou o corte local de 05h47 UTC (1.542 cópias e 4.500 recibos), anterior ao [corte público de 06h18 UTC](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/c6c86552d08f3400aad88ed3080be406bf1e63ba). Duas cópias foram baixadas novamente das fichas oficiais e revalidadas, sem aumento líquido de cobertura. O corte local de 06h48 UTC registra 1.544 cópias, 79 leituras, 4.507 recibos e 2.987 relatos pendentes. Os arquivos e recibos locais são desta rodada; não representam preservação dos recibos originais. O manuscrito de Bisbee foi preservado somente como pista, pois a identidade com a entrada OSF não foi demonstrada.

O [corte de 17h17 UTC](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/068e2b1123a94db9f7c722f2f8b9c4c65c195e77) documenta a reposição de quatro cópias recuperadas no corte de 16h47. Às 17h45 UTC o ambiente retomou novamente o mesmo ponto anterior, de 16h17. As quatro cópias foram obtidas novamente nas fontes oficiais e revalidadas. O corte seguinte inclui uma nova cópia distinta, da Universidad de La Laguna. Os recibos dos cortes não são aditivos.

Na retomada de 10 de dezembro às 19h15 UTC, quatro cópias foram restauradas do checkpoint privado e revalidadas sem nova consulta HTTP. Uma quinta cópia foi reposta pela fonte pública, com SHA-256 idêntico. Uma nova cópia foi confirmada em anais institucionais. O corte auditado contém 4.636 recibos, incluindo os quatro eventos locais; não somar contagens de cortes diferentes.

Às 19h45 UTC, a nuvem retomou o mesmo checkpoint anterior de 16h17. Quatro cópias foram restauradas localmente e duas foram repostas em fontes abertas, com hashes idênticos aos cortes anteriores. Um novo documento de trabalho foi conferido. Os quatro eventos locais não representam consultas HTTP e os cortes não são aditivos.

Em 11 de dezembro às 01h15 UTC, o ambiente retomou o corte local de 00h17 UTC, com 1.632 cópias e 4.672 recibos, anterior ao [corte público de 00h47 UTC](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/a9d16f5eb1fb31d4bd3ef7237bd4d51dc7c78b2e). Cinco cópias foram restauradas com SHA-256 idêntico a partir dos PDFs do acervo local, e outras três foram verificadas pela primeira vez. As oito verificações usaram bytes já disponíveis e não foram novas consultas HTTP. O novo corte registra 4.680 recibos auditados; os totais não são aditivos.

Às 01h45 UTC de 11 de dezembro, a retomada voltou novamente ao corte local de 00h17 UTC. Oito cópias foram restauradas com SHA-256 idêntico ao do [corte de 01h16 UTC](https://github.com/yhenriux/revisao-literatura-governanca-ia-regulados/commit/a2406e59bdbeebbc91d69be5cfe399283818c05a), e outras duas foram verificadas pela primeira vez. As dez verificações usaram arquivos locais, sem novas consultas HTTP. Os 4.682 recibos auditados não se somam a cortes anteriores.

Em 11/12. às 02h15 UTC. o computador voltou ao mesmo ponto de controle anterior. Dez cópias foram restauradas com SHA-256 idêntico e três novos textos foram confirmados a partir de PDFs já recebidos. confrontados com as fichas oficiais. Essas verificações não são novos downloads. O corte auditado contém 4.686 recibos; não some os cortes.

Em 11/12 às 13h15 UTC, o ambiente voltou ao corte das 12h18 UTC (4.754 recibos), anterior ao corte das 12h47 UTC (4.759 recibos). Uma cópia foi recuperada novamente da mesma fonte pública e conferida pelo SHA-256 idêntico, sem aumento líquido da cobertura. Os recibos ausentes não foram retrodatados ou reconstruídos. Os totais de cortes não são aditivos.

Em 11/12 às 13h45 UTC houve novo retorno ao corte das 12h18 UTC. A mesma cópia foi reposta e validada, sem aumentar a cobertura. O corte publicado às 13h16 UTC preserva a contagem anteriormente auditada. As contagens atuais consideram somente os recibos disponíveis, sem retrodatação nem soma entre cortes.

Em 11/12 às 14h16 UTC, o ambiente voltou novamente ao ponto das 12h18 UTC. A mesma cópia foi reposta sem aumento líquido. O Zenodo foi consultado após o fim da espera anterior e voltou a redirecionar sem oferecer conteúdo verificável, iniciando nova espera só para essa fonte.

- 11/12, corte revalidado às 19h48 UTC: o ambiente retomou os 4.780 recibos de 18h48, ante 4.782 no corte público anterior. A nova consulta à fonte editorial repôs a mesma cópia, com SHA-256 idêntico e sem recontagem. O corte atual tem 4.781 recibos; os ausentes não foram inferidos.

- 11/12. retomada das 20h15 UTC: uma cópia foi reposta com o mesmo SHA-256. sem aumento de cobertura. Uma nova tentativa no Zenodo. após a espera. redirecionou sem texto verificável. O corte revalidado contém 4.783 recibos. Recibos originais ausentes não foram reconstruídos; não some os cortes.

- 11/12, retomada da janela das 21h15 UTC: o ambiente retomou os 4.780 recibos de 18h48. Uma cópia foi reposta com o mesmo SHA-256 e duas rotas editoriais retornaram HTTP 403. O corte seguinte tem 4.783 recibos, mas não é idêntico ao corte público anterior: os recibos originais ausentes não foram recriados. A cobertura não aumentou e os cortes não são aditivos.

- 11/12, retomada da janela das 21h45 UTC: uma cópia foi reposta com o mesmo SHA-256. Três novas tentativas registram bloqueio editorial, erro na prévia ou acesso apenas ao resumo. O corte auditado tem 4.784 recibos sem recontar a cópia. Os recibos originais ausentes não foram recriados e os cortes não são aditivos.

- 11/12, retomada da janela das 22h15 UTC: uma cópia foi reposta com o mesmo SHA-256 e uma nova cópia editorial, disponibilizada pela coautora com permissão declarada da editora, foi validada no acervo de trabalho. O corte auditado tem 4.783 recibos frente a 4.784 no corte público anterior; os recibos ausentes não foram reconstruídos. Os cortes não são aditivos.

- 11/12, retomada da janela das 23h45 UTC: duas cópias foram repostas com SHA-256 idêntico, sem aumento líquido. Um preprint com DOI distinto foi conferido em repositório público; sem licença de redistribuição, ficou apenas no acervo de trabalho. O corte contém 4.786 recibos verificáveis; os recibos históricos ausentes não foram reconstruídos. Os cortes não são aditivos.

- 12/12, retomada da janela das 00h15 UTC: três cópias foram repostas com o mesmo SHA-256, sem recontagem. Uma nova cópia de capítulo, disponibilizada em postagem pública por coautores, foi conferida. Sem licença de redistribuição, ficou no acervo de trabalho. O corte tem 4.786 recibos verificáveis. Recibos históricos ausentes não foram reconstruídos e os cortes não são aditivos.

- 12/12, retomada da janela das 00h45 UTC: quatro cópias foram repostas com SHA-256 idêntico. Uma nova leitura integral foi verificada no HTML da editora, incluindo corpo, referências e figuras, sem PDF no acervo. O corte tem 4.786 recibos verificáveis; recibos históricos ausentes não foram reconstruídos e os cortes não são aditivos.

- 12/12, janela das 01h45 UTC: uma cópia integral de preprint foi confirmada na rota pública da editora. Não há autorização de redistribuição; a cópia ficou no acervo de trabalho. O corte contém 4.791 recibos verificáveis. Recuperação não equivale a elegibilidade. Os cortes não são aditivos.

- 12/12, janela das 02h15 UTC: uma cópia integral de manuscrito foi validada em repositório universitário, com o DOI da versão publicada na capa. A cópia ficou no acervo de trabalho, sem licença confirmada para redistribuição. Uma rota do Zenodo voltou a redirecionar sem entregar texto integral; a pausa foi aplicada só à fonte. O corte contém 4.793 recibos verificáveis e não é aditivo.

- 12/12, janela das 02h45 UTC: uma cópia integral de trabalho de conferência foi validada a partir de publicação pública de um coautor. Sem licença confirmada de redistribuição, permaneceu no acervo de trabalho. O corte contém 4.795 recibos verificáveis e não é aditivo.

- 12/12, janela das 03h15 UTC: um preprint foi recuperado pela interface de acesso público da editora e verificado integralmente. O PDF permaneceu no acervo de trabalho por restrição de redistribuição. O corte contém 4.796 recibos verificáveis e não é aditivo. Nenhuma decisão de elegibilidade.

- 12/12, janela das 04h45 UTC: um manuscrito aceito foi validado em repositório universitário, com DOI na capa. A versão recuperada tem licença CC BY-NC 4.0 e ficou no acervo de trabalho pelo critério de depósito público adotado. O corte contém 4.802 recibos verificáveis e não é aditivo. Nenhuma decisão de elegibilidade.

- 12/12, janela das 05h15 UTC: um preprint foi conferido pela rota pública da editora e guardado apenas no acervo de trabalho por restrição de redistribuição. O corte contém 4.804 recibos verificáveis e não é aditivo. Nenhuma decisão de elegibilidade.

- 12/12, janela das 05h45 UTC: uma prova editorial foi conferida por meio da página pública de uma instituição dos autores. Sem licença de redistribuição confirmada, permaneceu no acervo de trabalho. O corte contém 4.805 recibos verificáveis e não é aditivo. Não houve decisão de elegibilidade.

- 12/12, janela das 06h15 UTC: mais um preprint foi conferido pela opção de acesso público oferecida pela editora. Apenas a cópia de trabalho foi conservada, sem redistribuição. O corte contém 4.806 recibos verificáveis e não é aditivo. Não houve decisão de elegibilidade.

- 12/12, janela das 07h45 UTC: um manuscrito aceito foi validado a partir de cópia pública depositada pelo autor. A cópia ficou no acervo de trabalho por falta de licença de redistribuição confirmada. O corte contém 4.813 recibos verificáveis e não é aditivo. Não houve decisão de elegibilidade.

- 12/12, janela das 09h45 UTC: uma cópia de preprint foi validada pela opção pública da editora e mantida apenas no acervo de trabalho, sem redistribuição. O corte contém 4.822 recibos verificáveis e não é aditivo. Não houve decisão de elegibilidade.

Em 12/12 às 10h17 UTC, um novo preprint foi recuperado na página pública do editor, conferido integralmente e preservado apenas no acervo de trabalho, sem licença de redistribuição pública. O corte auditado contém 4.823 recibos; os totais de cortes não são aditivos. A recuperação não decide a elegibilidade.

Em 12/12, na retomada das 20h15 UTC, o ambiente voltou a um ponto local com 4.854 recibos e a mesma cobertura do corte público anterior. As tentativas sem texto feitas nas verificações intermediárias não foram reconstruídas. Três novas cópias foram conferidas nas versões registradas em repositório acadêmico e mantidas apenas no acervo de trabalho, sem licença inequívoca de redistribuição. Os cortes não são aditivos e recuperar um texto não decide sua elegibilidade.

- **12/12, 20:45 UTC:** o ambiente retomou o corte de 18:48 UTC (4.854 recibos). Três cópias anteriormente conferidas foram restauradas por SHA-256, sem recontagem. O novo corte tem 4.858 recibos e uma recuperação inédita. Os 4.860 recibos do corte público anterior permanecem documentados, sem reconstrução nem soma entre cortes.

- **12/12, 21:15 UTC:** o ambiente retomou o corte de 18:48 UTC (4.854 recibos). Quatro cópias já conferidas foram restauradas por SHA-256, sem recontagem, e quatro recuperações inéditas foram verificadas. O novo corte contém 4.862 recibos, não aditivos.

- **12/12, 21:45 UTC:** o corte restaurado tinha 4.854 recibos. Oito cópias já conferidas foram repostas sem recontagem, e 2 novas foram verificadas. O novo corte tem 4864 recibos; os cortes não são somados.

- **12/12, 22:15 UTC:** o corte restaurado tinha 4.854 recibos. Dez cópias já conferidas foram repostas sem recontagem, e 2 novas foram verificadas. O novo corte tem 4866 recibos; os cortes não são somados.

- **12/12, 22:45 UTC:** o corte restaurado tinha 4.854 recibos. Doze cópias já conferidas foram repostas sem recontagem, e três novas foram verificadas. O novo corte tem 4869 recibos; os cortes não são somados.

- **12/12, 23:15 UTC:** o corte restaurado tinha 4.854 recibos. Quinze cópias conferidas foram repostas, sem recontagem; 3 novas foram verificadas. O novo corte tem 4872 recibos; os cortes não são somados.

- **12/12, 23:45 UTC:** o corte restaurado tinha 4.854 recibos. Dezoito cópias conferidas foram repostas, sem recontagem; uma nova foi verificada. O novo corte tem 4873 recibos; os cortes não são somados.

- **13/12, 00:15 UTC:** o corte restaurado tinha 4.854 recibos. Dezenove cópias conferidas foram repostas, sem recontagem; uma nova foi verificada. O novo corte tem 4874 recibos; os cortes não são somados.

No corte auditado de 2026-12-13T00:48:55.677241+00:00, o ambiente retomou a base com 4.854 recibos; 20 cópias foram restauradas por integridade do original conferida por SHA-256, sem recontagem. Duas novas cópias levaram o corte a 4.876 recibos, 1.726 cópias e 81 leituras integrais sem cópia. São cortes não aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T01:17:14.866953+00:00, a base retomada tinha 4.854 recibos. O corte atual tem 4.880, após 22 restaurações conferidas pelo SHA-256 do original, sem recontagem, duas novas cópias e duas tentativas que não produziram texto confirmado. São 1.728 cópias e 81 leituras integrais sem cópia. Os cortes não são aditivos. Nenhuma decisão de elegibilidade decorre da recuperação.

No corte auditado de 2026-12-13T01:47:59.797821+00:00, a base local retomada tinha 4.854 recibos. O corte atual tem 4.886, após 24 restaurações sem recontagem (23 com SHA-256 idêntico e uma com a mesma versão do preprint revalidada em PDF com bytes diferentes), uma nova cópia e sete tentativas sem texto confirmado. São 1.729 cópias verificadas e 81 leituras integrais sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T02:18:33.765992+00:00, a retomada preservou os 4.886 recibos do corte anterior. Foram adicionados quatro recibos: uma nova cópia validada e três tentativas sem texto confirmado, uma delas pelo supervisor. Total: 4.890 recibos, 1.730 cópias e 81 leituras integrais sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T02:49:12.439389+00:00, os 4.890 recibos anteriores foram preservados. Foram adicionados três recibos: uma cópia integral verificada e duas tentativas sem texto confirmado. Total: 4.893 recibos, 1.731 cópias e 81 leituras integrais sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T03:17:01.037742+00:00, os 4.893 recibos anteriores foram preservados. Foi confirmada uma nova cópia integral, mantida no acervo de trabalho sem depósito público por falta de licença de redistribuição demonstrada. Total: 4.894 recibos, 1.732 cópias e 81 leituras integrais sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T03:46:48.411614+00:00, os 4.894 recibos anteriores foram preservados. Duas rotas adicionais não forneceram texto: uma exigia autodeclaração profissional e a outra indicava embargo. Total: 4.896 recibos. Mantiveram-se 1.732 cópias e 81 leituras sem cópia. Restrições de uma rota não encerram a busca nem implicam exclusão.

No corte auditado de 2026-12-13T04:16:50.089030+00:00, os 4.896 recibos anteriores foram preservados e foram registradas duas verificações sem acesso integral: uma página do periódico indisponível nesta sessão e um item indicado nos anais como resumo. Total: 4.898 recibos. Mantiveram-se 1.732 cópias e 81 leituras sem cópia. Nenhuma alteração de elegibilidade.

No corte auditado de 2026-12-13T04:45:47.360507+00:00, os 4.898 recibos anteriores foram preservados e foram registradas três verificações: uma cópia integral confirmada e duas rotas sem acesso integral. Total: 4.901 recibos, 1.733 cópias e 81 leituras sem cópia. Recuperar o texto não implica inclusão.

No corte auditado de 2026-12-13T05:16:40.757171+00:00, os 4.901 recibos anteriores foram preservados e uma nova cópia integral foi confirmada com SHA-256 da fonte. Total: 4.902 recibos, 1.734 cópias e 81 leituras sem cópia. Recuperar o texto não implica inclusão.

No corte auditado de 2026-12-13T05:46:00.626466+00:00, os 4.902 recibos anteriores foram preservados e uma nova cópia integral foi confirmada com SHA-256 da fonte. Total: 4.903 recibos, 1.735 cópias e 81 leituras sem cópia. Recuperar o texto não implica inclusão.

No corte auditado de 2026-12-13T06:15:05.643957+00:00, os 4.903 recibos anteriores foram preservados e foram registradas duas verificações sem acesso integral: um resumo e uma resposta sem conteúdo. Total: 4.905 recibos, com 1.735 cópias e 81 leituras sem cópia preservadas. Nenhuma alteração de elegibilidade.

No corte auditado de 2026-12-13T06:45:01.940394+00:00, os 4.905 recibos anteriores foram preservados. Duas rotas novas não forneceram texto integral, uma por bloqueio de acesso e outra por resposta sem conteúdo. Total: 4.907 recibos, 1.735 cópias e 81 leituras sem cópia. Nenhuma alteração de elegibilidade.

No corte auditado de 2026-12-13T07:48:18.210799+00:00, a retomada local preservou 4.905 dos 4.907 recibos do corte público anterior. Dois recibos de rotas sem sucesso não reapareceram após a retomada; nenhuma cópia foi perdida. Uma nova tentativa sem acesso integral e uma nova cópia validada adicionaram dois recibos ao corte atual, que fecha em 4.907 recibos, 1.736 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T08:18:27.194399+00:00, os 4.907 recibos do corte anterior foram preservados. O novo corte registra duas cópias integrais confirmadas, uma com licença de redistribuição, e uma tentativa sem acesso integral. Total: 4.910 recibos, 1.738 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T08:45:52.510176+00:00, todos os 4.910 recibos anteriores foram preservados. Uma nova cópia integral foi confirmada e mantida no acervo de trabalho, sem redistribuição; outra rota não forneceu texto verificável. Total: 4.912 recibos, 1.739 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T09:16:02.985311+00:00, os 4.912 recibos anteriores foram preservados. Duas cópias integrais foram verificadas, uma com depósito público. Total: 4.914 recibos, 1.741 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T09:48:12.392235+00:00, os 4.914 recibos anteriores foram preservados. Duas cópias integrais foram verificadas, uma com depósito público. Total: 4.916 recibos, 1.743 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T10:15:50.017512+00:00, os 4.916 recibos anteriores foram preservados. Duas cópias integrais foram verificadas, uma com depósito público. Total: 4.918 recibos, 1.745 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T10:45:46.685849+00:00, os 4.918 recibos anteriores foram preservados. Duas cópias integrais foram verificadas, uma com depósito público. Total: 4.920 recibos, 1.747 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T11:17:31.840586+00:00, os 4.920 recibos anteriores foram preservados. Duas cópias integrais foram verificadas, uma com depósito público. Total: 4.922 recibos, 1.749 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T11:45:03.404655+00:00, os 4.922 recibos anteriores foram preservados. Duas cópias integrais foram verificadas, uma com depósito público. Total: 4.924 recibos, 1.751 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T12:18:44.213406+00:00, os 4.924 recibos anteriores foram preservados. Duas cópias integrais foram verificadas e mantidas no acervo de trabalho, sem redistribuição. Total: 4.926 recibos, 1.753 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T12:45:30.052085+00:00, a retomada local reteve 4.924 dos 4.926 recibos anteriores. As duas cópias do último corte foram restauradas por SHA-256 idêntico com novos recibos de recuperação, sem recontagem de ganho. Uma cópia inédita foi verificada e mantida no acervo de trabalho, sem redistribuição. Total: 4.927 recibos, 1.754 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T13:15:59.790621+00:00, a retomada local reteve 4.924 dos 4.927 recibos anteriores. Três cópias foram restauradas por SHA-256 idêntico, com recibos desta recuperação e sem recontagem de ganho. Uma cópia nova foi confirmada e mantida sem redistribuição. Total: 4.928 recibos, 1.755 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T13:47:15.003755+00:00, a retomada local reteve 4.924 dos 4.928 recibos anteriores. Quatro cópias foram restauradas por SHA-256 idêntico, com recibos desta recuperação e sem recontagem de ganho. Uma cópia nova foi conferida, com licença de redistribuição documentada. Total: 4.929 recibos, 1.756 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T14:17:45.855122+00:00, a retomada local reteve 4.924 dos 4.929 recibos anteriores. Cinco cópias foram restauradas por SHA-256 idêntico, com novos recibos e sem dupla contagem. Uma cópia nova foi conferida com licença de redistribuição. Uma tentativa do Zenodo terminou em HTTP 302 sem texto validado, mantendo apenas essa fonte em espera. Total: 4.931 recibos, 1.757 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T14:46:37.316840+00:00, a retomada local reteve 4.924 dos 4.931 recibos anteriores. Seis cópias foram restauradas por SHA-256 idêntico, com novos recibos e sem dupla contagem. O recibo da tentativa negativa do Zenodo não foi recuperado após a reversão; preservaram-se a informação do corte anterior e o intervalo de espera, sem reproduzir a tentativa nem recriar seu recibo. Uma cópia nova foi conferida com licença de redistribuição. Total local: 4.931 recibos, 1.758 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T15:17:51.600226+00:00, a retomada local reteve 4.924 dos 4.931 recibos anteriores. Sete cópias foram restauradas por SHA-256 idêntico, com novos recibos e sem dupla contagem. Um novo original licenciado foi conferido. Total local: 4.932 recibos, 1.759 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T15:48:04.507158+00:00, a retomada local reteve 4.924 dos 4.932 recibos anteriores. Oito cópias foram restauradas por SHA-256 idêntico, com novos recibos e sem dupla contagem. Um novo original licenciado foi conferido. Total local: 4.933 recibos, 1.760 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T16:18:04.840337+00:00, a retomada local reteve 4.924 dos 4.933 recibos anteriores. Nove cópias foram restauradas por SHA-256 idêntico, com novos recibos e sem dupla contagem. Quatro novos originais com licença de redistribuição foram conferidos. Total local: 4.937 recibos, 1.764 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T16:47:42.165614+00:00, a retomada local reteve 4.924 dos 4.937 recibos anteriores. Treze cópias foram restauradas por SHA-256 idêntico, com novos recibos e sem dupla contagem. Uma nova cópia foi conferida e mantida no acervo de trabalho. Houve quatro tentativas sem texto validado, três redirecionamentos de identificação e uma restrição de acesso. Total local: 4.942 recibos, 1.765 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T17:18:44.783445+00:00, a retomada local reteve 4.924 dos 4.942 recibos anteriores. Catorze cópias foram restauradas por SHA-256 idêntico, com novos recibos e sem dupla contagem. Os quatro recibos negativos do corte anterior não retornaram com a reversão; conservaram-se os registros no relatório anterior, sem recriar recibos. Três rotas de PDF do editor voltaram sem texto validado, mas os três originais com licença foram recuperados pelo repositório público da NLM. Total local: 4.944 recibos, 1.768 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T17:49:19.190233+00:00, a retomada local reteve 4.924 dos 4.944 recibos anteriores. Dezessete cópias foram restauradas por SHA-256 idêntico, sem dupla contagem. Três recibos de rotas negativas do corte anterior não foram restabelecidos e ficaram documentados naquele corte. Duas cópias integrais novas foram confirmadas na NLM e mantidas no acervo de trabalho. Seis tentativas não forneceram relato integral: quatro retornaram apenas material de congresso e duas listagens não contavam com arquivos para o identificador. Total local: 4.949 recibos, 1.770 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T18:18:22.649831+00:00, a retomada local reteve 4.924 dos 4.949 recibos anteriores. Dezenove cópias foram restauradas por SHA-256 idêntico, sem dupla contagem. Seis recibos negativos do corte anterior não foram restaurados e permanecem documentados naquele corte. Foram confirmados dois novos originais com licença de redistribuição, e quatro consultas de inventário não retornaram arquivo para os identificadores. Total local: 4.949 recibos, 1.772 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T18:47:58.700958+00:00, a retomada local reteve 4.924 dos 4.949 recibos anteriores. Vinte e uma cópias foram restauradas por SHA-256 idêntico, sem dupla contagem. Quatro consultas sem recuperação ficaram documentadas no corte anterior e seus recibos não foram recriados. Dois novos manuscritos em XML da NLM foram conferidos e mantidos no acervo de trabalho, sem redistribuição. Em um deles o corpo e a tabela estão presentes, mas imagens e suplementos externos não integram o XML. Das quatro novas tentativas sem texto validado, três inventários não enumeraram arquivos e um retorno tinha título incompatível. Total local: 4.951 recibos, 1.774 cópias textuais e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T19:17:22.549166+00:00, a retomada local reteve 4.924 dos 4.951 recibos anteriores. Vinte e três cópias foram restauradas por SHA-256 idêntico, sem dupla contagem. Quatro negativas do corte anterior permanecem descritas no histórico, sem recriação dos recibos. Dois novos manuscritos em XML da NLM foram conferidos pela identidade bibliográfica, pelo corpo, pelas tabelas e pelas referências. Figuras e suplementos externos não integram os exemplares XML; as cópias permanecem no acervo de trabalho, sem redistribuição. Houve cinco novas tentativas sem validação: três inventários sem arquivos e dois acessos que não forneceram corpo verificável. Total local: 4.954 recibos, 1.776 cópias e 81 leituras sem cópia. Os cortes não são aditivos. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T19:45:05.226309+00:00, o ambiente reteve os 4.954 recibos anteriores e o acervo verificado. O supervisor foi retomado sem necessidade de restaurar cópias. Um novo manuscrito XML da NLM foi conferido e preservado sem redistribuição; contém corpo, tabelas e referências, sem as figuras externas. Três inventários não enumeraram arquivos. Total local: 4.958 recibos, 1.777 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T20:17:47.306160+00:00, a retomada preservou os 4.958 recibos do corte anterior. Uma cópia de pré-publicação, no DOI exato e com licença CC BY 4.0, foi conferida sem substituição pela edição posterior. Houve seis tentativas sem novo texto validado: quatro identificadores da NLM descreviam edições com DOI diferente, uma página de destino da UBC exibiu verificação de navegador, e o Zenodo voltou a redirecionar; apenas esta fonte ficou em espera até 2026-12-14T02:17:36Z. Total local: 4.965 recibos, 1.778 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T20:47:13.436845+00:00, o ambiente preservou os 4.965 recibos anteriores. Foi conferida uma pré-publicação com DOI exato, 11 páginas e licença CC BY 4.0; a edição editorial citada no PDF não substituiu a pré-publicação. Total local: 4.966 recibos, 1.779 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T21:22:42.835284+00:00, foram preservados os 4.966 recibos anteriores. Uma pré-publicação foi recuperada no DOI exato, com 17 páginas e licença CC BY 4.0. Uma rota para outro relato redirecionou e expirou no destino, sem cópia conferida. Total local: 4.968 recibos, 1.780 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T21:46:49.988286+00:00, foram preservados os 4.968 recibos anteriores. Um exemplar editorial CC BY 4.0 foi verificado para um registro cujo repositório declara a equivalência exata entre os dois DOIs no DataCite. Ambos os identificadores foram preservados, sem contar outro relato. Outra página não forneceu texto verificável. Total local: 4.970 recibos, 1.781 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T22:17:50.636777+00:00, foram preservados os 4.970 recibos anteriores. Uma pré-publicação de 17 páginas com licença CC BY 4.0 foi recuperada pelo link da página oficial da versão exata, após o insucesso anterior de outra rota. Duas fontes não forneceram cópia verificável. Total local: 4.973 recibos, 1.782 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T22:48:05.743844+00:00, foram preservados os 4.973 recibos anteriores. Duas pré-publicações foram recuperadas e verificadas no DOI exato, com referências e licença CC BY 4.0. Um terceiro PDF com citações numeradas, mas sem a lista de referências, ficou para auditoria, sem contar como cópia integral. Total local: 4.976 recibos, 1.784 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T23:17:45.661004+00:00, foram preservados os 4.976 recibos anteriores. Três pré-publicações foram conferidas no DOI e na versão exatos, com referências e licença CC BY 4.0. Um suplemento indicado pelo original permanece externo ao PDF. Total local: 4.979 recibos, 1.787 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-13T23:48:32.965809+00:00, foram preservados os 4.979 recibos anteriores. Cinco conexões para três registros terminaram sem resposta HTTP do destino, sem evidência de indisponibilidade definitiva. Nenhuma nova cópia foi contabilizada. Total local: 4.984 recibos, 1.787 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T00:17:00.219982+00:00, a retomada preservou os 4.984 recibos anteriores. Um exemplar editorial foi verificado em repositório institucional público e mantido no acervo de trabalho porque a licença de redistribuição não foi confirmada no original. Três PDFs continham resumos agrupados de evento, e um link do editor retornou restrição. Total local: 4.989 recibos, 1.788 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T00:45:14.772320+00:00, foram retidos 4.984 dos 4.989 recibos anteriores. Um exemplar foi restaurado por SHA-256 idêntico, sem dupla contagem. As quatro tentativas negativas anteriores permanecem no histórico e não tiveram seus recibos recriados. Uma nova pré-publicação com DOI exato e licença CC BY 4.0 foi verificada; duas páginas de editor retornaram restrição. Total local: 4.988 recibos, 1.789 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T01:17:09.618651+00:00, foram retidos 4.984 dos 4.988 recibos do corte anterior. Dois exemplares foram restaurados por SHA-256 idêntico, sem dupla contagem; os dois recibos negativos anteriores continuam documentados no histórico. Duas novas pré-publicações foram conferidas no DOI exato, com licença CC BY 4.0. Um arquivo suplementar indicado no original é externo ao PDF. Total local: 4.988 recibos, 1.791 cópias e 81 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T01:47:03.520941+00:00, a retomada reteve 4.984 de 4.988 recibos. Três cópias anteriores foram restauradas por SHA-256 idêntico. A quarta não foi restaurada nesta sessão; o texto seguiu verificável para leitura pública pela página do editor. Dois outros artigos ficaram disponíveis para leitura pública pela versão HTML do editor, sem cópia salva. Quatro requisições de cópia retornaram HTTP 403. Total local: 4.991 recibos, 1.790 cópias e 84 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T02:17:52.296826+00:00, a retomada reteve 4.984 de 4.991 recibos. Três cópias foram restauradas por SHA-256 idêntico e três leituras públicas foram restabelecidas, sem dupla contagem. Um pré-registro em PDF foi recuperado no OSF, com DOI vinculado, hashes correspondentes e licença CC BY 4.0. Um protocolo em Markdown e um artigo no índice público de repositório ficaram disponíveis para leitura, sem integrar o acervo auditado de cópias. Seis tentativas não forneceram novo arquivo validado. O Zenodo voltou a redirecionar e ficou em espera, somente nessa fonte, até 08:17:40 UTC. Total local: 4.994 recibos, 1.791 cópias e 86 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T02:48:14.534708+00:00, a retomada reteve 4.984 dos 4.994 recibos do corte anterior. Quatro cópias foram restauradas dos pacotes públicos já auditados, por SHA-256 idêntico, e cinco leituras públicas anteriores foram restabelecidas sem dupla contagem. Dois textos editoriais adicionais ficaram disponíveis para leitura. Uma página de repositório respondeu HTTP 202, sem cópia validada. O prazo de espera do Zenodo foi preservado, sem repetir a consulta anterior. Total local: 4.989 recibos, 1.791 cópias e 88 leituras sem cópia auditada. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T03:16:53.335588+00:00, foram retidos 4.984 dos 4.989 recibos anteriores. Quatro cópias foram restauradas por SHA-256 idêntico e sete leituras anteriores foram restabelecidas. Duas leituras adicionais foram verificadas no índice público. Uma consulta a inventário não encontrou arquivo e uma rota de download respondeu HTTP 403. Total local: 4.990 recibos, 1.791 cópias e 90 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T03:47:31.654737+00:00, foram retidos 4.984 dos 4.990 recibos anteriores. Quatro cópias foram restauradas por SHA-256 idêntico e nove leituras anteriores foram restabelecidas. Uma leitura adicional foi verificada no texto editorial indexado. O exemplar institucional tem acesso restrito, sem download ou licença atribuída. Total local: 4.988 recibos, 1.791 cópias e 91 leituras sem cópia. A recuperação não implica inclusão.

No corte auditado de 2026-12-14T04:16:02.291988+00:00, foram retidos 4.984 dos 4.988 recibos anteriores. Quatro cópias foram restauradas por SHA-256 idêntico e dez leituras anteriores foram restabelecidas. Um editorial adicional foi verificado no PDF indexado, sem cópia auditada. Total local: 4.988 recibos, 1.791 cópias e 92 leituras sem cópia. A recuperação não implica inclusão.

**14/12/2026, 04h47 UTC:** a retomada preservou 4.984 recibos e restaurou quatro cópias de SHA-256 idêntico. Duas novas consultas não produziram arquivo validado. A verificação de um texto integral acessível no PMC elevou as leituras sem cópia a 93. O corte contém 1.791 cópias, 4.990 recibos e nenhuma nova decisão de elegibilidade.

**14/12/2026, 05h16 UTC:** a retomada preservou 4.984 recibos e restaurou quatro cópias de SHA-256 idêntico. Dois recibos negativos do corte anterior não estavam no ambiente retomado; seu registro agregado permanece no histórico. Foi conferida uma nova cópia editorial em acervo privado, sem novo depósito público. O corte contém 1.792 cópias, 93 leituras sem cópia e 4.989 recibos; não houve decisão de elegibilidade.

**14/12/2026, 05h46 UTC:** a retomada preservou 4.984 recibos e restaurou cinco originais com o SHA-256 anterior. Uma nova cópia editorial integral foi conferida e mantida no acervo privado. O corte contém 1.793 cópias, 93 leituras sem cópia e 4.990 recibos. Não houve depósito público adicional ou decisão de elegibilidade.

**14/12/2026, 06h17 UTC:** a retomada preservou 4.984 recibos e restaurou seis originais pelo SHA-256 anterior. Uma nova cópia editorial em CC BY 4.0 foi conferida e depositada sem alteração, com crédito e licença. O corte contém 1.794 cópias, 93 leituras sem cópia e 4.991 recibos, sem decisão de elegibilidade.

**14/12/2026, 06h45 UTC:** a retomada preservou 4.984 recibos e restaurou sete originais com SHA-256 idêntico. Uma nova cópia editorial, em CC BY 4.0, foi conferida no PMC e depositada sem alterações. O corte contém 1.795 cópias, 93 leituras sem cópia e 4.992 recibos, sem decisão de elegibilidade.

**14/12/2026, 07h16 UTC:** a retomada preservou 4.984 recibos e restaurou sete originais pelo SHA-256 anterior. Um PDF privado não foi restaurado após redirecionamento para autenticação, mas o texto segue disponível no HTML público do editor. Um novo PDF em CC BY 4.0 foi conferido no PMC e depositado sem alterações. O corte contém 1.795 cópias, 94 leituras sem cópia e 4.993 recibos, sem decisão de elegibilidade.

**14/12/2026, 07h49 UTC:** a retomada preservou 4.984 recibos e restaurou oito originais por SHA-256. Um recibo negativo do corte anterior não estava no ambiente retomado; seu registro agregado foi preservado no histórico. Um novo texto integral foi conferido no HTML público da revista; o PDF não foi entregue. O corte contém 1.795 cópias, 95 leituras sem cópia e 4.993 recibos. Nenhum depósito adicional ou decisão de elegibilidade.

**14/12/2026, 08h18 UTC:** a retomada preservou 4.984 recibos e restaurou oito originais pelo SHA-256. O recibo negativo anterior não estava no ambiente retomado; o registro agregado permanece no histórico. Houve duas novas tentativas sem arquivo validado e uma nova leitura integral em HTML editorial público. O corte contém 1.795 cópias, 96 leituras sem cópia e 4.994 recibos, sem depósito público adicional ou decisão de elegibilidade.

**14/12/2026, 08h48 UTC:** a retomada preservou 4.984 recibos e restaurou oito originais pelo SHA-256. Dois recibos negativos anteriores não estavam no ambiente retomado; a trilha agregada permanece no histórico. Quatro novas tentativas não produziram arquivo validado. Duas leituras integrais foram confirmadas no HTML das revistas. O corte contém 1.795 cópias, 98 leituras sem cópia e 4.996 recibos, sem novos depósitos públicos ou decisões de elegibilidade.

Em 14/12 às 09:15 UTC, após nova retomada do ambiente, 4.984 recibos permaneceram na base. Oito cópias foram restauradas com conferência por SHA-256 e uma nova tentativa não validou um texto. Quatro recibos negativos do corte anterior não estavam disponíveis na retomada e não foram recriados. O corte atual totaliza 4.993 recibos, 1.795 cópias e 100 leituras integrais públicas sem cópia.

Em 14/12 às 09:47 UTC, após nova retomada, foram preservados 4.984 recibos e restauradas oito cópias por SHA-256. Um recibo negativo do corte anterior não estava disponível localmente e não foi recriado; não houve nova tentativa pela fila durante este corte. O total auditado é de 4.992 recibos, 1.795 cópias e 102 leituras integrais públicas sem cópia.

Em 14/12 às 10:17 UTC, foram preservados 4.984 recibos e restauradas oito cópias por SHA-256, sem perda adicional de recibos negativos em relação ao corte anterior. O total auditado é de 4.992 recibos, 1.795 cópias e 104 leituras integrais públicas sem cópia.

Em 14/12 às 10:47 UTC, foram preservados 4.984 recibos e restauradas oito cópias por SHA-256, sem perda adicional de recibos negativos em relação ao corte anterior. O total auditado é de 4.992 recibos, 1.795 cópias e 107 leituras integrais públicas sem cópia.

Em 14/12 às 11:16 UTC, foram preservados 4.984 recibos e restauradas oito cópias por SHA-256, sem perda adicional de recibos negativos em relação ao corte anterior. O total auditado é de 4.992 recibos, 1.795 cópias e 109 leituras integrais públicas sem cópia.

Em 14/12 às 11:46 UTC, foram preservados 4.984 recibos e restauradas oito cópias por SHA-256, sem perda adicional de recibos negativos em relação ao corte anterior. O total auditado é de 4.992 recibos, 1.795 cópias e 110 leituras integrais públicas sem cópia.

Em 14/12 às 12:16 UTC, foram preservados 4.984 recibos e restauradas oito cópias por SHA-256, sem perda adicional de recibos negativos em relação ao corte anterior. O total auditado é de 4.992 recibos, 1.795 cópias e 113 leituras integrais públicas sem cópia.

Em 14/12 às 12:45 UTC, foram preservados 4.984 recibos e restauradas oito cópias por SHA-256, sem perda adicional de recibos negativos em relação ao corte anterior. O total auditado é de 4.992 recibos, 1.795 cópias e 116 leituras integrais públicas sem cópia.

Em 14/12, no corte das 13:18 UTC, foram preservados 4.984 recibos da base retomada e revalidadas por SHA-256 oito cópias já conhecidas, totalizando 4.992 recibos. Foram confirmados seis acessos integrais adicionais em HTML editorial público, sem cópia nem decisão de elegibilidade. A janela de espera da fonte temporariamente indisponível foi respeitada.

Em 14/12, às 13:46 UTC, o ambiente foi retomado com 4.984 recibos preservados. Oito cópias conhecidas foram revalidadas por SHA-256, totalizando 4.992 recibos no corte. Foram confirmados seis novos acessos integrais em HTML aberto, sem novo depósito nem decisão de elegibilidade.

Em 14/12, às 14:16 UTC, oito cópias já conhecidas foram revalidadas por SHA-256 após a retomada, com 4.984 recibos preservados e 4.992 reconciliados no corte. Seis acessos integrais foram adicionados em HTML aberto. Não houve depósito novo nem decisão de elegibilidade.

Em 14/12, às 14:47 UTC, o corte preservou 4.984 recibos da base retomada e reconciliou oito cópias conhecidas por SHA-256, totalizando 4.992 recibos. Houve seis novos acessos integrais em HTML aberto, sem novo depósito ou decisão de elegibilidade.

Em 14/12, às 15:15 UTC, o corte consolidou 4.984 recibos retidos, oito cópias conhecidas revalidadas por SHA-256 e uma nova tentativa sem validação (HTTP 302 no Zenodo), totalizando 4.993 recibos. A pausa da fonte foi renovada até 21:15 UTC, sem suspender outras rotas. Seis novos acessos integrais em HTML aberto foram verificados, sem depósito ou decisão de elegibilidade.

Em 14/12, às 15:46 UTC, a retomada preservou 4.984 recibos e revalidou oito cópias já conhecidas por SHA-256. O registro do redirecionamento das 15:15 UTC foi restaurado na base operacional a partir de evidência preservada; o arquivo original da tentativa não estava no ambiente retomado. O corte auditável por arquivo contém 4.992 recibos. Não foi repetida a consulta à fonte em pausa. Seis novos acessos integrais em HTML aberto foram verificados, sem decisão de elegibilidade.

Em 14/12, às 16:17 UTC, o corte reconciliou 4.984 recibos preservados, oito cópias originais revalidadas por SHA-256 e uma nova cópia verificada, totalizando 4.993 recibos auditáveis por arquivo. A nova cópia tem licença CC BY-NC-ND 4.0 e permaneceu no acervo de trabalho. Três outros documentos foram localizados em HTML editorial aberto. O registro anterior do Zenodo permanece na base operacional, fora da contagem por arquivo. Nenhuma decisão de elegibilidade.

Em 14/12, às 16:47 UTC, foram preservados 4.984 recibos e revalidadas nove cópias por SHA-256. O conjunto auditável contém 4.993 recibos. Quatro acessos integrais foram acrescentados ao total, por HTML editorial. A pausa do Zenodo foi mantida, sem nova decisão de elegibilidade.

No corte de 14/12 às 17h16 UTC, a retomada preservou 4.984 recibos e revalidou nove cópias por SHA-256, totalizando 4.993 recibos de arquivo. Um recibo histórico do Zenodo permanece apenas na base operacional. Foram conferidos mais cinco textos integrais em HTML público, sem novos depósitos nem decisões de elegibilidade.

Em 14/12, no corte de 18:16 UTC, a auditoria manteve 4.993 recibos de arquivo após a restauração de nove cópias conferidas por SHA-256. Duas novas leituras integrais públicas foram conferidas em páginas editoriais, sem cópia em PDF validada. O acesso integral confirmado passou a 1.962 documentos, sem decisão de elegibilidade ou novo depósito de arquivo.

Em 14/12 às 18h47 UTC, 4.984 recibos da base foram preservados e nove cópias foram restauradas por SHA-256, totalizando 4.993 recibos auditáveis. Dois textos integrais adicionais foram verificados em páginas editoriais abertas, sem cópia validada, depósito ou decisão de elegibilidade.

Em 14/12 às 19h47 UTC, nove cópias anteriores foram restauradas por SHA-256. Uma nova cópia integral, versão editorial depositada no repositório da University of Warwick sob CC BY 4.0, teve DOI, autoria, 15 páginas e referências conferidos. O corte soma 4.994 recibos de arquivo e 1.965 acessos integrais, sendo 1.797 cópias e 168 leituras sem cópia. Sem decisão de elegibilidade.

No corte de 14/12 às 20h47 UTC, foram verificadas dez cópias restauradas por SHA-256 e duas novas cópias de trabalho obtidas em fontes abertas. As duas novas cópias não foram redistribuídas. O acervo de trabalho passou a 1.799 cópias e 168 acessos integrais sem cópia, totalizando 1.967 acessos confirmados; 2.643 dos 4.610 relatos seguem pendentes. O registro contém 4.996 recibos auditáveis, sem contar o recibo de redirecionamento restaurado apenas na base operacional. Nenhuma decisão de elegibilidade foi tomada.

No corte de 14/12 às 21h48 UTC, 12 cópias anteriores foram restauradas por SHA-256 e uma nova cópia integral foi conferida no repositório da Leibniz Universität Hannover. Um recibo de redirecionamento do corte intermediário das 21h15 foi preservado. O corte soma 4.998 recibos auditáveis e 1.968 acessos integrais: 1.800 cópias e 168 leituras abertas sem cópia. Permanecem 2.642 relatos pendentes. Não houve novo depósito de texto ou decisão de elegibilidade.

No corte de 14/12 às 22h17 UTC, 13 cópias anteriores foram restauradas por SHA-256 e duas cópias integrais submetidas a periódicos foram verificadas no visualizador público do JMIR Preprints. O recibo de redirecionamento do Zenodo das 21h15 foi restaurado, não repetido. O corte contém 5.000 recibos auditáveis, 1.802 cópias e 168 leituras abertas sem cópia, totalizando 1.970 acessos confirmados, com 2.640 relatos pendentes. Os preprints têm redistribuição restrita; não houve novos depósitos de texto nem decisões de elegibilidade.

No corte de 14/12 às 22:48 UTC, 15 cópias anteriores foram restauradas por SHA-256 e 9 novas cópias integrais foram verificadas no visualizador público do JMIR Preprints. O recibo do Zenodo das 21h15 foi restaurado, sem repetição da consulta. O corte contém 5009 recibos auditáveis, 1811 cópias de trabalho e 168 leituras abertas sem cópia, totalizando 1979 acessos confirmados, com 2631 relatos pendentes. Os novos originais não foram redistribuídos. A recuperação não implica inclusão no corpus.

No corte de 14/12 às 23:17 UTC, 24 cópias foram restauradas por SHA-256 e um novo preprint íntegro foi verificado na Research Square. Seu PDF original foi depositado sob CC BY 4.0. O recibo Zenodo das 21h15 foi restaurado sem repetição da consulta. O corte soma 5.010 recibos, 1.812 cópias e 168 leituras abertas sem cópia: 1.980 acessos confirmados, 2.630 relatos pendentes. Nenhuma decisão de elegibilidade foi tomada.

No corte de 14/12 às 23:47 UTC, 25 cópias foram restauradas por SHA-256 e dois novos PDFs integrais foram verificados na Research Square e depositados sem alterações sob CC BY 4.0. O recibo Zenodo das 21h15 foi restaurado, sem nova consulta. O corte soma 5.012 recibos verificáveis, 1.814 cópias e 168 leituras abertas sem cópia: 1.982 acessos confirmados e 2.628 relatos pendentes. Nenhuma decisão de elegibilidade foi tomada.

No corte de 15/12 às 00:16 UTC, 27 cópias anteriores foram restauradas por SHA-256 e cinco PDFs integrais foram verificados nos anais da ACL Anthology. Três originais foram depositados sem alterações sob CC BY 4.0; dois ficaram no acervo de trabalho enquanto se confere o alcance da licença para material de terceiros. O recibo Zenodo das 21h15 do dia anterior foi restaurado, sem nova consulta. O corte soma 5.017 recibos auditáveis, 1.819 cópias e 168 leituras sem cópia: 1.987 acessos confirmados, 2.623 relatos pendentes. Nenhuma decisão de elegibilidade foi tomada.

No corte de 15/12 às 01:16 UTC, 32 cópias anteriores foram restauradas por SHA-256 e três PDFs integrais foram verificados nos anais da ACL Anthology. Dois originais foram depositados sem alterações sob CC BY 4.0. O recibo Zenodo das 21h15 do dia anterior foi restaurado, sem nova consulta. O corte soma 5.020 recibos auditáveis, 1.822 cópias e 168 leituras sem cópia: 1.990 acessos confirmados, 2.620 relatos pendentes. Nenhuma decisão de elegibilidade foi tomada.

No corte de 15/12 às 01:46 UTC, 35 cópias anteriores foram restauradas por SHA-256 e um texto integral foi verificado nas páginas 497–499 do volume HHAI 2024, no repositório aberto da Universidade de Lund. DOI, autoria, corpo, referências e limites do capítulo foram conferidos; o volume não foi depositado nem contado como cópia autônoma. O recibo Zenodo das 21h15 do dia anterior foi restaurado, sem nova consulta. O corte soma 5.020 recibos auditáveis de busca, 1.822 cópias e 169 leituras integrais sem cópia: 1.991 acessos confirmados e 2.619 relatos pendentes. Nenhuma decisão de elegibilidade foi tomada.

No corte de 15/12 às 02:48 UTC, o texto integral de um relato foi conferido na versão HTML pública da Oxford University Press, com identidade bibliográfica, corpo completo, conclusão, declarações e referências. Foram preservados 5.020 recibos auditáveis, incluindo o recibo negativo já contabilizado no corte anterior, sem nova tentativa automatizada de Zenodo. O corte soma 1.822 cópias e 170 leituras sem cópia (1.992 de 4.610 relatos, com 2.618 pendentes). Sem novo depósito de PDF e sem decisão de elegibilidade.

Em 15/12 às 03:15:43 UTC, a consulta à API pública do Zenodo voltou a retornar HTTP 302 após a pausa programada. O resultado foi preservado e a pausa foi renovada apenas para essa fonte, até 09:15:43 UTC. O corte soma 5.021 recibos, incluindo um novo resultado sem validação. A cobertura permanece em 1.822 cópias e 170 leituras integrais sem cópia: 1.992 de 4.610 relatos, com 2.618 pendentes. Sem novo depósito de texto ou decisão de elegibilidade.

No corte de 15/12 às 03:48 UTC, duas respostas completas de pré-registros públicos foram lidas pela API do OSF, com DOI, título e autoria confirmados. São protocolos, não artigos de resultados nem inclusões. Sem depósito novo de arquivos. O corte contém 5.021 recibos, 1.822 cópias e 172 leituras sem cópia: 1.994 de 4.610 relatos, com 2.616 pendentes.

No corte de 15/12, foram recuperados dois PDFs editoriais integrais de CHI 2023 e CHI 2025, disponibilizados publicamente pela primeira autora. DOI, título, autoria, conclusão, referências e CC BY 4.0 foram conferidos. Os originais foram depositados sem alterações. O corte soma 5.023 recibos, 1.824 cópias e 172 leituras sem cópia: 1.996 de 4.610 relatos, com 2.614 pendentes. Nenhuma decisão de elegibilidade.

No corte de 15/12, quatro pré-registros públicos foram lidos na íntegra pelo OSF e identificados como protocolos, não artigos de resultados. Uma versão editorial alternativa foi identificada para um relato já recuperado, sem dupla contagem. O corte soma 5.023 recibos, 1.824 cópias e 176 leituras sem cópia: 2.000 de 4.610 relatos, com 2.610 pendentes. Não houve depósito ou decisão de elegibilidade.

No corte de 15/12 às 05:20 UTC, quatro relatos antes disponíveis apenas para leitura receberam cópias editoriais íntegras, verificadas por título, autoria, DOI, SHA-256 e licença CC BY 4.0. Um documento é identificado pelo editor como opinião; não houve julgamento de elegibilidade. O total de acessos permaneceu em 2.000; as cópias passaram a 1.828, e os recibos a 5.027.

No corte de 2026-12-15 05:48 UTC, foram arquivados 5 PDFs editoriais em acesso aberto, dos quais 0 acrescentaram acesso integral e 5 preservaram relatos já disponíveis para leitura. DOI, autoria, integridade e licença CC BY 4.0 conferidos. O total passou a 2000 acessos integrais, 1833 cópias e 5032 recibos. Nenhuma decisão de elegibilidade foi tomada.

No corte de 2026-12-15 06:50 UTC, foram restauradas por SHA-256 as seis cópias históricas da ACL Anthology que haviam ficado temporariamente indisponíveis. O depósito intermediário de sete PDFs CC BY 4.0 foi reconciliado com o índice: dois relatos passaram a ter acesso integral confirmado e cinco, já lidos integralmente, passaram a ter cópia. O total auditado é de 2.002 acessos integrais (1.840 cópias e 162 leituras sem cópia) e 5.039 recibos. Nenhuma decisão de elegibilidade.

No corte de 2026-12-15 07:18 UTC, 5 PDFs editoriais foram arquivados após conferência de identidade e integridade. Novos acessos: 4; preservações de leituras já confirmadas: 1. Foram depositados 2 arquivos CC BY 4.0; os demais permaneceram no acervo de trabalho por restrições ou ausência de comprovação de redistribuição. O total passou a 2006 acessos integrais, 1845 cópias e 5044 recibos. Nenhuma decisão de elegibilidade.

No corte de 2026-12-15 07:49 UTC, 4 PDFs editoriais sobre IA e serviços bancários foram recuperados e verificados. Destes, 4 ampliaram o acesso integral e 0 substituíram leituras sem cópia. Foram depositados 2 PDFs CC BY 4.0; as demais cópias ficaram no acervo de trabalho. Um resumo de uma página não foi contado como texto integral: foi localizada a versão de dez páginas, correspondente à paginação registrada pelo editor no Crossref. Total: 2010 acessos, 1849 cópias, 5048 recibos. Nenhuma decisão de elegibilidade.

No corte de 2026-12-15 às 08:19 UTC, 4 PDFs editoriais foram recuperados por rotas públicas, com título, autoria, DOI, conclusão e referências conferidos. Os quatro foram depositados sem alterações, com licença verificada: dois CC BY 4.0 e dois CC BY-SA 4.0. Total auditado: 2.014 acessos integrais (1.853 cópias e 161 leituras sem cópia), 2.596 pendentes e 5.052 recibos. Nenhuma decisão de elegibilidade.

No corte de 2026-12-15 às 08:49 UTC, foram preservados quatro novos PDFs editoriais sob licença CC BY 4.0, sem alterar os originais. Um PDF digitalizado foi conferido visualmente pela primeira página, conclusão e referências. Uma resposta com DOI coincidente, mas título e autoria diferentes, não foi aceita. Outras quatro tentativas sem validação também foram registradas, inclusive uma transferência parcial seguida de recuperação íntegra. Total: 2.018 acessos integrais (1.857 cópias e 161 leituras sem cópia), 2.592 pendentes e 5.061 recibos. Nenhuma decisão de elegibilidade.

No corte de 2026-12-15 às 09:21 UTC, foram conferidos três PDFs editoriais integrais. Um original CC BY 4.0 foi depositado; duas cópias ficaram no acervo de trabalho, uma sob licença não comercial e a outra sem autorização de redistribuição confirmada. A tentativa oficial no Zenodo após a pausa resultou em redirecionamento sem texto verificável, e uma rota de outro editor retornou HTTP 406. Total auditado: 2.021 acessos integrais (1.860 cópias e 161 leituras sem cópia), 2.589 pendentes e 5.066 recibos. Nenhuma decisão de elegibilidade.

No corte de 2026-12-15 às 09:53 UTC, foram conferidos seis PDFs integrais com título, autoria, DOI e referências. Cinco leituras já confirmadas receberam cópia do original CC BY 4.0 e foram depositadas; um ficou no acervo de trabalho por falta de licença de redistribuição confirmada. A autoria ausente no registro de uma revisão foi verificada no PDF e consta no índice de licenças. Um exemplar de outro relato já contado foi obtido novamente: o editor gera PDFs com SHA variável. O recibo original foi preservado, e não houve dupla contagem do acesso. Total: 2.022 acessos integrais (1.866 cópias e 156 leituras sem cópia), 2.588 pendentes e 5.073 recibos. Nenhuma decisão de elegibilidade.

No corte de 15/12 às 10:24 UTC, um novo PDF editorial integral foi conferido e arquivado; a licença CC BY-NC 4.0 manteve o arquivo fora do depósito público. Em três registros compostos de um repositório universitário, foram feitas 12 tentativas e preservados 7 componentes, sem contá-los como relatos integralmente recuperados. Uma segunda cópia editorial de um relato já contado foi conferida, com SHA diferente do original e sem novo acesso distinto. A retomada repôs os recibos de acessos anteriores, mas pelo menos uma cópia privada com bytes variáveis não foi restaurada pelo SHA original; os acessos já confirmados não foram contados novamente. Total auditado: 2.023 acessos integrais (1.866 cópias e 157 leituras sem cópia), 2.587 pendentes e 5.087 recibos. Nenhuma decisão de elegibilidade.

No corte de 15/12 às 10:53 UTC, quatro textos editoriais de acesso aberto foram conferidos, arquivados e depositados sem alterações sob CC BY 4.0. Três vieram do CDN oficial do editor e preservaram relatos cujo acesso já havia sido confirmado; um novo acesso foi confirmado pelo redirecionamento oficial do DOI. O total foi de 2.024 acessos integrais (1.869 cópias e 155 acessos anteriormente confirmados sem cópia no corte), 2.586 pendentes e 5.092 recibos. Contagens de acesso não implicam elegibilidade.

No corte de 15/12 às 11:24 UTC, quatro acessos já confirmados foram preservados em PDFs do CDN oficial do editor, preservados sem alterações sob CC BY 4.0. A identidade nominal de autores foi conferida nos próprios PDFs para o índice de atribuição. Total auditado: 2.024 acessos (1.872 cópias e 152 acessos confirmados sem cópia no corte), 2.586 pendentes e 5.096 recibos. Uma cópia histórica não voltou com o SHA original após retomada, mas o acesso confirmado e o recibo foram preservados. Nenhuma decisão de elegibilidade.

No corte de 15/12 às 11:51 UTC, quatro acessos já confirmados receberam PDFs editoriais arquivados sem alterações, com DOI, autoria e licença CC BY 4.0 conferidos. O total permaneceu em 2.024 acessos (1.877 cópias e 147 acessos confirmados sem cópia no corte), com 2.586 pendentes e 5.100 recibos. Uma cópia histórica foi restaurada byte a byte, sem alterar o total de acessos. Nenhuma decisão de elegibilidade.

No corte de 15/12 às 12:19 UTC, dois textos editoriais já disponíveis para leitura receberam cópias verificadas e depositadas sem alterações sob CC BY 4.0. Seis tentativas em rotas que retornaram restrições, ausência de arquivo ou um vídeo foram registradas sem confirmar novos acessos. O total permaneceu em 2.024 acessos (1.879 cópias e 145 acessos confirmados sem cópia no corte), com 2.586 pendentes e 5.108 recibos. Nenhuma decisão de elegibilidade.

No corte de 15/12 às 12:51 UTC, um texto editorial já disponível para leitura recebeu cópia conferida e depositada sem alterações sob CC BY 4.0. Cinco rotas adicionais não entregaram texto integral: três recusaram a consulta e duas ofereceram somente metadados ou resumo sem download aberto confirmado. O total permaneceu em 2.024 acessos (1.880 cópias e 144 acessos confirmados sem cópia no corte), com 2.586 pendentes e 5.114 recibos. Nenhuma decisão de elegibilidade.

No corte das 13h19 UTC de 15/12/2026, o acervo ganhou duas cópias em PDF editorial, disponibilizadas pelo PMC Article Datasets da NLM: os DOIs 10.2196/105131 e 10.2196/103517, ambos sob CC BY 4.0. Os dois relatos já tinham leitura integral pública verificada, portanto não aumentam o total de 2.024 acessos: 1.882 cópias e 142 leituras sem cópia. No primeiro relato, o DOI e o vínculo editorial confirmam a identidade apesar da diferença entre os metadados de entrada e os da publicação. As 11 tentativas adicionais sem validação documentam o resultado das rotas, não a indisponibilidade definitiva dos relatos. O corte contém 5.127 recibos verificados e não representa decisão de elegibilidade.

No corte das 13:50 UTC de 15/12/2026, foram preservados dois PDFs editoriais da MDPI sob CC BY 4.0 (10.3390/app15116315 e 10.3390/app16094237). Os relatos já tinham leitura integral pública confirmada; o total permanece em 2.024 acessos: 1.884 cópias e 140 leituras sem cópia. Foram preservados 5.140 recibos verificados; rotas sem validação, incluindo resumos de congresso disponíveis no PMC, não equivalem a texto integral nem a indisponibilidade definitiva. Não houve decisão de elegibilidade.

No corte das 14:20 UTC de 15/12/2026, foram preservados dois PDFs editoriais sob CC BY 4.0. O DOI 10.1016/j.pmedr.2026.103744 acrescenta um primeiro acesso integral verificado, a partir do acervo oficial PMC da NLM. O DOI 10.3390/app152011231 já tinha leitura integral verificada e passou a contar com cópia. Total: 2.025 acessos (1.886 cópias e 139 leituras sem cópia) e 5.153 recibos verificados. Não houve decisão de elegibilidade.

No corte das 14:49 UTC de 15/12/2026, foi confirmado um novo acesso ao manuscrito aceito de 10.1177/02750740231200522 no UCL Discovery. A cópia fica no acervo de trabalho, sem autorização inequívoca para redistribuição. O PDF editorial 10.3390/computers14090354, sob CC BY 4.0, preserva um acesso já contabilizado. A restauração não recompôs 3 arquivos históricos da ACL Anthology no ambiente de trabalho, mas preservou o histórico dos acessos, sem os duplicar. Total: 2.026 acessos (1885 cópias verificadas no corte e 141 leituras confirmadas sem cópia disponível no corte) e 5.159 recibos verificados. Não houve decisão de elegibilidade.

No corte das 15:23 UTC de 15/12/2026, o total permaneceu em 2.026 acessos integrais (1.883 cópias verificadas por SHA-256 e 143 acessos sem cópia disponível neste corte). A restauração manteve os acessos históricos comprovados mesmo quando os arquivos originais não estavam disponíveis no ambiente atual. O vigia preservou quatro novas tentativas da API pública Zenodo: um timeout e três redirecionamentos sem validação; esta fonte entrou em pausa, sem interromper as demais. O corte contém 5.163 recibos verificados. Não houve novo depósito ou decisão de elegibilidade.

No corte das 15:50 UTC de 15/12/2026, o acesso integral permanece confirmado para 2.026 relatos: 1.883 cópias com SHA-256 conferido e 143 acessos sem cópia disponível neste corte. Quatro rotas adicionais de três relatos foram auditadas: três retornaram HTTP 403 e uma apresentou somente a ficha bibliográfica. Esses resultados não configuram indisponibilidade definitiva nem decisão de elegibilidade. Total de 5.167 recibos verificados; nenhum novo depósito.

No corte das 16:20 UTC de 15/12/2026, o acesso integral permanece confirmado para 2.026 relatos: 1.883 cópias com SHA-256 conferido e 143 acessos sem cópia disponível neste corte. Foram auditadas três rotas editoriais: duas respostas HTTP 403 e uma prévia de conteúdo por assinatura. Nenhuma delas estabeleceu indisponibilidade definitiva nem elegibilidade. Total de 5.170 recibos verificados; nenhum novo depósito.

No corte das 16:52 UTC de 15/12/2026, o PDF editorial de 10.1057/s41261-026-00371-9 acrescentou um primeiro acesso integral verificado. O PDF editorial de 10.3390/soc16080250 preservou um acesso integral já registrado em HTML, sem duplicação. Ambos foram conferidos como CC BY 4.0. Total: 2.027 acessos integrais (1.885 cópias com SHA-256 conferido e 142 acessos sem cópia disponível neste corte) e 5.173 recibos. Não houve decisão de elegibilidade.

No corte das 17:21 UTC de 15/12/2026, foram verificados dois novos acessos integrais: 10.1007/s44217-026-01719-z e 10.1007/s44327-026-00349-2. O primeiro PDF foi mantido no acervo de trabalho devido à licença CC BY-NC-ND 4.0; o segundo foi depositado sem alterações sob CC BY 4.0, com atribuição. Total: 2.029 acessos (1.887 cópias com SHA-256 conferido e 142 acessos sem cópia disponível neste corte) e 5.175 recibos. Não houve decisão de elegibilidade.

No corte das 17:52 UTC de 15/12/2026, o PDF de 10.1007/s44163-026-01793-0 preservou um acesso integral já registrado em 09/12 e foi depositado sob CC BY 4.0 com atribuição. Após a retomada, cinco cópias históricas foram restauradas com o mesmo SHA-256; outra segue registrada como acesso histórico sem cópia disponível neste corte. Total inalterado de 2.029 acessos (1.892 cópias e 137 acessos sem cópia) e 5.178 recibos. Não houve decisão de elegibilidade.

No corte das 18:19 UTC de 15/12/2026, foi confirmado um primeiro acesso integral para 10.1007/s44196-026-01276-1. O PDF editorial de 18 páginas foi verificado e ficou no acervo de trabalho conforme CC BY-NC-ND 4.0. Duas rotas do DOI 10.1007/s44196-026-01676-3 não entregaram o texto integral. Total: 2.030 acessos (1.893 cópias com SHA-256 e 137 acessos sem cópia disponível neste corte) e 5.181 recibos. Não houve novo depósito nem decisão de elegibilidade.

No corte das 18:53 UTC de 15/12/2026, foram confirmados dois novos acessos: 10.1007/s10639-026-14105-x e 10.1007/s44202-025-00513-6. O primeiro PDF foi depositado sob CC BY 4.0, com atribuição e sem alterações; o segundo foi mantido no acervo de trabalho conforme CC BY-NC-ND 4.0. Total: 2.032 acessos integrais (1.895 cópias com SHA-256 e 137 acessos sem cópia disponível neste corte), com 5.183 recibos. Não houve decisão de elegibilidade.

No corte das 19:22 UTC de 15/12/2026, foram auditadas quatro rotas de três relatos: três responderam HTTP 403 e a API do repositório institucional não listou anexos no registro consultado. Nenhuma dessas verificações altera o total de 2.032 acessos integrais (1.895 cópias com SHA-256 e 137 acessos sem cópia disponível neste corte). Total: 5.187 recibos. Não houve novo depósito nem decisão de elegibilidade.

No corte das 19:50 UTC de 15/12/2026, foram confirmados os textos integrais dos relatos com DOI 10.5121/csit.2026.160603 e 10.22214/ijraset.2026.78876. Ambos permanecem no acervo de trabalho: a versão da licença CC BY não foi identificada no primeiro PDF, e no segundo a licença anunciada na página conflita com a indicação de direitos reservados no arquivo. Uma cópia histórica voltou a ficar disponível com SHA-256 idêntico, sem contar como novo acesso. Total: 2.034 acessos integrais (1.898 cópias com SHA-256 e 136 acessos sem cópia disponível neste corte), com 5.189 recibos. Não houve novo depósito nem decisão de elegibilidade.

No corte das 20:23 UTC de 15/12/2026, as rotas editoriais dos DOIs 10.1044/2026_AJA-25-00224 e 10.1056/AIpc2400545 responderam HTTP 403, sem entrega do texto integral. Essas respostas não demonstram a indisponibilidade do texto em outras fontes. Mantêm-se 2.034 acessos integrais, dos quais 1.897 têm cópia com SHA-256 e 137 acesso previamente verificado sem cópia disponível neste corte. Total: 5.191 recibos. Nenhum novo depósito ou decisão de elegibilidade.

No corte das 20:48 UTC de 15/12/2026, o endereço editorial do DOI 10.1016/j.ijmedinf.2026.106513 retornou HTTP 403. A página editorial do DOI 10.1007/s11255-026-05129-w exibiu elementos bibliográficos, mas exige login para leitura integral. Essas duas rotas não entregaram textos integrais, o que não exclui outras fontes legítimas. Mantêm-se 2.034 acessos integrais, dos quais 1.897 têm cópia verificada por SHA-256 e 137 estão documentados sem cópia no ambiente neste corte. Total: 5.193 recibos. Nenhuma decisão de elegibilidade.

No corte das 21:19 UTC de 15/12/2026, o worker retomou a API pública do Zenodo após a pausa registrada. Uma rota retornou HTTP 302 sem metadados verificáveis. O domínio voltou à espera, sem interromper as demais fontes. Mantêm-se 2.034 acessos integrais, sendo 1.897 cópias com SHA-256 conferido e 137 acessos sem cópia disponível neste corte, e 5.194 recibos. Nenhuma decisão de elegibilidade.

No corte das 21:48 UTC de 15/12/2026, a rota editorial de PDF do DOI 10.1177/20552076261499906 respondeu HTTP 403, sem disponibilizar o texto integral. Isso não descarta outras rotas legítimas. Mantêm-se 2.034 acessos integrais, sendo 1.897 cópias com SHA-256 conferido e 137 acessos sem cópia disponível neste corte, e 5.195 recibos. Nenhuma decisão de elegibilidade.

No corte das 22:21 UTC de 15/12/2026, foi recuperada a pré-publicação SocArXiv v1 do DOI 10.31235/osf.io/m2p5v_v1. A licença CC BY 4.0 foi verificada no OSF, e o PDF original foi depositado com atribuição. Não é confirmação de revisão por pares nem de elegibilidade. Total: 2.035 acessos integrais, sendo 1.897 cópias com SHA-256 conferido e 138 acessos sem cópia disponível neste corte, e 5.196 recibos.

No corte das 23:51 UTC de 15/12/2026, o PDF integral do DOI 10.46254/AP07.20260088 foi validado com a ficha oficial dos anais. O documento ficou no acervo de trabalho, sem redistribuição. São 2.036 acessos integrais confirmados (1.899 cópias verificadas e 137 acessos sem cópia disponível), 2.574 pendentes e 5.199 recibos. O depósito de arquivos licenciados não mudou. Não houve decisão de elegibilidade.

No corte das 02:22 UTC de 16/12/2026, o capítulo editorial do DOI 10.37572/EdArt_28092630717 foi confirmado na íntegra, páginas 268–294. A cópia original com licença CC BY-NC-ND 4.0 ficou no acervo de trabalho, sem depósito público. Outro PDF do mesmo volume continha apenas o capítulo 6 e foi registrado como tentativa sem validação do documento procurado. São 2.037 acessos integrais (1.899 cópias verificadas por SHA-256 e 138 acessos sem cópia verificável neste corte), 2.573 pendentes e 5.206 recibos. O número de cópias verificadas não mudou em relação ao corte publicado porque um acesso anteriormente confirmado ficou sem cópia verificável nesta retomada. Nenhuma decisão de elegibilidade.

No corte das 10:51 UTC de 16/12/2026, verificamos o texto integral do editorial DOI 10.1227/neu.0000000000002415 na página oficial da Ovid, sem autenticação. Como não foi verificada licença de redistribuição, registramos o acesso, mas não depositamos uma cópia. São 2.038 acessos integrais (1.898 cópias conferidas por SHA-256 e 140 acessos sem cópia verificável neste corte), 2.572 pendentes e 5.221 recibos. O depósito de 522 arquivos licenciados não mudou. Nenhuma decisão de elegibilidade.

Corte de 16/12/2026 às 18:53 UTC: 5.242 recibos e 2.039 acessos integrais confirmados. Uma nova cópia privada, sem depósito público ou decisão de elegibilidade.

Corte auditado de 16/12/2026 às 21:20 UTC: 2.040 acessos integrais confirmados (1.899 cópias e 141 leituras sem cópia disponível), 2.570 pendentes e 5.252 recibos. Uma nova cópia privada desde o último corte público; os 522 arquivos licenciados publicados permanecem inalterados. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 16/12/2026 às 22:20 UTC: 2.041 acessos integrais confirmados (1.899 cópias e 142 leituras sem cópia disponível), 2.569 pendentes e 5.256 recibos. Uma nova leitura integral desde o último corte público, sem depósito de PDF. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 16/12/2026 às 22:50 UTC: 2.042 acessos integrais confirmados (1.899 cópias e 143 leituras sem cópia disponível), 2.568 pendentes e 5.257 recibos. Uma nova leitura integral desde o último corte público, sem depósito de PDF. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 00:50 UTC: 2.043 acessos integrais confirmados (1.899 cópias e 144 leituras sem cópia disponível), 2.567 pendentes e 5.261 recibos. Uma nova leitura integral desde o último corte público, sem depósito de PDF. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 01:21 UTC: 2.044 acessos integrais confirmados (1.899 cópias e 145 leituras sem cópia disponível), 2.566 pendentes e 5.263 recibos. Uma nova cópia integral no acervo de trabalho; uma cópia histórica não foi reconstituída neste corte, preservando-se o registro de acesso. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 01:52 UTC: 2.045 acessos integrais confirmados (1.900 cópias e 145 leituras sem cópia disponível), 2.565 pendentes e 5.265 recibos. Uma nova leitura integral e uma cópia histórica reconstituída, sem recontagem. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 02:20 UTC: 2.047 acessos integrais confirmados (1.902 cópias e 145 leituras sem cópia disponível), 2.563 pendentes e 5.267 recibos. Duas novas cópias integrais no acervo de trabalho, sem licença inequívoca para depósito público. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 02:52 UTC: 2.049 acessos integrais confirmados (1.904 cópias e 145 leituras sem cópia disponível), 2.561 pendentes e 5.270 recibos. Duas novas cópias integrais no acervo de trabalho. Uma aguarda reconciliação do título antes do depósito; a outra não tem licença inequívoca para redistribuição. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 03:21 UTC: 2.050 acessos integrais confirmados (1.905 cópias e 145 leituras sem cópia disponível), 2.560 pendentes e 5.272 recibos. Uma nova cópia integral no acervo de trabalho sem licença específica de redistribuição. Nenhum depósito público ou decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 03:52 UTC: 2.051 acessos integrais confirmados (1.905 cópias e 146 leituras sem cópia disponível), 2.559 pendentes e 5.272 recibos. Uma nova cópia privada. Uma cópia histórica não foi reconstituída neste corte, mas seu acesso continua registrado. Nenhuma decisão de elegibilidade nem depósito público. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 04:21 UTC: 2.053 acessos integrais confirmados (1.906 cópias e 147 leituras sem cópia disponível), 2.557 pendentes e 5.273 recibos. Duas novas cópias privadas. Uma cópia histórica não foi reconstituída neste corte, mas seu acesso continua registrado. Nenhuma decisão de elegibilidade nem depósito público. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 04:52 UTC: 2.055 acessos integrais confirmados (1.906 cópias e 149 leituras sem cópia disponível), 2.555 pendentes e 5.273 recibos. Duas novas cópias privadas. Duas cópias históricas não foram reconstituídas neste corte, mas seus acessos continuam registrados. Nenhuma decisão de elegibilidade nem depósito público. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 05:21 UTC: 2.057 acessos integrais confirmados (1.906 cópias e 151 leituras sem cópia disponível), 2.553 pendentes e 5.273 recibos. Duas novas cópias integrais no acervo de trabalho sem autorização inequívoca de redistribuição. Nenhum depósito público ou decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 05:53 UTC: 2.057 acessos integrais (1.909 cópias, 148 leituras sem cópia disponível), 2.553 pendentes e 5.286 recibos. Uma nova cópia privada; um acesso histórico não foi reconfirmado na restauração desse corte. Não houve depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 06:21 UTC: 2.058 acessos integrais confirmados (1.912 cópias e 146 leituras sem cópia disponível), 2.552 pendentes e 5.292 recibos. Uma nova leitura integral em página pública e uma leitura histórica reconfirmada, sem recontagem nem cópia nova. O corte também incorpora a cópia privada auditada na rodada anterior. Nenhum depósito público ou decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 06:51 UTC: 2.059 acessos integrais confirmados (1.912 cópias e 147 leituras sem cópia disponível), 2.551 pendentes e 5.294 recibos. Duas leituras integrais foram verificadas em páginas públicas do PubMed Central, sem PDF confirmado. A diferença líquida entre cortes foi de um acesso; a reconciliação dos acessos históricos continua. Nenhum depósito público ou decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 07:24 UTC: 2.060 acessos integrais (1.911 cópias e 149 leituras sem cópia disponível), 2.550 pendentes e 5.295 recibos. Uma nova leitura integral confirmada. Uma cópia histórica não foi reconstituída, mas seu acesso segue registrado; a comparação por identificador não mostrou perda de cobertura. Nenhum depósito público ou decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 07:50 UTC: 2.061 acessos integrais confirmados (1.912 cópias e 149 leituras sem cópia disponível), 2.549 pendentes e 5.298 recibos. Uma nova cópia editorial foi recuperada; sob política editorial com restrição a uso comercial, permanece no acervo de trabalho. Uma rota editorial adicional retornou HTTP 403 sem texto integral. Não houve depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 08:22 UTC: 2.063 acessos integrais (1.914 cópias e 149 leituras sem cópia disponível), 2.547 pendentes e 5.300 recibos. Foram confirmados dois novos acessos integrais: uma cópia editorial privada e uma leitura pública sem cópia. Uma cópia histórica foi reconstituída, sem recontagem de acesso. Não houve depósito público. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 08:53 UTC: 2.065 acessos integrais (1.913 cópias e 152 leituras sem cópia disponível), 2.545 pendentes e 5.304 recibos. Duas novas leituras integrais foram confirmadas em páginas públicas do PubMed Central. As quatro tentativas diretas de PDF retornaram HTTP 403, sem contorno ou depósito público. Nenhuma decisão de elegibilidade. 1 cópia(s) histórica(s) sem arquivo reconstruído mantiveram a leitura integral registrada. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 09:53 UTC: 2.066 acessos integrais (1.914 cópias e 152 leituras sem cópia disponível), 2.544 pendentes e 5.310 recibos. Novos acessos confirmados: 1 (0 com cópia e 1 com leitura integral sem cópia). Nenhum depósito público ou decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 10:20 UTC: 2.068 acessos integrais (1.913 cópias e 155 leituras sem cópia disponível), 2.542 pendentes e 5.312 recibos. Novos acessos confirmados: 2 (0 com cópia e 2 com leitura integral sem cópia). Nenhum depósito público ou decisão de elegibilidade. 1 cópia(s) histórica(s) sem arquivo reconstruído mantiveram a leitura integral registrada. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 10:53 UTC: 2069 acessos integrais, 1913 cópias, 156 leituras sem cópia, 2541 pendentes e 5313 recibos. 1 novo acesso integral confirmado e 1 cópia CC BY 4.0 depositada. Nenhuma decisão de elegibilidade. 1 cópia(s) histórica(s) não foram restauradas; leitura integral preservada. 1 cópia(s) histórica(s) restauradas, sem novo acesso. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 11:52 UTC: 2070 acessos integrais, 1913 cópias, 157 leituras sem cópia, 2540 pendentes e 5317 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. 1 cópia(s) histórica(s) não foram restauradas; leitura integral preservada. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 12:52 UTC: 2071 acessos integrais, 1915 cópias, 156 leituras sem cópia, 2539 pendentes e 5322 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. 1 cópia(s) histórica(s) restauradas, sem novo acesso. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 13:22 UTC: 2072 acessos integrais, 1914 cópias, 158 leituras sem cópia, 2538 pendentes e 5322 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. 1 cópia(s) histórica(s) não foram restauradas; leitura integral preservada. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 17:22 UTC: 2073 acessos integrais, 1915 cópias, 158 leituras sem cópia, 2537 pendentes e 5339 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. 1 cópia(s) histórica(s) restauradas, sem novo acesso. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 19:22 UTC: 2074 acessos integrais, 1916 cópias, 158 leituras sem cópia, 2536 pendentes e 5349 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 19:51 UTC: 2076 acessos integrais, 1918 cópias, 158 leituras sem cópia, 2534 pendentes e 5351 recibos. Dois novos acessos integrais confirmados; um PDF licenciado depositado e outro mantido no acervo de trabalho. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 01:52 UTC: 2077 acessos integrais, 1917 cópias, 160 leituras sem cópia, 2533 pendentes e 5378 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. 1 cópia(s) histórica(s) não foram restauradas; leitura integral preservada. 1 cópia(s) histórica(s) restauradas, sem novo acesso. Os cortes não devem ser somados.

Corte auditado de 17/12/2026 às 02:22 UTC: 2078 acessos integrais, 1919 cópias, 159 leituras sem cópia, 2532 pendentes e 5381 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. 1 cópia(s) histórica(s) restauradas, sem novo acesso. Os cortes não devem ser somados.

Corte auditado de 18/12/2026 às 05:21 UTC: 2079 acessos integrais, 1919 cópias, 160 leituras sem cópia, 2531 pendentes e 5395 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. 1 cópia(s) histórica(s) não foram restauradas; leitura integral preservada. Os cortes não devem ser somados.

Corte auditado de 18/12/2026 às 10:23 UTC: 2080 acessos integrais, 1920 cópias, 160 leituras sem cópia, 2530 pendentes e 5417 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 04:23 UTC: 2081 acessos integrais, 1921 cópias, 160 leituras sem cópia, 2529 pendentes e 5495 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 04:52 UTC: 2082 acessos integrais, 1922 cópias, 160 leituras sem cópia, 2528 pendentes e 5498 recibos. 1 novo(s) acesso(s) confirmados. Um PDF CEUR verificado sob CC BY 4.0, depositado inalterado com atribuição. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 06:54 UTC: 2084 acessos integrais, 1923 cópias, 161 leituras sem cópia, 2526 pendentes e 5508 recibos. 2 novo(s) acesso(s) confirmados. Dois PDFs CEUR conferidos, depositados inalterados com atribuição sob CC BY 4.0. Nenhuma decisão de elegibilidade. 1 cópia(s) histórica(s) não foram restauradas; leitura integral preservada. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 09:53 UTC: 2085 acessos integrais, 1926 cópias, 159 leituras sem cópia, 2525 pendentes e 5526 recibos. 1 novo(s) acesso(s) confirmados. Um PDF CEUR conferido e depositado inalterado com atribuição sob CC BY 4.0. Nenhuma decisão de elegibilidade. 1 cópia(s) histórica(s) restauradas, sem novo acesso. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 18:54 UTC: 2086 acessos integrais, 1926 cópias, 160 leituras sem cópia, 2524 pendentes e 5567 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 20:54 UTC: 2087 acessos integrais, 1927 cópias, 160 leituras sem cópia, 2523 pendentes e 5575 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 21:24 UTC: 2088 acessos integrais, 1927 cópias, 161 leituras sem cópia, 2522 pendentes e 5578 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 21:53 UTC: 2089 acessos integrais, 1927 cópias, 162 leituras sem cópia, 2521 pendentes e 5580 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 22:21 UTC: 2090 acessos integrais, 1928 cópias, 162 leituras sem cópia, 2520 pendentes e 5582 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 19/12/2026 às 23:22 UTC: 2091 acessos integrais, 1929 cópias, 162 leituras sem cópia, 2519 pendentes e 5586 recibos. 1 novo(s) acesso(s) confirmados. Nenhuma decisão de elegibilidade. O depósito licenciado deste corte é registrado separadamente no manifesto. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 00:54 UTC: 2093 acessos integrais, 1930 cópias, 163 leituras sem cópia, 2517 pendentes e 5592 recibos. Dois novos acessos integrais confirmados; um PDF licenciado depositado e outro mantido no acervo de trabalho. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 01:21 UTC: 2094 acessos integrais, 1931 cópias, 163 leituras sem cópia, 2516 pendentes e 5593 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 02:21 UTC: 2095 acessos integrais, 1932 cópias, 163 leituras sem cópia, 2515 pendentes e 5596 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 02:55 UTC: 2096 acessos integrais, 1933 cópias, 163 leituras sem cópia, 2514 pendentes e 5597 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 03:23 UTC: 2097 acessos integrais, 1934 cópias, 163 leituras sem cópia, 2513 pendentes e 5599 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 03:56 UTC: 2098 acessos integrais, 1935 cópias, 163 leituras sem cópia, 2512 pendentes e 5600 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 04:25 UTC: 2099 acessos integrais, 1936 cópias, 163 leituras sem cópia, 2511 pendentes e 5601 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 04:54 UTC: 2100 acessos integrais, 1937 cópias, 163 leituras sem cópia, 2510 pendentes e 5602 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 05:25 UTC: 2101 acessos integrais, 1938 cópias, 163 leituras sem cópia, 2509 pendentes e 5603 recibos. Um novo acesso integral confirmado e um PDF original com licença CC BY 4.0 depositado com atribuição. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 05:54 UTC: 2102 acessos integrais, 1939 cópias, 163 leituras sem cópia, 2508 pendentes e 5605 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 06:26 UTC: 2103 acessos integrais, 1939 cópias, 164 leituras sem cópia, 2507 pendentes e 5607 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 06:56 UTC: 2104 acessos integrais, 1940 cópias, 164 leituras sem cópia, 2506 pendentes e 5608 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 07:25 UTC: 2106 acessos integrais, 1941 cópias, 165 leituras sem cópia, 2504 pendentes e 5610 recibos. Dois novos acessos integrais confirmados; um PDF licenciado depositado e outro mantido no acervo de trabalho. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 07:55 UTC: 2108 acessos integrais, 1943 cópias, 165 leituras sem cópia, 2502 pendentes e 5613 recibos. Dois novos acessos integrais confirmados; um PDF licenciado depositado e outro mantido no acervo de trabalho. Nenhuma decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 08:25 UTC: 2110 acessos integrais, 1945 cópias, 165 leituras sem cópia, 2500 pendentes e 5615 recibos. 2 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 09:25 UTC: 2112 acessos integrais, 1947 cópias, 165 leituras sem cópia, 2498 pendentes e 5623 recibos. 2 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 09:55 UTC: 2113 acessos integrais, 1947 cópias, 166 leituras sem cópia, 2497 pendentes e 5627 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 11:56 UTC: 2114 acessos integrais, 1948 cópias, 166 leituras sem cópia, 2496 pendentes e 5637 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 13:24 UTC: 2115 acessos integrais, 1948 cópias, 167 leituras sem cópia, 2495 pendentes e 5645 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 13:54 UTC: 2117 acessos integrais, 1949 cópias, 168 leituras sem cópia, 2493 pendentes e 5646 recibos. 2 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 14:56 UTC: 2118 acessos integrais, 1950 cópias, 168 leituras sem cópia, 2492 pendentes e 5650 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.

Corte auditado de 20/12/2026 às 16:54 UTC: 2119 acessos integrais, 1951 cópias, 168 leituras sem cópia, 2491 pendentes e 5662 recibos. 1 novo(s) acesso(s) confirmados. Nenhum depósito público nem decisão de elegibilidade. Os cortes não devem ser somados.
