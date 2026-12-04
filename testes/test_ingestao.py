import pandas as pd
import pytest

from scripts.ingestao import ler_internacoes


def test_arquivo_inexistente_gera_erro(tmp_path):
    with pytest.raises(FileNotFoundError):
        ler_internacoes(tmp_path / "nao_existe.csv")


def test_le_csv_simples(tmp_path):
    arquivo = tmp_path / "exemplo.csv"
    pd.DataFrame({"uf": ["SP", "RJ"], "dias": [3, 5]}).to_csv(arquivo, index=False)

    df = ler_internacoes(arquivo)

    assert len(df) == 2
    assert list(df.columns) == ["uf", "dias"]
