# Validação bibliográfica em lotes: recorte auditado

Foi confirmado o uso de filtros DOI repetidos no [Crossref](https://www.crossref.org/documentation/retrieve-metadata/rest-api/rest-api-filters/) com três controles conhecidos. A execução de 20 lotes de 30 identificadores retornou 595 registros de 600 solicitados; o código verifica por igualdade o conjunto devolvido e guarda a consulta, data e hash do bruto. Itens não retornados seguem verificação individual em Crossref e DataCite, sem inferência de ausência ou de exclusão. O procedimento é de leitura gratuita, sem credenciais e sem requisições concorrentes.

No recálculo documentado, 667 dos 4.857 DOIs distintos declarados nas fontes tinham resultado consolidado: 664 devolveram metadados no registro bibliográfico e 3 não foram localizados pelos dois serviços. A correspondência foi verificada separadamente: 656 relatos tiveram DOI e título confirmado por igualdade normalizada, 11 apresentaram título próximo e 7 título divergente; estes últimos exigem conferência adicional. Mais de um relato pode declarar o mesmo DOI. A validação do DOI não determina elegibilidade ou ausência de retratação.

**Prévia auditada da identificação:** 7.437 ocorrências = 2.117 duplicações justificadas + 5.320 relatos provisórios. Foram 443 fusões adicionais após o primeiro recálculo da base unificada, sem mudar a coleta. A auditoria verificou novamente as 18 rotas, os 92 brutos, as relações de citação e os vínculos por ID. Foram encontradas 11 relações depositadas entre relatos com alvo presente na base, sem fusão por essa evidência.

Dos 299 pares que ainda aparecem na saída, 253 devem permanecer separados com a evidência disponível; 34 compartilham DOI ainda não adjudicado e 12 têm correspondência bibliográfica forte sem evidência suficiente para fusão automática. A base não foi congelada. A triagem ainda não começou. Este recorte substitui apenas os números provisórios da deduplicação, não o protocolo nem a cronologia.

[Contagens](04_prisma_contagens_doi_lotes_preliminares.json) · [Fluxo de identificação](04_prisma_doi_lotes_preliminar.mmd)
