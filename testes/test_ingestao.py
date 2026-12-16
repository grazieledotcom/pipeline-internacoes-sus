import pandas as pd
import pytest

from scripts.ingestao import ler_internacoes, salvar_bronze, validar_colunas
from scripts.qualidade import COL_MULTIPLICADOR, COL_POPULACAO, COL_TOTAL


def test_arquivo_inexistente_gera_erro(tmp_path):
    with pytest.raises(FileNotFoundError):
        ler_internacoes(tmp_path / "nao_existe.csv")


def test_le_csv_simples(tmp_path):
    arquivo = tmp_path / "exemplo.csv"
    pd.DataFrame({"uf": ["SP", "RJ"], "dias": [3, 5]}).to_csv(arquivo, index=False)

    df = ler_internacoes(arquivo)

    assert len(df) == 2
    assert list(df.columns) == ["uf", "dias"]


def test_coluna_obrigatoria_ausente_gera_erro():
    df = pd.DataFrame({COL_TOTAL: [1], COL_POPULACAO: [10]})

    with pytest.raises(ValueError, match="Colunas obrigatórias ausentes"):
        validar_colunas(df)


def test_colunas_obrigatorias_presentes_passam():
    df = pd.DataFrame({COL_TOTAL: [1], COL_POPULACAO: [10], COL_MULTIPLICADOR: [100000]})

    assert validar_colunas(df) is df


def test_salva_bronze_em_csv_compactado(tmp_path):
    df = pd.DataFrame({"uf": ["SP"], "dias": [3]})

    destino = salvar_bronze(df, pasta=tmp_path / "bronze")

    assert destino.exists()
    assert pd.read_csv(destino).equals(df)
