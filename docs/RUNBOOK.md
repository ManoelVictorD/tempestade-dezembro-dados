# Runbook

Nova coleta: atualizar data/raw/recortes.csv e manifest.json com fonte e data,
rodar python scripts/reproduzir.py, conferir testes e publicar. Frescor
vencido reprova de propósito: coletar antes de republicar. Ingestão real:
scripts/ingerir_municipios.py com o contrato documentado no README.

## Postmortem sem culpa (ESP-10, 2026-12-23)

Incidente relevante fechado ganha registro escrito neste repositorio:
impacto, linha do tempo, causas contribuintes e acoes preventivas com
dono e prazo, revisado antes de fechar. Sem apontar pessoa como causa:
o sistema e que falhou. Fonte do criterio: Google SRE Book, capitulo
15, Postmortem Culture, inserido no catalogo em 2026-12-22. Superficie
operada aqui: painel estatico de recorte datado de avisos publicos, sem servidor. A licao vira criterio, teste ou trava
quando couber, e o registro fica ligado ao commit da correcao.

## Subida do painel

Instalar o ambiente Python do `pyproject.toml`, reproduzir a análise
com `python3 scripts/reproduzir.py` e servir o painel local com
`python3 scripts/servidor_painel.py`, que entrega somente a pasta
`docs/` em 127.0.0.1 com porta efêmera. Publicação é o commit do
painel versionado; coleta nova dos avisos do INMET entra por
`data/raw/recortes.csv` com fonte e data no manifesto antes de
qualquer republicação.

## Saúde e sinais

Saúde é frescor dentro da validade, testes verdes e painel abrindo sem
erro de console: `python3 scripts/check_frescor.py` e
`python3 scripts/check_console.py` são os sinais mínimos. Frescor
vencido reprova de propósito, porque aviso de tempestade velho
apresentado como atual induz decisão errada; coletar antes de
republicar.

## Diagnóstico de falha

Contagem que não bate: conferir primeiro o recorte declarado por dia e
severidade e o manifesto da coleta, depois reproduzir com
`python3 scripts/reproduzir.py` e comparar com o relatório gerado.
Ingestão quebrada: `scripts/ingerir_municipios.py` segue o contrato do
README; município fora do contrato entra como falha nomeada, nunca
descartado em silêncio.

## Rollback

Página estática versionada: voltar o commit do painel restaura a
versão anterior. Dado errado não espera rollback: corrige o recorte,
reconstrói, republica na mesma passada e registra no CHANGELOG com a
fonte que sustenta a correção.

## Escalação e papéis

Quem mantém é o dono do repositório. Erro de dado vai para issue com
fonte e data; vulnerabilidade segue o canal privado do SECURITY.md.
Incidente relevante fechado ganha postmortem sem culpa com dono e
prazo registrados.
