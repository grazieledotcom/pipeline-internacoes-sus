import pandas as pd
import pytest

from scripts.gold import internacoes_por_ano, internacoes_por_sexo_ano, ler_bronze, salvar_gold


def base():
    return pd.DataFrame(
        {
            "ano": [2020, 2020, 2021],
            "sexo": ["1", "2", "1"],
            "total_internacoes": [10, 5, 7],
        }
    )


def test_total_por_ano():
    resultado = internacoes_por_ano(base())

    assert resultado.set_index("ano")["total_internacoes"].to_dict() == {2020: 15, 2021: 7}


def test_total_por_sexo_e_ano():
    resultado = internacoes_por_sexo_ano(base())

    assert len(resultado) == 3
    linha = resultado[(resultado["ano"] == 2020) & (resultado["sexo"] == "2")]
    assert linha["total_internacoes"].iloc[0] == 5


def test_salva_tabela_gold(tmp_path):
    destino = salvar_gold(internacoes_por_ano(base()), "por_ano", pasta=tmp_path)

    assert destino.exists()
    assert len(pd.read_csv(destino)) == 2


def test_bronze_ausente_gera_erro(tmp_path):
    with pytest.raises(FileNotFoundError):
        ler_bronze(tmp_path / "nao_existe.csv.gz")
