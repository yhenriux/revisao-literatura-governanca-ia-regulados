# Recuperação em lote de textos completos

O executor complementa, sem substituir, a trilha de recuperação original. Ele importa os 4.610 relatos, as rotas catalogadas e os recibos anteriores. Mantém fila transacional em SQLite (WAL), usa até oito trabalhadores por padrão, executa uma solicitação por anfitrião de cada vez e serializa a validação DOI no Crossref. URLs já processadas e recusas registradas ficam fora da nova fila operacional. Uma falha transitória nova tem descanso mínimo configurado e só uma nova tentativa; não há repetição automática de 401/403 nem redirecionamento. Um domínio previamente limitado entra em pausa e o executor não tenta contornar a limitação. Não usa login, pagamento, CAPTCHA ou acesso institucional. Rotas que dependem de outra estratégia (por exemplo, reconciliação de versão, catálogo só com página ou DOI, APIs com credenciais, busca exata de título) permanecem na matriz.

## Executar

Requer Python 3.10+ (biblioteca padrão) e Poppler (pdftotext); o módulo de validação editorial é chamado no diretório privado de execução. Dados privados, PDFs sem autorização, banco SQLite e recibos não fazem parte deste código público.

```bash
python 06_pipeline_recuperacao/recuperar.py --raiz /caminho/da/etapa06 --somente-inventario
python 06_pipeline_recuperacao/recuperar.py --raiz /caminho/da/etapa06 --workers 8 --segundos 160 --timeout 14
python 06_pipeline_recuperacao/exportar_auditoria.py --raiz /caminho/da/etapa06 --indice-publicado /caminho/indice_licencas.csv
```

Na raiz indicada, preserve `privado/06_fila_documentos.csv`, `06_rotas_texto_integral.csv`, `06_cobertura_por_documento.csv`, os recibos `privado/tentativas/`, `privado/06_fulltext/` e `registrar_pdf_dirigido.py` (copie o validador desta pasta quando necessário). O passo de auditoria pede também os arquivos consolidados da Etapa 06; o índice público informa o que já foi redistribuído. Os scripts anteriores de descoberta por OpenAIRE e Europe PMC e de recuperação em PMC, repositórios e editoras continuam complementares. Antes da exportação final, regenere a consolidação e os controles da Etapa 06 a partir dos recibos. Não rode dois executores de aquisição contra o mesmo acervo. Sem serviço persistente do ambiente, execute por janelas e retome o SQLite: janela agendada não significa processo contínuo.

A aquisição verifica formato, integridade, título, autoria, DOI, ano e completude; a autorização de redistribuição é verificada em uma etapa separada. Um preprint ou um título parecido não é automaticamente substituto de um relato publicado. O histórico real mantém elegibilidade e desfecho editorial separados do acesso. Não tratar URL, acesso para leitura, arquivo, licença, elegibilidade ou inclusão como equivalentes. Não declarar o relato indisponível enquanto houver rota legítima aplicável não investigada.

## Relações entre versões

`descobrir_datacite.py --limite 100` testa a [API pública de metadados DataCite](https://support.datacite.org/docs/rest-api) com consultas em lote por [identificador relacionado](https://support.datacite.org/docs/queries). As respostas completas, limites e pistas ficam na área de trabalho. Um DOI relacionado não substitui o DOI da publicação; não se transfere arquivo com base apenas na relação declarada. Resultados que exigem paginação são subdivididos, e as limitações externas permanecem registradas.

## Executor contínuo e auditoria paralela

Use `bash 06_pipeline_recuperacao/supervisionar.sh` em um executor autorizado e mantido ativo. O supervisor assume o lock quando a operação anterior terminar, mantém os trabalhadores em execução e reinicia o processo após falhas locais limitadas. O trabalhador contínuo repõe tarefas assim que um slot fica livre, sem esperar o fim de um lote. Cada anfitrião tem concorrência máxima de um, pausas persistentes próprias e um teto adaptativo de trabalhadores em função dos erros temporários recentes. A descoberta bibliográfica roda em processos separados, com cache, limites independentes e sem escrita concorrente nos recibos de um PDF.

O processo de relatórios lê uma fotografia dos recibos e arquivos já confirmados. Reconcilia hashes e o fluxo PRISMA sem interromper quem está baixando. Depois, publica um ponteiro de catálogo validado para o executor testar novas URLs aplicáveis. Os logs de batimento registram volume, trabalhadores ativos e produtividade. Se o host for suspenso pela plataforma, o processo não pode executar fora dele; a retomada carrega o SQLite e os recibos persistidos. Um vigia apenas detecta e retoma falhas da infraestrutura, não define a duração dos lotes.

O executor hospedado no GitHub limitaria a jornada de cada job e não tem acesso ao acervo de trabalho privado. Não se transfere SQLite, arquivos restritos ou chaves ao repositório público. O mesmo código pode rodar num executor persistente autorizado e protegido, sem mudar a fila nem os critérios da revisão.

## Escalonamento adaptativo

O supervisor oferece tetos de 8, 16 e 32 trabalhadores, sem aumentar o limite individual de um download por domínio nem a serialização do validador Crossref. Os tetos são testados em janelas observacionais sobre trabalho real, não em novas solicitações repetidas. A fila repõe cada vaga liberada de imediato, priorizando fontes independentes. O aumento só é mantido se houver diversidade de fontes, amostra observável e ganho de cópias confirmadas. Picos de falha reduzem a simultaneidade global; respostas não PDF repetidas adiam a rota de um serviço sem suspender os demais. O arquivo de benchmark informa quando a pressão da fila ou da fonte impede comparação. Uma extrapolação de janela curta não é estimativa do desempenho até o fim da RSL.

Cada tarefa tem lease com chave única de rota, relato e anfitrião. O bloqueio exclusivo do acervo impede dois escritores; após processo encerrado, o próximo dono remove as leases antigas e reimporta os recibos. O novo watchdog monitora batimentos de um grupo de processos local; solicita término gracioso e, se houver travamento persistente, termina o grupo antes de liberar a retomada. Testes não derrubam o trabalhador de produção.

### PubMed Central

A aquisição automatizada não usa URLs do portal de artigos. Para PMCID previamente
identificado, usa o [PMC OAI-PMH](https://pmc.ncbi.nlm.nih.gov/tools/oai/) com
`GetRecord` e `metadataPrefix=pmc`, uma solicitação por vez, fora do horário
de pico, respeitando `Retry-After`. O XML só conta como cópia após confirmação
de DOI, PMCID, título, autoria, ano, corpo e licença no JATS. Uma resposta
negativa do OAI não implica exclusão nem ausência de texto noutra fonte. O
adaptador entra em serviço na próxima partida do supervisor, sem interromper
um worker saudável.

### Zenodo

Para DOI nativo de depósito, o executor usa a [API REST oficial](https://developers.zenodo.org/),
sem acesso autenticado. O mesmo worker mantém o lease do relato e do domínio
durante o estágio de metadados e a obtenção eventual do arquivo. Antes de
baixar, exige DOI da versão, identidade bibliográfica, tipo publicação, licença
aberta, acesso aberto e PDF único. Antes de contar, exige tamanho e checksum
publicados, estrutura PDF, evidência de título e autoria no texto e SHA-256.
O depósito não demonstra revisão por pares. Rotas negativas ficam no histórico.

### HTML editorial

Páginas indicadas como abertas no catálogo podem entrar na fila por domínio
editorial conhecido. A resolução neutra de um DOI não abre uma rota por si só.
O HTML só entra no acervo local se o próprio artigo comprovar DOI, título,
primeira autoria, ano, licença clara e corpo substancial com introdução,
resultados/discussão e referências. A validade da licença para depósito público
é decidida em verificação separada. Redirecionamentos e restrições permanecem
no histórico e não são contornados.

A descoberta complementar usa o [conversor oficial PMC DOI–PMCID](https://pmc.ncbi.nlm.nih.gov/tools/id-converter-api/),
em consultas de até 100 DOIs. Só um pareamento com DOI exato abre uma nova tarefa
OAI; o conteúdo continua exigindo verificação no arquivo. O conversor aguarda
a disponibilidade do domínio, preserva os recibos e não chama a API ao mesmo
tempo que um worker já estiver escrevendo por essa fonte.

### Descoberta complementar de acesso aberto

O [OAI-PMH de artigos do DOAJ](https://doaj.org/docs/oai-pmh/#article-feed) é consultado somente para identificadores de artigos já presentes no catálogo. O módulo `descobrir_doaj_oai.py` só encaminha uma URL direta de fonte autorizada quando o identificador OAI, o DOI e o título coincidem; recusas, limites e tentativas já registradas são preservados. O índice não é prova de licença, disponibilidade do texto nem decisão de elegibilidade. A URL encaminhada continua passando pelo mesmo controle de domínio e pela conferência do arquivo. Os recibos brutos ficam no acervo de trabalho e não são publicados automaticamente.

### PDFs editoriais SCITEPRESS

Uma ligação pública efetivamente observada no catálogo pode entrar na fila
com `enfileirar_scitepress.py`; não geramos endereços apenas a partir do DOI.
O script exige DOI da fila e ID do artigo correspondente na URL HTTPS editorial,
não reabre recusas ou tentativas registradas e respeita a fila única e a espera
por domínio. Se a validação automática não conciliar variantes de autoria,
`reconciliar_scitepress.py` pode reexaminar os bytes já armazenados, sem nova
requisição: confere DOI, título, ano, autores, paginação integral e referências.
Confirmação de recuperação não significa elegibilidade nem autorização para
publicar o PDF. A política conservadora do projeto mantém CC BY-NC-ND no acervo privado.

### Revalidar uma cópia já recebida

`python 06_pipeline_recuperacao/revalidar_pdfs.py` verifica apenas os PDFs em quarentena cujo DOI já foi confirmado no cache Crossref do próprio acervo. Com `--doc DOC-…` repetível, também verifica arquivos brutos anteriormente analisados dos relatos nomeados. Use o `registrar_pdf_dirigido.py` desta pasta na raiz de execução. O procedimento substitui o desfecho do mesmo HTTP 200, preservando data e rota, e não consulta a editora nem cria uma nova tentativa. Cópias sem prova documental continuam não confirmadas. A validação de uma cópia não concede licença de redistribuição.
