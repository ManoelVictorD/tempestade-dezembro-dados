"""Serie de demonstracao sintetica, deterministica e rotulada.

A lista de municipios de cada aviso (20/12 e 21/12/2026) nao foi
publicada junto dos totais no recorte coletado, entao a repeticao
municipal real ainda nao pode ser calculada sem inventar fato. Para o
pipeline ser testavel de ponta a ponta, a demonstracao gera municipios
ficticios com semente fixa declarada no manifesto. Toda linha carrega
origem=demonstracao_sintetica e nenhum nome real de municipio e usado.
As UFs da demonstracao sao apenas contraste de filtro, nao a lista de
estados dos avisos, que o recorte nao nomeia.
"""

from __future__ import annotations

import random

UFS_DEMO = ("SP", "MG", "RJ", "ES", "PR", "SC", "RS", "GO", "MT", "MS", "BA", "TO")
SEVERIDADES_DEMO = (
    "perigo_potencial", "perigo_potencial", "perigo_potencial", "perigo", "perigo",
    "grande_perigo",
)
DIAS_DEMO = (1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9)


def gerar_municipios_demo(semente: int, quantidade: int = 72) -> list[dict]:
    if quantidade <= 0 or quantidade > 5000:
        raise ValueError("quantidade de demonstracao fora do intervalo seguro")
    rng = random.Random(semente)  # noqa: S311 - serie sintetica deterministica, nunca cripto
    linhas: list[dict] = []
    for i in range(1, quantidade + 1):
        dias = DIAS_DEMO[rng.randrange(len(DIAS_DEMO))]
        severidade = SEVERIDADES_DEMO[rng.randrange(len(SEVERIDADES_DEMO))]
        base_chuva = {"perigo_potencial": 50, "perigo": 80, "grande_perigo": 120}[severidade]
        linhas.append(
            {
                "codigo": f"DEMO-{i:03d}",
                "municipio": f"Municipio demonstrativo {i:03d}",
                "uf": UFS_DEMO[(i - 1) % len(UFS_DEMO)],
                "dias_alerta": dias,
                "severidade_maxima": severidade,
                "chuva_max_mm_dia": round(rng.uniform(0.35, 1.0) * base_chuva, 1),
                "vento_max_kmh": rng.randint(40, 110),
                "granizo": rng.random() < 0.45,
                "dados_faltantes": 0,
                "origem": "demonstracao_sintetica",
            }
        )
    return linhas
