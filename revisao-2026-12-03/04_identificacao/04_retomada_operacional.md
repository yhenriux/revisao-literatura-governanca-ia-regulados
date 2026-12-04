# Retomada operacional das buscas

A conexão com o Europe PMC fechou durante uma requisição, e processos interrompidos deixaram páginas do OpenAlex sem manifesto completo. Uma rota parcial não é considerada concluída. A retomada agora salva antes de avançar o conteúdo original de cada resposta, sua URL literal, hora UTC e SHA-256. Se a execução for interrompida, só reaproveita a resposta com recibo completo e hash íntegro para a mesma requisição. A paginação normal continua recusando alterações do total e identificadores repetidos.

O código [retomar_checkpoint.py](04_scripts/retomar_checkpoint.py) atua sobre a execução privada já registrada. Não muda consultas, filtros, corte, fontes, elegibilidade ou o commit público do protocolo. A versão de recuperação preserva tentativas incompletas e não duplica rotas já conciliadas. Recibos mais antigos que oito horas ou com divergência exigem nova tentativa preservando a anterior, não fusão automática. Os dados e recibos privados ficam no ambiente de execução; as contagens só serão reportadas após auditoria.

Comando: python retomar_checkpoint.py --workspace PASTA_PRIVADA_COM_SNAPSHOT_DA_EXECUCAO.
