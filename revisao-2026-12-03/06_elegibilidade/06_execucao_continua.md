# Recuperação contínua: implantação e verificação

Em 6 de dezembro de 2026, o processamento passou de janelas agendadas para um supervisor ativo no executor em nuvem, com fila persistente em SQLite. A aquisição inicia a próxima tarefa quando um trabalhador fica livre; não aguarda relatórios, nem um intervalo fixo entre lotes. Cada serviço conserva seu limite e pausa. Descoberta e auditoria rodam em processos separados. A retomada reaproveita os resultados e a fila registrada.

## Evidência da transição

Horários de Brasília, extraídos do log:

- **09:49:47**: o supervisor iniciou o trabalhador contínuo após a janela anterior consolidar 56 tentativas e 27 novas cópias.
- **09:49:53**: o processo de auditoria fechou uma fotografia independente com **694 cópias** e **31 textos disponíveis apenas para leitura**. A recuperação não parou para essa conferência.
- **09:49:56**: oito trabalhadores ativos.
- **09:50:39**: o mesmo processo já havia persistido **34 tentativas** e **10 novas cópias** desde a transição. Essas 10 não pertencem ao corte anterior.

## Limite de infraestrutura

A execução observada permanece contínua enquanto o executor em nuvem estiver ativo. O teste com processo destacado do terminal não sobreviveu à saída do shell neste ambiente; foi usado um supervisor em primeiro plano com sessão ativa. Um vigia não inicia novas rodadas se o processo estiver saudável: só retoma após falha ou suspensão real. A capacidade de executar com o ambiente suspenso não foi comprovada.

O GitHub Actions hospedado tem [limite documentado de seis horas por job](https://docs.github.com/en/actions/reference/limits) e o repositório público não é um destino para o banco ou o acervo privado. Não foi contratado serviço pago nem usado executor não autorizado. Elegibilidade permanece pausada.
