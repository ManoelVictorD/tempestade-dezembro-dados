import random

import pytest

from tempestade_dezembro_dados.calculo import faixa_pressao, indice_pressao


def test_fuzz_indice_sempre_no_intervalo():
    rng = random.Random(42)  # noqa: S311 - fuzz deterministico
    for _ in range(500):
        dias = rng.randint(1, 15)
        valor = indice_pressao(
            dias_alerta=dias, dias_referencia=15,
            severidade_maxima=rng.choice(
                ["perigo_potencial", "perigo", "grande_perigo"]),
            chuva_max_mm_dia=rng.choice([None, rng.uniform(0, 200)]),
            vento_max_kmh=rng.choice([None, rng.uniform(0, 180)]),
            granizo=rng.choice([None, True, False]))
        assert 0 <= valor <= 100
        assert faixa_pressao(valor) in {"baixa", "moderada", "elevada", "intensa"}


def test_fuzz_entradas_absurdas_reprovam():
    rng = random.Random(7)  # noqa: S311 - fuzz deterministico
    for _ in range(100):
        with pytest.raises(ValueError):
            indice_pressao(dias_alerta=rng.randint(16, 99), dias_referencia=15,
                           severidade_maxima="perigo", chuva_max_mm_dia=50.0,
                           vento_max_kmh=60.0, granizo=True)
