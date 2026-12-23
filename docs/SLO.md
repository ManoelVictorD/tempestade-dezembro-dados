# SLO

Painel no GitHub Pages com verificação de disponibilidade no workflow de
uptime; recorte com validade declarada e gate de frescor; CI verde no HEAD
publicado como condição de declaração de pronto.

## Orcamento de erro e taxa de queima (ESP-10, 2026-12-23)

Objetivo de disponibilidade do painel: 99% das verificacoes horarias
do workflow de uptime no mes, orcamento de erro de 1%. Queima de 6 ou
mais em janela longa de 24 h com janela curta de 1 h e incidente; 3
ou mais em 72 h com 6 h e correcao priorizada; 1 ou mais em 30 dias
com 72 h revisa o orcamento. Recorte vencido reprova o gate de
frescor ate atualizar a fonte ou retirar o texto. Rollback em
`docs/ROLLBACK.md` e postmortem sem culpa em `docs/RUNBOOK.md`.
