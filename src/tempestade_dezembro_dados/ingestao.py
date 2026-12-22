"""Ingestao dos avisos reais por municipio, quando publicados.

Contrato de entrada (CSV, delimitador virgula ou ponto e virgula), uma
linha por aviso e municipio: codigo_ibge, municipio, uf, data,
severidade, chuva_mm_dia, vento_kmh, granizo. Chuva, vento e granizo
podem vir vazios (nao publicado) e viram None, nunca zero. Coluna
obrigatoria ausente, UF desconhecida, severidade fora do dominio, data
invalida ou aviso duplicado no mesmo dia reprovam o arquivo inteiro,
sem descarte silencioso.
"""

from __future__ import annotations

import csv
from datetime import date
from pathlib import Path

from .calculo import (
    SEVERIDADES,
    UFS_BRASIL,
    classe_repeticao,
    faixa_pressao,
    indice_pressao,
)

COLUNAS_OBRIGATORIAS = (
    "codigo_ibge",
    "municipio",
    "uf",
    "data",
    "severidade",
    "chuva_mm_dia",
    "vento_kmh",
    "granizo",
)
LIMITE_LINHAS = 200_000
GRANIZO_SIM = frozenset({"sim", "s", "true", "1"})
GRANIZO_NAO = frozenset({"nao", "n", "false", "0"})


def _numero_opcional(valor: str, campo: str, numero: int) -> float | None:
    texto = valor.strip().replace(".", "").replace(",", ".") if "," in valor else valor.strip()
    if not texto:
        return None
    try:
        resultado = float(texto)
    except ValueError as erro:
        raise ValueError(f"linha {numero}: {campo} nao e numero: {valor!r}") from erro
    if resultado < 0:
        raise ValueError(f"linha {numero}: {campo} negativo")
    return resultado


def _granizo(valor: str, numero: int) -> bool | None:
    texto = valor.strip().lower()
    if not texto:
        return None
    if texto in GRANIZO_SIM:
        return True
    if texto in GRANIZO_NAO:
        return False
    raise ValueError(f"linha {numero}: granizo fora do dominio {valor!r}")


def ler_avisos(caminho: Path) -> list[dict]:
    """Le avisos e agrega por municipio: dias distintos e maximos."""
    texto = caminho.read_text(encoding="utf-8-sig")
    linhas_brutas = texto.splitlines()
    primeira = linhas_brutas[0] if linhas_brutas else ""
    delimitador = ";" if primeira.count(";") > primeira.count(",") else ","
    linhas = list(csv.DictReader(linhas_brutas, delimiter=delimitador))
    if not linhas:
        raise ValueError("arquivo de avisos vazio")
    if len(linhas) > LIMITE_LINHAS:
        raise ValueError(f"arquivo acima do limite de {LIMITE_LINHAS} linhas")
    cabecalho = set(linhas[0].keys())
    faltantes = [c for c in COLUNAS_OBRIGATORIAS if c not in cabecalho]
    if faltantes:
        raise ValueError(f"colunas obrigatorias ausentes: {', '.join(faltantes)}")
    agregados: dict[str, dict] = {}
    avisos_vistos: set[tuple[str, str]] = set()
    for numero, linha in enumerate(linhas, start=2):
        if any(linha[c] is None for c in COLUNAS_OBRIGATORIAS):
            raise ValueError(f"linha {numero}: campos obrigatorios ausentes")
        municipio = linha["municipio"].strip()
        if (
            not municipio
            or len(municipio) > 120
            or municipio[0] in "=+-@\t\r"
            or any(c in municipio for c in "<>\x00")
            or any(ord(c) < 32 for c in municipio)
        ):
            raise ValueError(f"linha {numero}: municipio fora do dominio seguro")
        codigo = linha["codigo_ibge"].strip()
        if not codigo.isdigit() or len(codigo) != 7:
            raise ValueError(f"linha {numero}: codigo_ibge precisa ter 7 digitos")
        uf = linha["uf"].strip().upper()
        if uf not in UFS_BRASIL:
            raise ValueError(f"linha {numero}: UF desconhecida {uf!r}")
        try:
            dia = date.fromisoformat(linha["data"].strip())
        except ValueError as erro:
            raise ValueError(f"linha {numero}: data invalida") from erro
        severidade = linha["severidade"].strip().lower()
        if severidade not in SEVERIDADES:
            raise ValueError(f"linha {numero}: severidade fora do dominio {severidade!r}")
        chave_aviso = (codigo, dia.isoformat())
        if chave_aviso in avisos_vistos:
            raise ValueError(f"linha {numero}: aviso duplicado para {codigo} em {dia}")
        avisos_vistos.add(chave_aviso)
        chuva = _numero_opcional(linha["chuva_mm_dia"], "chuva_mm_dia", numero)
        vento = _numero_opcional(linha["vento_kmh"], "vento_kmh", numero)
        granizo = _granizo(linha["granizo"], numero)
        atual = agregados.get(codigo)
        if atual is None:
            agregados[codigo] = {
                "codigo": codigo,
                "municipio": municipio,
                "uf": uf,
                "dias": {dia},
                "severidade_maxima": severidade,
                "chuva_max_mm_dia": chuva,
                "vento_max_kmh": vento,
                "granizo": granizo,
                "origem": "microdado_publicado",
            }
            continue
        if atual["municipio"] != municipio or atual["uf"] != uf:
            raise ValueError(f"linha {numero}: municipio ou UF divergente para {codigo}")
        atual["dias"].add(dia)
        if SEVERIDADES[severidade] > SEVERIDADES[atual["severidade_maxima"]]:
            atual["severidade_maxima"] = severidade
        for campo, valor in (("chuva_max_mm_dia", chuva), ("vento_max_kmh", vento)):
            if valor is not None and (atual[campo] is None or valor > atual[campo]):
                atual[campo] = valor
        if granizo is True:
            atual["granizo"] = True
        elif granizo is False and atual["granizo"] is None:
            atual["granizo"] = False
    resultado = []
    for item in agregados.values():
        faltantes_dado = sum(
            item[c] is None for c in ("chuva_max_mm_dia", "vento_max_kmh", "granizo")
        )
        resultado.append(
            {
                "codigo": item["codigo"],
                "municipio": item["municipio"],
                "uf": item["uf"],
                "dias_alerta": len(item["dias"]),
                "severidade_maxima": item["severidade_maxima"],
                "chuva_max_mm_dia": item["chuva_max_mm_dia"],
                "vento_max_kmh": item["vento_max_kmh"],
                "granizo": item["granizo"],
                "dados_faltantes": faltantes_dado,
                "origem": item["origem"],
            }
        )
    return resultado


def ranquear(municipios: list[dict]) -> list[dict]:
    """Aplica o indice e ordena da maior pressao para a menor."""
    if not municipios:
        raise ValueError("nada para ranquear")
    referencia = max(m["dias_alerta"] for m in municipios)
    resultado = []
    for m in municipios:
        indice = indice_pressao(
            dias_alerta=m["dias_alerta"],
            dias_referencia=referencia,
            severidade_maxima=m["severidade_maxima"],
            chuva_max_mm_dia=m["chuva_max_mm_dia"],
            vento_max_kmh=m["vento_max_kmh"],
            granizo=m["granizo"],
        )
        resultado.append(
            {
                **m,
                "indice_pressao": indice,
                "classe_repeticao": classe_repeticao(m["dias_alerta"]),
                "faixa": faixa_pressao(indice),
            }
        )
    resultado.sort(key=lambda m: (-m["indice_pressao"], -m["dias_alerta"], m["codigo"]))
    for posicao, item in enumerate(resultado, start=1):
        item["posicao"] = posicao
    return resultado
