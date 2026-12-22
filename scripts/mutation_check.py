#!/usr/bin/env python3
"""Mutação dirigida: cada mutante precisa mudar o resultado esperado."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from tempestade_dezembro_dados.calculo import (  # noqa: E402
    Pesos,
    classe_repeticao,
    faixa_pressao,
    indice_pressao,
)

BASE = dict(dias_alerta=5, dias_referencia=9, severidade_maxima="perigo",
            chuva_max_mm_dia=80.0, vento_max_kmh=90.0, granizo=True)

if __name__ == "__main__":
    original = indice_pressao(**BASE)
    mutantes = {
        "repeticao zerada": indice_pressao(**BASE, pesos=Pesos(repeticao=0)),
        "severidade zerada": indice_pressao(**BASE, pesos=Pesos(severidade=0)),
        "severidade trocada": indice_pressao(
            **{**BASE, "severidade_maxima": "perigo_potencial"}),
        "dias trocados": indice_pressao(**{**BASE, "dias_alerta": 9}),
        "granizo retirado": indice_pressao(**{**BASE, "granizo": False}),
    }
    mortos = sum(1 for valor in mutantes.values() if valor != original)
    assert faixa_pressao(75) == "intensa" and faixa_pressao(74.99) == "elevada"
    assert classe_repeticao(6) == "persistente" and classe_repeticao(1) == "ocasional"
    print(f"mutacao dirigida: {mortos}/{len(mutantes)} mortos")
    if mortos != len(mutantes):
        raise SystemExit("mutante sobrevivente: teste fraco")
