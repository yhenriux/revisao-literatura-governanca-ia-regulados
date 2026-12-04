# Auditoria de abertura da Etapa 05

**Estado:** importação conferida e calibração aberta. Nenhuma decisão humana registrada. Nenhuma exclusão formal e nenhum lote enviado a texto integral.

- A base preserva 5.316 IDs do pacote congelado da Etapa 04; 4.741 têm DOI confirmado e 575 têm alerta de DOI. As duas filas são visões da mesma base.
- Foram identificados 515 relatos sem resumo e três sem título; 33 acumulam ausência de resumo e alerta de DOI. Esses registros não foram removidos.
- Foi preparada e executada a passagem assistida sobre 30 relatos. A planilha para o pesquisador não mostra as propostas. O resultado assistido separado sugere 6 potenciais, 11 incertos, 3 com metadados insuficientes e 10 exclusões a validar. Estes são exemplos de calibração, não medidas de sensibilidade nem decisão oficial.
- A amostra tem dez relatos prováveis, dez de fronteira e dez improváveis; inclui dois resumos ausentes e dois alertas de DOI. A semente, o algoritmo e os hashes de entrada estão em `05_mapa_integridade_e_calibracao.json`. Os estratos foram gerados por regex determinística, não por modelo classificatório.
- A leitura assistida de títulos, resumos e metadados foi feita no ChatGPT (Dot); o identificador exato do modelo não fica exposto nesta execução. Insumo: apenas os 30 relatos sorteados e os critérios do protocolo. Orientação efetiva: propor categoria, código e justificativa, não decidir, preservar dúvidas e distinguir método, tipo e contexto. Os textos, IDs e justificativas individuais ficam em custódia privada.
- Riscos observados antes de comparar com o pesquisador: termos de governança capturam registros de protocolo, preprints e revisão secundária; termos de setor não demonstram nexo regulatório; siglas genéricas confundem IA geral com LLM material. As divergências reais serão medidas só após a revisão humana cega. Não se reportará concordância entre revisores usando IA.
- Controles executados: IDs únicos e amostra sem duplicação, nenhuma decisão preenchida na base, recusa de ID repetido e de exclusão sem fundamentação. A reconciliação das categorias formais só será emitida após validação do pesquisador. A contagem inicial de triagem é zero, medido pela matriz vazia, não estimado.

**Ação para fechar a calibração:** receber a leitura dos 30 relatos pelo pesquisador, conferir especialmente falsas exclusões sugeridas e ajustar o manual se houver evidência. Não alterar critérios sem registro formal.
