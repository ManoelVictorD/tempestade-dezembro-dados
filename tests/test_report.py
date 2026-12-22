import json
from pathlib import Path

from tempestade_dezembro_dados.demo import gerar_municipios_demo
from tempestade_dezembro_dados.ingestao import ranquear
from tempestade_dezembro_dados.report import renderizar_dados_painel, renderizar_relatorio

RAIZ = Path(__file__).resolve().parents[1]


def test_renderizar(tmp_path):
    metricas = json.loads((RAIZ / "data" / "processed" / "metricas.json").read_text())
    relatorio = renderizar_relatorio(metricas, tmp_path)
    texto = relatorio.read_text(encoding="utf-8")
    assert "3.245" in texto and "1.352" in texto and "<script" not in texto
    ranking = ranquear(gerar_municipios_demo(20261222))
    dados = renderizar_dados_painel(metricas, ranking, tmp_path)
    assert dados.read_text(encoding="utf-8").startswith("window.DADOS_TEMPESTADE = ")
