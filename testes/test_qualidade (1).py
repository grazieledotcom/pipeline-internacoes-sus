import pandas as pd
import pytest

from scripts.qualidade import (
    COL_MULTIPLICADOR,
    COL_POPULACAO,
    COL_TOTAL,
    calcular_taxa,
    linhas_com_soma_incorreta,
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


def test_linha_com_soma_correta_nao_aparece_como_erro():
    df = pd.DataFrame([linha(3, [0, 1, 2, 0, 0, 0, 0, 0])])

    assert linhas_com_soma_incorreta(df).empty


def test_detecta_linha_com_soma_diferente_do_total():
    # Soma dos tipos = 11, total = 10 (caso encontrado na amostra real)
    df = pd.DataFrame([linha(10, [0, 6, 3, 0, 1, 0, 1, 0])])

    erros = linhas_com_soma_incorreta(df)

    assert len(erros) == 1


def test_taxa_por_100_mil_habitantes():
    df = pd.DataFrame([linha(1, [1, 0, 0, 0, 0, 0, 0, 0], populacao=1193)])

    taxa = calcular_taxa(df).iloc[0]

    assert taxa == pytest.approx(83.82, rel=1e-3)
