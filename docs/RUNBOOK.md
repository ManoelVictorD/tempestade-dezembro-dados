# Operação do tempestade-dezembro-dados

Análise reproduzível, em DuckDB e Polars, de onde o aviso de tempestade
do INMET se repete em dezembro de 2026, por município, UF e severidade.
É recorte datado de avisos públicos, sem servidor: operar é manter a
coleta honesta, porque aviso de tempestade velho lido como atual
assusta ou tranquiliza sem base.

## Nova coleta e subida

A coleta dos avisos do INMET entra por `data/raw/recortes.csv`, com
fonte e data no manifesto, e o painel se regenera com
`python3 scripts/reproduzir.py` no ambiente declarado no
`pyproject.toml`. Para conferir localmente, `python3
scripts/servidor_painel.py` entrega somente a pasta `docs/` em
127.0.0.1, com porta efêmera. Publicação é o commit do painel
versionado, depois de testes verdes e contagem conferida por dia.

## Saúde do recorte

Saúde aqui é frescor dentro da validade, testes verdes e painel
abrindo sem erro de console, medidos por
`python3 scripts/check_frescor.py` e `python3 scripts/check_console.py`.
Frescor vencido reprova de propósito: o recorte é de dezembro de 2026 e
não pode fingir que continua coletando. Vencida a validade, ou coleta
nova entra com fonte e data, ou o painel declara o recorte encerrado.

## Diagnóstico de contagem divergente

Contagem de municípios por dia que não bate se confere primeiro no
recorte declarado por dia e severidade e no manifesto da coleta, e
depois reproduzindo com `python3 scripts/reproduzir.py` contra o
relatório gerado. Na ingestão, `scripts/ingerir_municipios.py` aplica o
contrato do README: município fora do contrato vira falha nomeada,
nunca é descartado em silêncio para a conta fechar.

## Rollback

Página estática versionada: reverter o commit do painel restaura a
versão anterior. Se o problema é dado errado, o caminho é corrigir o
recorte, reconstruir, republicar na mesma passada e registrar no
CHANGELOG a fonte da correção, em vez de esconder o erro num rollback.

## Postmortem e escalação

Incidente relevante fechado ganha registro escrito neste repositório:
impacto, linha do tempo, causas contribuintes e ações preventivas com
dono e prazo, revisado antes de fechar e ligado ao commit da correção.
O critério vem do capítulo 15 do Google SRE Book, Postmortem Culture,
inserido no catálogo em 2026-12-22, e a regra é não apontar pessoa como
causa. Erro de dado vai para issue com fonte e data; vulnerabilidade
segue o canal privado do SECURITY.md. O mantenedor é o dono do repo.
