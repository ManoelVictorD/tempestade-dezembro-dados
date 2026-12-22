"""Regras de calculo da repeticao e da pressao de tempestade.

O indice de pressao combina, por municipio, quantos dias de dezembro
tiveram aviso, a severidade maxima, a chuva e o vento maximos e a
presenca de granizo. Os pesos sao premissas declaradas e versionadas,
nunca constantes escondidas: quem discorda do peso muda o parametro e
reproduz o ranking.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

# Escala de severidade do aviso, em ordem crescente. O valor numerico
# e premissa de ponderacao declarada, nao medida fisica.
SEVERIDADES: dict[str, float] = {
    "perigo_potencial": 1.0,
    "perigo": 2.0,
    "grande_perigo": 3.0,
}

UFS_BRASIL = frozenset(
    "AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO".split()
)

# Saturacoes declaradas: acima destes valores o componente nao cresce.
CHUVA_SATURACAO_MM_DIA = 100.0
VENTO_SATURACAO_KMH = 100.0


@dataclass(frozen=True)
class Pesos:
    """Pesos declarados do indice de pressao (soma livre, escala 0 a 100)."""

    repeticao: float = 45.0
    severidade: float = 25.0
    chuva: float = 15.0
    vento: float = 10.0
    granizo: float = 5.0

    def validar(self) -> None:
        for nome, valor in vars(self).items():
            if not math.isfinite(valor) or valor < 0:
                raise ValueError(f"peso {nome} invalido: {valor!r}")
        if sum(vars(self).values()) <= 0:
            raise ValueError("a soma dos pesos precisa ser positiva")


def indice_pressao(
    *,
    dias_alerta: int,
    dias_referencia: int,
    severidade_maxima: str,
    chuva_max_mm_dia: float | None,
    vento_max_kmh: float | None,
    granizo: bool | None,
    pesos: Pesos | None = None,
) -> float:
    """Indice de 0 a 100. Maior significa aviso mais repetido e mais forte.

    Componente nao publicado (chuva, vento ou granizo ausentes) entra
    como zero no calculo e e contado a parte em dados_faltantes pelo
    chamador: ausencia nunca vira medida, e o indice de quem tem dado
    faltante e piso, nao valor exato.
    """
    pesos = pesos or Pesos()
    pesos.validar()
    if severidade_maxima not in SEVERIDADES:
        raise ValueError(f"severidade desconhecida: {severidade_maxima!r}")
    if dias_alerta < 1 or dias_referencia < dias_alerta:
        raise ValueError("dias_alerta fora do intervalo da referencia")
    for nome, valor in (("chuva", chuva_max_mm_dia), ("vento", vento_max_kmh)):
        if valor is not None and (not math.isfinite(valor) or valor < 0):
            raise ValueError(f"{nome} invalido: {valor!r}")
    bruto = (
        pesos.repeticao * (dias_alerta / dias_referencia)
        + pesos.severidade * (SEVERIDADES[severidade_maxima] / 3.0)
        + pesos.chuva * min((chuva_max_mm_dia or 0.0) / CHUVA_SATURACAO_MM_DIA, 1.0)
        + pesos.vento * min((vento_max_kmh or 0.0) / VENTO_SATURACAO_KMH, 1.0)
        + pesos.granizo * (1.0 if granizo else 0.0)
    )
    return round(100.0 * bruto / sum(vars(pesos).values()), 2)


def classe_repeticao(dias_alerta: int) -> str:
    """Leitura da repeticao em dezembro, com cortes declarados."""
    if dias_alerta < 1:
        raise ValueError(f"dias_alerta invalido: {dias_alerta!r}")
    if dias_alerta >= 6:
        return "persistente"
    if dias_alerta >= 4:
        return "frequente"
    if dias_alerta >= 2:
        return "recorrente"
    return "ocasional"


def faixa_pressao(indice: float) -> str:
    """Rotulo de leitura do indice, com cortes declarados."""
    if not math.isfinite(indice) or indice < 0 or indice > 100:
        raise ValueError(f"indice fora de 0 a 100: {indice!r}")
    if indice >= 75:
        return "intensa"
    if indice >= 55:
        return "elevada"
    if indice >= 35:
        return "moderada"
    return "baixa"


def variacao_percentual(anterior: float, atual: float) -> float:
    """Variacao percentual entre dois totais publicados, arredondada."""
    if anterior <= 0 or atual < 0 or not math.isfinite(anterior + atual):
        raise ValueError("totais invalidos para variacao")
    return round(100.0 * (atual - anterior) / anterior, 2)
