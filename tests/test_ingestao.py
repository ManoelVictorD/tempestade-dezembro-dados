import pytest

from tempestade_dezembro_dados.demo import gerar_municipios_demo
from tempestade_dezembro_dados.ingestao import ler_avisos, ranquear

CAB = "codigo_ibge,municipio,uf,data,severidade,chuva_mm_dia,vento_kmh,granizo\n"
LINHA = "3106200,Exemplo,MG,2026-12-20,perigo_potencial,50,60,sim\n"
LINHA2 = "3106200,Exemplo,MG,2026-12-21,perigo,80,90,nao\n"


def _arquivo(tmp_path, conteudo):
    caminho = tmp_path / "avisos.csv"
    caminho.write_text(conteudo, encoding="utf-8")
    return caminho


def test_ingestao_agrega_dias_e_maximos(tmp_path):
    municipios = ler_avisos(_arquivo(tmp_path, CAB + LINHA + LINHA2))
    assert len(municipios) == 1
    m = municipios[0]
    assert m["origem"] == "microdado_publicado"
    assert m["dias_alerta"] == 2 and m["severidade_maxima"] == "perigo"
    assert m["chuva_max_mm_dia"] == 80.0 and m["vento_max_kmh"] == 90.0
    assert m["granizo"] is True and m["dados_faltantes"] == 0
    ranking = ranquear(municipios)
    assert ranking[0]["posicao"] == 1
    assert ranking[0]["classe_repeticao"] == "recorrente"


def test_ingestao_ponto_e_virgula_e_decimal(tmp_path):
    conteudo = CAB.replace(",", ";") + "3106200;Exemplo;MG;2026-12-20;perigo;80,5;90;sim\n"
    assert ler_avisos(_arquivo(tmp_path, conteudo))[0]["chuva_max_mm_dia"] == 80.5


def test_ausencia_vira_none_nunca_zero(tmp_path):
    linha = "3106200,Exemplo,MG,2026-12-20,perigo_potencial,,,\n"
    m = ler_avisos(_arquivo(tmp_path, CAB + linha))[0]
    assert m["chuva_max_mm_dia"] is None and m["vento_max_kmh"] is None
    assert m["granizo"] is None and m["dados_faltantes"] == 3


@pytest.mark.parametrize("linha", [
    "123,Exemplo,MG,2026-12-20,perigo,50,60,sim\n",
    "3106200,Exemplo,XX,2026-12-20,perigo,50,60,sim\n",
    "3106200,Exemplo,MG,20/12/2026,perigo,50,60,sim\n",
    "3106200,Exemplo,MG,2026-12-20,apocalipse,50,60,sim\n",
    "3106200,Exemplo,MG,2026-12-20,perigo,abc,60,sim\n",
    "3106200,Exemplo,MG,2026-12-20,perigo,50,60,talvez\n",
    "3106200,Exemplo,MG,2026-12-20,perigo,-5,60,sim\n",
])
def test_ingestao_invalida(tmp_path, linha):
    with pytest.raises(ValueError):
        ler_avisos(_arquivo(tmp_path, CAB + linha))


def test_coluna_ausente_e_aviso_duplicado(tmp_path):
    with pytest.raises(ValueError):
        ler_avisos(_arquivo(tmp_path, "codigo_ibge,municipio\n3106200,X\n"))
    with pytest.raises(ValueError):
        ler_avisos(_arquivo(tmp_path, CAB + LINHA + LINHA))


def test_demo_deterministica_e_rotulada():
    a = gerar_municipios_demo(20261222)
    b = gerar_municipios_demo(20261222)
    assert a == b and len(a) == 72
    assert all(m["origem"] == "demonstracao_sintetica" for m in a)
    assert all(m["codigo"].startswith("DEMO-") for m in a)


def test_demo_quantidade_invalida():
    with pytest.raises(ValueError):
        gerar_municipios_demo(1, 0)


def test_ranking_ordenado():
    ranking = ranquear(gerar_municipios_demo(20261222))
    indices = [m["indice_pressao"] for m in ranking]
    assert indices == sorted(indices, reverse=True)
    assert [m["posicao"] for m in ranking] == list(range(1, 73))


@pytest.mark.parametrize("nome", ["<script>alert(1)</script>", "=cmd|calc", "+2+2", "@SUM(A1)", ""])
def test_ingestao_municipio_hostil_reprova(tmp_path, nome):
    linha = f"3106200,{nome},MG,2026-12-20,perigo,50,60,sim\n"
    with pytest.raises(ValueError):
        ler_avisos(_arquivo(tmp_path, CAB + linha))


def test_ingestao_linha_curta_reprova_com_valueerror(tmp_path):
    with pytest.raises(ValueError):
        ler_avisos(_arquivo(tmp_path, CAB + "3106200,Exemplo,MG\n"))
