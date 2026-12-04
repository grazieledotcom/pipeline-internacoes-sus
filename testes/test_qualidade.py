import pandas as pd
import pytest

from scripts.qualidade import (
    COL_MULTIPLICADOR,
    COL_POPULACAO,
    COL_TOTAL,
    calcular_taxa,
    diferenca_soma,
    linhas_com_soma_menor_que_total,
)

TIPOS = [
    "Numerador - Número intern.acid.transporte terrestre",
    "Numerador - Número intern.quedas",
    "Numerador - Número intern.demais acidentes",
    "Numerador - Número intern.agressoes/interv.legais",
    "Numerador - Número intern.intoxicaçoes",
    "Numerador - Número intern.lesoes autoprovoc.voluntar.",
    "Numerador - Número intern.eventos intençao indeterm.",
    "Numerador - Número intern.demais causas externas",
]


def linha(total, tipos, populacao=1000, multiplicador=100000):
    """Cria uma linha com o total, os oito tipos, a população e o multiplicador."""
    dados = {COL_TOTAL: total, COL_POPULACAO: populacao, COL_MULTIPLICADOR: multiplicador}
    dados.update(dict(zip(TIPOS, tipos)))
    return dados


def test_soma_igual_ao_total_tem_diferenca_zero():
    df = pd.DataFrame([linha(3, [0, 1, 2, 0, 0, 0, 0, 0])])

    assert diferenca_soma(df).iloc[0] == 0


def test_soma_maior_que_total_nao_e_erro_de_regra():
    # Caso encontrado na amostra real: soma 11, total 10
    df = pd.DataFrame([linha(10, [0, 6, 3, 0, 1, 0, 1, 0])])

    assert diferenca_soma(df).iloc[0] == 1
    assert linhas_com_soma_menor_que_total(df).empty


def test_detecta_soma_menor_que_total():
    # Soma 2, total 5: essa situação não deveria ocorrer
    df = pd.DataFrame([linha(5, [1, 1, 0, 0, 0, 0, 0, 0])])

    erros = linhas_com_soma_menor_que_total(df)

    assert len(erros) == 1


def test_taxa_por_100_mil_habitantes():
    df = pd.DataFrame([linha(1, [1, 0, 0, 0, 0, 0, 0, 0], populacao=1193)])

    taxa = calcular_taxa(df).iloc[0]

    assert taxa == pytest.approx(83.82, rel=1e-3)
