import pandas as pd

from scripts.qualidade import COL_MULTIPLICADOR, COL_POPULACAO, COL_TOTAL
from scripts.silver import construir_silver, nome_padronizado

TIPO_QUEDAS = "Numerador - Número intern.quedas"


def linha(total, populacao=1000, multiplicador=100000, quedas=1):
    return {
        COL_TOTAL: total,
        COL_POPULACAO: populacao,
        COL_MULTIPLICADOR: multiplicador,
        TIPO_QUEDAS: quedas,
    }


def test_nomes_ficam_padronizados():
    assert nome_padronizado(COL_TOTAL) == "total_internacoes"
    assert nome_padronizado(TIPO_QUEDAS) == "tipo_quedas"
    assert nome_padronizado(COL_POPULACAO) == "populacao"
    assert nome_padronizado("Ano da internação") == "ano_da_internacao"


def test_valor_invalido_vira_linha_removida():
    df = pd.DataFrame([linha("abc"), linha(10)])

    silver = construir_silver(df)

    assert len(silver) == 1
    assert silver["total_internacoes"].iloc[0] == 10


def test_linhas_repetidas_sao_removidas():
    df = pd.DataFrame([linha(10), linha(10)])

    silver = construir_silver(df)

    assert len(silver) == 1


def test_colunas_numericas_sao_numeros():
    df = pd.DataFrame([linha("7")])

    silver = construir_silver(df)

    assert silver["total_internacoes"].dtype.kind in "if"
    assert silver["tipo_quedas"].dtype.kind in "if"
