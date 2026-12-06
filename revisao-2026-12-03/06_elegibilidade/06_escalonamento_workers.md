# Verificação do escalonamento adaptativo

O executor testou, em sequência, tetos de 8, 16 e 32 trabalhadores em tráfego real. Cada domínio continuou limitado a uma solicitação simultânea e o Crossref continuou serializado. Os tetos não representam o número de trabalhadores efetivamente ativos.

| Teto | Tempo observado | Rotas testadas | Cópias verificadas |
|---|---:|---:|---:|
| 8 | 41,9 s | 7 | 3 |
| 16 | 40,5 s | 9 | 5 |
| 32 | 40,1 s | 8 | 4 |

Não há base para atribuir o maior rendimento ao teto de 16: faltaram fontes independentes para ocupar os trabalhadores, e houve novas rotas liberadas durante a observação. O executor retornou ao teto de 8 e pode retestar quando houver fontes suficientes. Para não sobrecarregar o PMC, a rota PDF entrou em espera após respostas que não eram PDFs. Outros domínios seguiram ativos e rotas novas foram inseridas na mesma fila, sem reinício.

Sete testes locais passaram. Leases de rota, relato e anfitrião impedem que dois trabalhadores assumam o mesmo documento. O teste isolado do watchdog detectou batimento vencido e encerrou o grupo simulado; o processo real não foi derrubado para este teste. Cópias e recibos são persistidos imediatamente. A auditoria registrou 720 cópias e 31 textos só para leitura no corte de 09h55 de Brasília, sem pausar a aquisição.

O ambiente em nuvem encerrou uma sessão na troca de turno, apesar de manter SQLite e recibos. O vigia permite retomada sem duplicar trabalho, mas não garante que o processo fique ativo durante suspensão do ambiente. Não foram usados serviços pagos nem divulgados arquivos privados.
