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
