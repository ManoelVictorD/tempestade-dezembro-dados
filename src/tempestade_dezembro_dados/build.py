"""Pipeline de construcao: valida, calcula em DuckDB e Polars e confere.

Os dois motores calculam os mesmos agregados por caminhos
independentes; divergencia reprova a construcao. Saidas versionadas:
data/processed/metricas.json, agregados_demo.csv e .parquet. O banco
DuckDB gerado nao e commitado.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

import duckdb
import polars as pl

from .calculo import variacao_percentual
from .demo import gerar_municipios_demo
from .ingestao import ranquear
from .validate import validar_manifesto, validar_recortes

RAIZ = Path(__file__).resolve().parents[2]


def _agregados_polars(ranking: list[dict]) -> dict:
    quadro = pl.DataFrame(ranking)
    por_uf = (
        quadro.group_by("uf")
        .agg(
            pl.len().alias("municipios"),
            pl.col("dias_alerta").sum().alias("dias_alerta_total"),
            pl.col("indice_pressao").mean().round(2).alias("indice_medio"),
            (pl.col("classe_repeticao") == "persistente").sum().alias("persistentes"),
        )
        .sort("uf")
    )
    por_classe = (
        quadro.group_by("classe_repeticao")
        .agg(pl.len().alias("municipios"), pl.col("dias_alerta").sum().alias("dias_alerta"))
        .sort("classe_repeticao")
    )
    por_severidade = (
        quadro.group_by("severidade_maxima")
        .agg(pl.len().alias("municipios"))
        .sort("severidade_maxima")
    )
    return {
        "por_uf": por_uf.to_dicts(),
        "por_classe": por_classe.to_dicts(),
        "por_severidade": por_severidade.to_dicts(),
        "dias_alerta_total": int(quadro["dias_alerta"].sum()),
        "municipios_com_granizo": int(quadro["granizo"].sum()),
    }


def _agregados_duckdb(ranking: list[dict], caminho_banco: Path) -> dict:
    conexao = duckdb.connect(str(caminho_banco))
    try:
        conexao.execute("DROP TABLE IF EXISTS municipios_demo")
        conexao.execute(
            "CREATE TABLE municipios_demo (codigo VARCHAR, municipio VARCHAR, uf VARCHAR,"
            " dias_alerta INTEGER, severidade_maxima VARCHAR, chuva_max_mm_dia DOUBLE,"
            " vento_max_kmh INTEGER, granizo BOOLEAN, dados_faltantes INTEGER,"
            " origem VARCHAR, indice_pressao DOUBLE, classe_repeticao VARCHAR,"
            " faixa VARCHAR, posicao INTEGER)"
        )
        conexao.executemany(
            "INSERT INTO municipios_demo VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            [
                (
                    m["codigo"], m["municipio"], m["uf"], m["dias_alerta"],
                    m["severidade_maxima"], m["chuva_max_mm_dia"], m["vento_max_kmh"],
                    m["granizo"], m["dados_faltantes"], m["origem"], m["indice_pressao"],
                    m["classe_repeticao"], m["faixa"], m["posicao"],
                )
                for m in ranking
            ],
        )
        por_uf = conexao.execute(
            "SELECT uf, count(*) AS municipios, sum(dias_alerta) AS dias_alerta_total,"
            " round(avg(indice_pressao), 2) AS indice_medio,"
            " sum(CASE WHEN classe_repeticao = 'persistente' THEN 1 ELSE 0 END)"
            " AS persistentes FROM municipios_demo GROUP BY uf ORDER BY uf"
        ).fetchall()
        por_classe = conexao.execute(
            "SELECT classe_repeticao, count(*) AS municipios, sum(dias_alerta)"
            " FROM municipios_demo GROUP BY classe_repeticao ORDER BY classe_repeticao"
        ).fetchall()
        por_severidade = conexao.execute(
            "SELECT severidade_maxima, count(*) FROM municipios_demo"
            " GROUP BY severidade_maxima ORDER BY severidade_maxima"
        ).fetchall()
        total = conexao.execute(
            "SELECT sum(dias_alerta), sum(CASE WHEN granizo THEN 1 ELSE 0 END)"
            " FROM municipios_demo"
        ).fetchone() or (0, 0)
    finally:
        conexao.close()
    return {
        "por_uf": [
            {
                "uf": uf, "municipios": int(municipios),
                "dias_alerta_total": int(dias), "indice_medio": float(indice),
                "persistentes": int(persistentes),
            }
            for uf, municipios, dias, indice, persistentes in por_uf
        ],
        "por_classe": [
            {"classe_repeticao": classe, "municipios": int(mun), "dias_alerta": int(dias)}
            for classe, mun, dias in por_classe
        ],
        "por_severidade": [
            {"severidade_maxima": sev, "municipios": int(mun)}
            for sev, mun in por_severidade
        ],
        "dias_alerta_total": int(total[0]),
        "municipios_com_granizo": int(total[1]),
    }


def construir(raiz: Path = RAIZ) -> dict:
    recortes = validar_recortes(raiz / "data" / "raw" / "recortes.csv")
    manifesto = validar_manifesto(raiz / "data" / "raw" / "manifest.json")
    demo = gerar_municipios_demo(manifesto["semente_demonstracao"])
    ranking = ranquear(demo)

    processado = raiz / "data" / "processed"
    processado.mkdir(parents=True, exist_ok=True)
    via_polars = _agregados_polars(ranking)
    via_duckdb = _agregados_duckdb(ranking, processado / "tempestade-dezembro.duckdb")
    medias_ok = all(
        abs(a["indice_medio"] - b["indice_medio"]) <= 0.011
        for a, b in zip(via_polars["por_uf"], via_duckdb["por_uf"], strict=True)
    )
    sem_media = [
        {k: v for k, v in linha.items() if k != "indice_medio"}
        for linha in via_polars["por_uf"]
    ]
    sem_media_duck = [
        {k: v for k, v in linha.items() if k != "indice_medio"}
        for linha in via_duckdb["por_uf"]
    ]
    if (
        not medias_ok
        or sem_media != sem_media_duck
        or via_polars["por_classe"] != via_duckdb["por_classe"]
        or via_polars["por_severidade"] != via_duckdb["por_severidade"]
        or via_polars["dias_alerta_total"] != via_duckdb["dias_alerta_total"]
        or via_polars["municipios_com_granizo"] != via_duckdb["municipios_com_granizo"]
    ):
        raise RuntimeError("DuckDB e Polars divergiram nos agregados da demonstracao")

    publicados = {
        linha["recorte"]: float(linha["valor"])
        for linha in recortes
        if linha["status"] == "publicado"
    }
    derivados = {
        "variacao_municipios_20_para_21": int(
            publicados["municipios_alerta_2026_12_21"]
            - publicados["municipios_alerta_2026_12_20"]
        ),
        "variacao_municipios_pct": variacao_percentual(
            publicados["municipios_alerta_2026_12_20"],
            publicados["municipios_alerta_2026_12_21"],
        ),
        "variacao_estados_20_para_21": int(
            publicados["estados_alerta_2026_12_21"]
            - publicados["estados_alerta_2026_12_20"]
        ),
        "nota": "Derivado apenas dos totais publicados de 20/12 e 21/12/2026 "
        "(INMET). Variacao de total nao prova repeticao municipal: a "
        "sobreposicao entre os dois dias nao foi publicada no recorte.",
    }
    metricas = {
        "fontes": manifesto["fontes"],
        "recorte_declarado": manifesto["recorte_declarado"],
        "validade_ate": manifesto["validade_ate"],
        "publicados": publicados,
        "derivados": derivados,
        "recortes": recortes,
        "demonstracao": {
            "origem": "demonstracao_sintetica",
            "semente": manifesto["semente_demonstracao"],
            "municipios": len(ranking),
            "dias_alerta_total": via_polars["dias_alerta_total"],
            "municipios_com_granizo": via_polars["municipios_com_granizo"],
            "por_uf": via_polars["por_uf"],
            "por_classe": via_polars["por_classe"],
            "por_severidade": via_polars["por_severidade"],
            "topo_ranking": ranking[:10],
        },
        "cross_check": "duckdb_e_polars_conferem",
    }
    (processado / "metricas.json").write_text(
        json.dumps(metricas, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    campos = list(ranking[0].keys())
    with (processado / "agregados_demo.csv").open("w", newline="", encoding="utf-8") as arq:
        escritor = csv.DictWriter(arq, fieldnames=campos, lineterminator="\n")
        escritor.writeheader()
        escritor.writerows(ranking)
    pl.DataFrame(ranking).write_parquet(processado / "agregados_demo.parquet")
    return metricas
