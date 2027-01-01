"""A204 ESP-14 (2027-01-01): cobertura de ramificacoes de
classe_repeticao, faixa_pressao e variacao_percentual (ISTQB CTFL
v4.0). Ramificacoes: cada faixa com os dois lados do corte, entrada
invalida de cada funcao e variacao positiva, negativa e zero.
"""

import pytest

from tempestade_dezembro_dados.calculo import (
    classe_repeticao,
    faixa_pressao,
    variacao_percentual,
)


def test_classe_repeticao_todas_as_faixas():
    assert classe_repeticao(1) == "ocasional"
    assert classe_repeticao(2) == "recorrente"
    assert classe_repeticao(3) == "recorrente"
    assert classe_repeticao(4) == "frequente"
    assert classe_repeticao(5) == "frequente"
    assert classe_repeticao(6) == "persistente"
    assert classe_repeticao(31) == "persistente"


def test_classe_repeticao_invalida():
    with pytest.raises(ValueError):
        classe_repeticao(0)


def test_faixa_pressao_todas_as_faixas():
    assert faixa_pressao(0) == "baixa"
    assert faixa_pressao(34.9) == "baixa"
    assert faixa_pressao(35) == "moderada"
    assert faixa_pressao(54.9) == "moderada"
    assert faixa_pressao(55) == "elevada"
    assert faixa_pressao(74.9) == "elevada"
    assert faixa_pressao(75) == "intensa"
    assert faixa_pressao(100) == "intensa"


def test_faixa_pressao_invalida():
    for valor in (-1, 100.1, float("nan"), float("inf")):
        with pytest.raises(ValueError):
            faixa_pressao(valor)


def test_variacao_percentual_ramificacoes():
    assert variacao_percentual(100, 150) == 50.0
    assert variacao_percentual(100, 50) == -50.0
    assert variacao_percentual(100, 100) == 0.0
    assert variacao_percentual(100, 0) == -100.0
    for anterior, atual in ((0, 10), (-5, 10), (100, -1)):
        with pytest.raises(ValueError):
            variacao_percentual(anterior, atual)
