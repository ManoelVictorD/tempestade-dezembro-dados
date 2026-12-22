import pytest

from tempestade_dezembro_dados.calculo import (
    Pesos,
    classe_repeticao,
    faixa_pressao,
    indice_pressao,
    variacao_percentual,
)

BASE = dict(dias_alerta=9, dias_referencia=9, severidade_maxima="grande_perigo",
            chuva_max_mm_dia=100.0, vento_max_kmh=100.0, granizo=True)


def test_indice_maximo_e_cem():
    assert indice_pressao(**BASE) == 100.0


def test_ocasional_perigo_potencial_baixo():
    valor = indice_pressao(**{**BASE, "dias_alerta": 1,
                              "severidade_maxima": "perigo_potencial",
                              "chuva_max_mm_dia": 50.0, "vento_max_kmh": 60.0,
                              "granizo": False})
    assert valor < 35


def test_severidade_crescente_aumenta_indice():
    valores = [indice_pressao(**{**BASE, "severidade_maxima": s})
               for s in ("perigo_potencial", "perigo", "grande_perigo")]
    assert valores == sorted(valores) and len(set(valores)) == 3


def test_mais_dias_aumenta_indice():
    assert indice_pressao(**BASE) > indice_pressao(**{**BASE, "dias_alerta": 2})


def test_ausencia_e_piso_nao_medida():
    sem = indice_pressao(**{**BASE, "chuva_max_mm_dia": None,
                            "vento_max_kmh": None, "granizo": None})
    assert sem < indice_pressao(**BASE)


def test_peso_repeticao_muda_resultado():
    base = {**BASE, "dias_alerta": 2}
    assert indice_pressao(**base, pesos=Pesos(repeticao=0)) != indice_pressao(**base)


@pytest.mark.parametrize("mudanca", [
    {"severidade_maxima": "apocalipse"}, {"dias_alerta": 0},
    {"dias_alerta": 10}, {"chuva_max_mm_dia": -1.0}, {"vento_max_kmh": -5.0},
])
def test_entradas_invalidas(mudanca):
    with pytest.raises(ValueError):
        indice_pressao(**{**BASE, **mudanca})


def test_pesos_invalidos():
    with pytest.raises(ValueError):
        indice_pressao(**BASE, pesos=Pesos(repeticao=-1))
    with pytest.raises(ValueError):
        indice_pressao(**BASE, pesos=Pesos(0, 0, 0, 0, 0))


@pytest.mark.parametrize("valor,esperado", [
    (100, "intensa"), (75, "intensa"), (74.99, "elevada"), (55, "elevada"),
    (54.9, "moderada"), (35, "moderada"), (34.9, "baixa"), (0, "baixa"),
])
def test_faixas(valor, esperado):
    assert faixa_pressao(valor) == esperado


def test_faixa_fora_do_intervalo():
    with pytest.raises(ValueError):
        faixa_pressao(101)


@pytest.mark.parametrize("dias,esperado", [
    (1, "ocasional"), (2, "recorrente"), (3, "recorrente"),
    (4, "frequente"), (5, "frequente"), (6, "persistente"), (12, "persistente"),
])
def test_classes_de_repeticao(dias, esperado):
    assert classe_repeticao(dias) == esperado


def test_classe_invalida():
    with pytest.raises(ValueError):
        classe_repeticao(0)


def test_variacao_dos_totais_publicados():
    assert variacao_percentual(3245, 1352) == -58.34
    with pytest.raises(ValueError):
        variacao_percentual(0, 10)
