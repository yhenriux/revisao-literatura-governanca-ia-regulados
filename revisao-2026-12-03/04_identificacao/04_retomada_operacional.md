# Retomada operacional das buscas

A conexão com o Europe PMC fechou durante uma requisição, e processos interrompidos deixaram páginas do OpenAlex sem manifesto completo. Uma rota parcial não é considerada concluída. A retomada agora salva antes de avançar o conteúdo original de cada resposta, sua URL literal, hora UTC e SHA-256. Se a execução for interrompida, só reaproveita a resposta com recibo completo e hash íntegro para a mesma requisição. A paginação normal continua recusando alterações do total e identificadores repetidos.

O código [retomar_checkpoint.py](04_scripts/retomar_checkpoint.py) atua sobre a execução privada já registrada. Não muda consultas, filtros, corte, fontes, elegibilidade ou o commit público do protocolo. A versão de recuperação preserva tentativas incompletas e não duplica rotas já conciliadas. Recibos mais antigos que oito horas ou com divergência exigem nova tentativa preservando a anterior, não fusão automática. Os dados e recibos privados ficam no ambiente de execução; as contagens só serão reportadas após auditoria.

Comando: python retomar_checkpoint.py --workspace PASTA_PRIVADA_COM_SNAPSHOT_DA_EXECUCAO.

Na retomada do núcleo Europe PMC, um ID apareceu em duas páginas. O caso foi recusado. A verificação prévia de recibos agora detecta a sobreposição e isola a tentativa incompatível antes de reexecutar a mesma consulta. Nenhuma ocorrência dessa tentativa conta no total reconciliado.

Para obter continuidade sem cobrança, a chave pessoal gratuita é enviada somente no cabeçalho Authorization e mantida fora do repositório. A execução verifica cota diária gratuita de US$ 1, saldo disponível, zero créditos pré-pagos e limite local conservador antes de consultar. Nenhum token, endereço de contato ou credencial é salvo em consultas, manifestos ou Git. A [documentação do OpenAlex](https://help.openalex.org/access/pricing/) separa cota gratuita de créditos pagos. O acréscimo de autenticação não alterou as buscas congeladas.
