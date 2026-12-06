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
