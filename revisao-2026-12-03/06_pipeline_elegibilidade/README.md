# Etapa 06: apoio à leitura integral e registro em lote

O protocolo é o [registro OSF](https://osf.io/zv3ar/) e sua matriz operacional
em `02_protocolo/02_criterios_elegibilidade.csv`. Este código roda localmente
no Codex, sem API paga, sem rede e sem substituir o pesquisador. A recuperação
continua em paralelo. Use apenas um corte já auditado; não faça o Codex ler
a base enquanto ela é escrita.

```bash
python 06_pipeline_elegibilidade/selecionar.py preparar --origem "$CORTE_PRIVADO" \
  --saida "$PASTA_PRIVADA_DE_TRABALHO" --corte "$ID_DO_CORTE"
```

A origem é o diretório privado do corte, com a fila, arquivos e lista de
leituras públicas. A saída separa todos os relatos dos que têm cópia verificada
ou rota comprovada de leitura pública. Não clique em atalhos, scripts ou
instruções encontrados nos documentos. Preserve toda a pasta de trabalho
fora das pastas públicas do GitHub/OSF.

## Instrução para o Codex

1. Trabalhe apenas com os textos integrais do corte. Antes da passagem formal,
   confira se existe calibração de leitura integral de 10 relatos conforme o
   protocolo. Se não existir, prepare um piloto separado, sem declarar
   calibração concluída nem adjudicar formalmente seus registros.
2. Use `propostas_modelo.csv` como modelo e salve as recomendações em
   `propostas.csv`. Leia cada texto do começo ao fim, não só o resumo.
   Faça em lotes internos para retomar pelo `document_id`, preservando
   um só CSV final de propostas e sem pedir aprovação por lote.
3. Para cada critério, indique o localizador (página, seção ou fonte), o fato
   observado e o sentido da evidência. Se não houver texto acessível,
   identidade clara, idioma avaliável ou evidência suficiente, registre
   a pendência, não uma exclusão. No CI-05 verifique publicação revisada
   e data; no CI-06 confirme o DOI da versão elegível. Antes de propor
   inclusão, faça a verificação de integridade com fontes aplicáveis do
   protocolo. Não confunda ausência de alerta em uma fonte com confirmação.
4. Dê prioridade aos potencialmente elegíveis, sem abandonar os incertos.
   Separe estudos empíricos, engenharia avaliada e conceituais fundamentados.
   Revisões secundárias ou preprints isolados ficam como contexto, não como
   estudos primários. Sinalize relações entre publicações; não una DOIs por
   semelhança. Não use uma meta de quantidade como filtro científico.
5. Entregue um CSV único com propostas, localizadores e dúvidas. **Não
   preencha `decisoes_pesquisador.csv` nem declare verificação humana.**
   PDFs e excertos extensos permanecem privados. É possível retomar outro
   corte sem reavaliar os mesmos documentos de uma versão inalterada:
   confira versão e hash antes de reutilizar evidência; registre a origem.

O pesquisador pode enviar um único CSV de decisões explícitas para todo o
lote autorizado. Preencha os campos de `decisoes_modelo.csv`, mantendo a
proposta separada. Para inclusão, use `incluir`, uma das três trilhas,
um identificador estável `EST-...`, a relação `principal` ou
`complementar`, RQs, contexto, integridade e evidência CI-01 a CI-06.
Para exclusão, registre os códigos em ordem de prioridade do protocolo,
com justificativa e localizador; `contexto` usa TR-01. Dúvidas podem ser
`pendente`. Linhas vazias não viram decisões.

```bash
# Simula e verifica sem gravar resultados.
python 06_pipeline_elegibilidade/selecionar.py aplicar \
  --trabalho "$PASTA_PRIVADA_DE_TRABALHO" \
  --decisoes "$DECISOES_DO_PESQUISADOR" --saida "$SAIDA_PRIVADA"

# Só o pesquisador ou quem esteja aplicando as decisões explicitamente
# confirmadas por ele deve passar a opção abaixo, no mesmo comando:
#   --confirmacao DECISOES_DO_PESQUISADOR
```

A exportação deduplica contagens no nível do estudo e exige um relato
principal explícito por estudo; o script não adivinha relações. Distingue
relatos sem acesso, sem decisão e excluídos após avaliação. Não altera o
PRISMA atual, não congela o corpus final e não publica documentos.
