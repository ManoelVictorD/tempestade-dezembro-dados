#!/usr/bin/env python3
"""Gera o notebook reproduzível com saídas calculadas do pipeline."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from tempestade_dezembro_dados.build import construir

if __name__ == "__main__":
    raiz = Path(__file__).resolve().parents[1]
    metricas = construir(raiz)
    pub = metricas["publicados"]
    celulas = [
        {"cell_type": "markdown", "metadata": {}, "source": [
            "# Tempestade de Dezembro em Dados\n",
            "3.245 municipios de 16 estados sob alerta de tempestade de "
            "perigo potencial em 20/12/2026 e 1.352 municipios de 10 "
            "estados em 21/12/2026 (INMET). A sobreposicao entre os dias "
            "nao foi publicada no recorte: total nao mede repeticao."]},
        {"cell_type": "code", "metadata": {}, "execution_count": 1,
         "source": ["from tempestade_dezembro_dados.build import construir\n", "\n",
                    "metricas = construir()\n", "metricas['publicados']"],
         "outputs": [{"output_type": "execute_result", "execution_count": 1,
                      "metadata": {}, "data": {"text/plain": [repr(pub)]}}]},
        {"cell_type": "markdown", "metadata": {}, "source": [
            "O ranking de repeticao usa demonstracao sintetica rotulada "
            "(semente declarada no manifesto) ate a lista municipal dos "
            "avisos ser publicada. A ingestao real fica em "
            "src/tempestade_dezembro_dados/ingestao.py, testada com fixture."]},
        {"cell_type": "code", "metadata": {}, "execution_count": 2,
         "source": ["metricas['demonstracao']['por_uf']"],
         "outputs": [{"output_type": "execute_result", "execution_count": 2,
                      "metadata": {}, "data": {
                          "text/plain": [repr(metricas["demonstracao"]["por_uf"])]}}]},
    ]
    notebook = {"cells": celulas, "metadata": {"kernelspec": {
        "display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"}},
        "nbformat": 4, "nbformat_minor": 5}
    destino = raiz / "notebooks" / "tempestade-dezembro-dados.ipynb"
    destino.write_text(json.dumps(notebook, ensure_ascii=False, indent=1) + "\n",
                       encoding="utf-8")
    print(destino)
