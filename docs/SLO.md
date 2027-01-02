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

## Ensaio de recuperacao de desastre (DiRT, 2027-01-01)

Servico em producao: o painel publicado com a analise de
repeticao de alertas de dezembro. Ensaio periodico planejado, a
cada rotacao de especialistas: simular a indisponibilidade da
fonte de dados e a publicacao de um artefato com recorte errado,
medindo a volta ao ultimo artefato bom e a correcao publica da
data e da fonte exibidas. Regras de engajamento escritas antes:
emergencia real prevalece, ensaio fora do pico de consulta em
temporal, parada imediata se o painel real mostrar numero errado.
Comando e comunicacao exercitados junto, registro com hora e
HEAD. Esperado contra observado: ranking volta ao artefato bom e
nenhum municipio muda de classe sem dado novo. Achado vira
correcao com dono e prazo, provada em novo ensaio.

## Quando chamar uma pessoa (ESP-20, 2027-01-02)

Pessoa entra quando o painel publicado mostrar numero errado sobre municipio em alerta ou a fonte mudar de formato e a reproducao quebrar com a analise no ar, porque numero com cara de fato orienta decisao de quem le. A acao esperada e tirar o numero do ar ou marcar o recorte como vencido ate a conta fechar de novo. Atraso de coleta sem publicacao nova, ou ajuste de metodologia, segue o fluxo normal de revisao sem acordar ninguem.
