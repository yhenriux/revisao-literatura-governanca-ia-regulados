# Verificação técnica da Etapa 3

**Ensaio de integração em 3 de dezembro de 2026 (horário de Brasília).** Os resultados abaixo são de um teste limitado a duas páginas de três identificadores por rota, não da busca formal. As consultas foram executadas com os parâmetros fixados no protocolo e os resultados não serão incorporados à contagem PRISMA.

| Rota | Ocorrências na amostra |
|---|---:|
| OpenAlex: núcleo | 6 |
| OpenAlex: setorial | 6 |
| OpenAlex: português/espanhol | 6 |
| PubMed: núcleo | 6 |
| Europe PMC: núcleo | 6 |
| DOAJ: núcleo | 6 |
| DOAJ: setorial | 6 |
| DOAJ: português/espanhol | 3 |
| Total de ocorrências de teste | 45 |

Os oito manifestos foram recuperados sem erro no conjunto consolidado. A última rota DOAJ terminou na primeira página porque a fonte devolveu três registros. A rota OpenAlex português/espanhol foi repetida isoladamente após uma interrupção local antes da resposta; o diretório incompleto não foi usado na consolidação. O ensaio da fila preservou as 45 ocorrências, formou 43 relatos candidatos e manteve dois pares de identidade para conferência. Todos os campos de decisão humana ficaram vazios. O script recusou promover a amostra a fila formal. Cinco testes automatizados também passaram, incluindo bloqueio para registro OSF não confirmado, paginação, conflito de identificadores e preservação de proveniência.

**Saída esperada após o registro público:** execução integral das oito rotas, manifesto e conciliação por rota, relatório de deduplicação e fila privada para triagem. A busca por citações será registrada separadamente quando houver referências-base verificadas. O ensaio não comprova cobertura, completude da futura exportação ou elegibilidade.
