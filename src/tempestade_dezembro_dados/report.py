"""Relatorio estatico sem JavaScript e dados do painel interativo."""

from __future__ import annotations

import html
import json
from pathlib import Path

from .build import RAIZ


def _fmt(valor: float) -> str:
    return f"{valor:,.0f}".replace(",", ".")


def renderizar_relatorio(metricas: dict, raiz: Path = RAIZ) -> Path:
    publicados = metricas["publicados"]
    derivados = metricas["derivados"]
    linhas_recortes = "".join(
        "<tr>"
        f"<td>{html.escape(r['descricao'])}</td>"
        f"<td>{html.escape(r['valor'] or 'nao publicado')}</td>"
        f"<td>{html.escape(r['status'])}</td>"
        f"<td>{html.escape(r['fonte'])}, {html.escape(r['data_fonte'])}</td>"
        "</tr>"
        for r in metricas["recortes"]
    )
    topo = "".join(
        "<tr>"
        f"<td>{m['posicao']}</td><td>{html.escape(m['municipio'])} ({m['uf']})</td>"
        f"<td>{m['dias_alerta']}</td><td>{html.escape(m['classe_repeticao'])}</td>"
        f"<td>{html.escape(m['severidade_maxima'])}</td>"
        f"<td>{m['indice_pressao']:.2f}</td><td>{html.escape(m['faixa'])}</td>"
        "</tr>"
        for m in metricas["demonstracao"]["topo_ranking"]
    )
    pagina = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src data:; base-uri 'none'; form-action 'none'">
<title>Tempestade de Dezembro em Dados: relatorio</title>
<style>
body{{font-family:Verdana,Geneva,sans-serif;background:#eef1f6;color:#17203a;margin:0;padding:2rem 1rem}}
main{{max-width:62rem;margin:0 auto}}h1{{color:#5b2ea6;font-size:2.2rem}}
table{{border-collapse:collapse;width:100%;background:#ffffff;margin:1rem 0}}
th,td{{border:1px solid #b9c2d8;padding:.5rem;text-align:left}}
.aviso{{border-left:.4rem solid #e8a00c;padding:.5rem 1rem;background:#ffffff}}
</style>
</head>
<body>
<main>
<h1>Onde o aviso de tempestade se repete</h1>
<p>Em 20/12/2026, o INMET manteve alerta de tempestade de perigo
potencial para <strong>{_fmt(publicados['municipios_alerta_2026_12_20'])} municipios</strong>
de {_fmt(publicados['estados_alerta_2026_12_20'])} estados, com chuva de 20 a 30 mm por
hora ou ate 50 mm no dia, ventos de 40 a 60 km/h e granizo. Em
21/12/2026, novo alerta alcancou
<strong>{_fmt(publicados['municipios_alerta_2026_12_21'])} municipios</strong> de
{_fmt(publicados['estados_alerta_2026_12_21'])} estados. O total caiu
{_fmt(abs(derivados['variacao_municipios_20_para_21']))} municipios
({str(derivados['variacao_municipios_pct']).replace('.', ',')}%), mas variacao de total
nao prova repeticao: a lista de municipios de cada dia e a sobreposicao
entre os dois dias nao foram publicadas no recorte coletado.</p>
<p class="aviso">O ranking abaixo usa serie de demonstracao sintetica,
com semente declarada, porque o microdado municipal dos avisos ainda
nao foi publicado no recorte. Nenhum municipio real aparece no ranking
de demonstracao. A ingestao real, pronta e testada, calcula a repeticao
de verdade assim que a lista por municipio e dia existir.</p>
<h2>Recortes declarados</h2>
<table><thead><tr><th>Recorte</th><th>Valor</th><th>Status</th><th>Fonte e data</th></tr></thead>
<tbody>{linhas_recortes}</tbody></table>
<h2>Topo do ranking de demonstracao</h2>
<table><thead><tr><th>Posicao</th><th>Municipio</th><th>Dias de aviso</th><th>Classe</th><th>Severidade maxima</th><th>Indice</th><th>Faixa</th></tr></thead>
<tbody>{topo}</tbody></table>
<p>Recorte valido ate {html.escape(metricas['validade_ate'])}. Pipeline
reproduzivel com DuckDB e Polars conferindo os mesmos agregados.</p>
</main>
</body>
</html>
"""
    destino = raiz / "report" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(pagina, encoding="utf-8")
    return destino


def renderizar_dados_painel(metricas: dict, ranking: list[dict], raiz: Path = RAIZ) -> Path:
    dados = {
        "publicados": metricas["publicados"],
        "derivados": metricas["derivados"],
        "recortes": metricas["recortes"],
        "validade_ate": metricas["validade_ate"],
        "ranking_demo": ranking,
    }
    destino = raiz / "docs" / "data.js"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(
        "window.DADOS_TEMPESTADE = "
        + json.dumps(dados, ensure_ascii=False, sort_keys=True)
        + ";\n",
        encoding="utf-8",
    )
    return destino
