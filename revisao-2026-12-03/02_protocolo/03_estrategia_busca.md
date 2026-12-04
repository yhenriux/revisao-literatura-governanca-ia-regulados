# Estratégia de busca para execução formal

**Janela de elegibilidade:** 1 de janeiro de 2020 a 3 de dezembro de 2026, inclusive. A data de execução de cada consulta é registrada separadamente. A elegibilidade usa a primeira publicação pública revisada por pares, validada no relato; os campos indexados podem divergir. Não filtrar idioma na recuperação.

## Rotas e consultas literais

As expressões e os parâmetros reproduzíveis estão definidos nos arquivos abaixo. O tamanho de página dos pilotos é demonstrativo, não um limite de seleção ou coleta.

| Rota | Fonte e arquivo | Regra da busca formal |
|---|---|---|
| Núcleo multidisciplinar | OpenAlex, [consulta núcleo](../pilotos/2026-12-03-calibracao/testar_consultas.py) | Campo de título e resumo. Usar páginas básicas contíguas, com intervalo fixo de publicação e até 100 itens por página. Se ultrapassar 10.000, particionar por intervalos de datas sem lacunas ou usar cursor com chave pessoal gratuita. Reconciliar cada partição. [Paginação OpenAlex](https://help.openalex.org/api/paging/) |
| Núcleo biomédico primário | PubMed, [consulta núcleo](../pilotos/2026-12-03-calibracao/testar_consultas.py) | ESearch com `[tiab]` e datas explícitas; recuperar a lista inteira de PMIDs por deslocamento e cruzar com metadados em lotes. Se houver limite de recuperação, particionar temporalmente e reconciliar as partições. [E-utilities](https://www.ncbi.nlm.nih.gov/books/NBK25499/) |
| Complemento biomédico | Europe PMC, [consulta núcleo](../pilotos/2026-12-03-calibracao/testar_consultas.py) | `TITLE_ABS`, filtro `FIRST_PDATE` e paginação pelo cursor documentado. Preservar a informação de pré-print e seu vínculo com o artigo revisado. [API](https://europepmc.org/RestfulWebService) |
| Complemento de periódicos abertos | DOAJ, [consulta núcleo](../pilotos/2026-12-03-calibracao/testar_consultas.py) | Busca de artigos no índice, com paginação numerada. Exportar todos os resultados; verificar a data no relato, pois metadados de ano e mês podem não identificar o dia. [API](https://doaj.org/api/v4/docs) |
| Cobertura setorial e multilíngue | OpenAlex e DOAJ, [consultas complementares](../pilotos/2026-12-03-calibracao/testar_buscas_complementares.py) | Executar o braço setorial (finanças, seguros e serviços públicos) sem exigir o vocabulário de governança e o braço português/espanhol. Registrar as quatro rotas separadamente. |
| Citações | Referências elegíveis verificadas e revisões contextuais diretamente relacionadas | Uma geração de referências anteriores e posteriores: examinar referências bibliográficas e citações de cada registro-fonte quando houver identificação. Registrar ID do registro-fonte, sentido, fonte de citações, data, identificadores devolvidos e sobreposição. Não iniciar nova expansão a partir dos registros descobertos por essa mesma rodada. |

SciELO e DBLP não são bases formais nesta estratégia: as rotas testadas não entregaram exportação verificável. Crossref é conferência bibliográfica, não fonte de busca temática. Ausência de assinatura institucional não implica texto integral aberto. Nenhum relato entra pelo simples fato de ser recuperado.

## Controle de cobertura e execução

- O [piloto de calibração](../pilotos/2026-12-03-calibracao/README.md) verificou a sintaxe das oito rotas temáticas e testou pares de indexação/consulta. Houve falhas de recuperação em bases que indexam um controle. A busca combina fontes e rastreamento por citações, sem afirmar cobertura exaustiva. Os controles testados concentram-se em saúde e em um comparador conceitual; isso não estima cobertura dos demais setores.
- Registrar por consulta: URL/expressão literal, plataforma, campos, filtros, data/hora/fuso, total inicial, páginas, IDs distintos e divergências. Manter respostas ou campos redistribuíveis segundo os termos da fonte. Não publicar credenciais nem conteúdo restrito.
- Se houver erro transitório, respeitar o limite da fonte, repetir de forma espaçada e registrar o retorno. Se a coleta ficar parcial, não tratá-la como completa: corrigir a rota, documentar substituição ou declarar a perda de cobertura antes da triagem. Conservar todas as ocorrências e deduplicar somente na etapa prevista.
- A atualização futura, se houver, repete as rotas fixadas e identifica a nova data de corte, os novos registros e quaisquer emendas. A coleta formal só ocorre após o registro externo do protocolo.

## Emenda A03. Resgate terminológico em setores regulados

Depois de conferir o commit público do protocolo e da emenda, executar três braços OpenAlex (finanças e governança; seguros; serviços públicos) e um Europe PMC (segurança clínica) além das oito rotas iniciais. Ver [expressões e parâmetros](../03_coleta/03_strings_busca.json) e [ensaio comparativo](../03_coleta/03_melhoria_cobertura.md). Registrar totais por rota e deduplicar preservando origem. A inclusão ainda exige LLM, função conversacional e nexo regulatório; janela, bases e síntese não mudaram.
