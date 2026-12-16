import json

import pandas as pd
import pytest

from scripts.painel import gerar_html, ler_gold, salvar_painel


def tabela():
    return pd.DataFrame({"ano": [2021, 2020], "total_internacoes": [7, 15]})


def test_html_tem_anos_em_ordem_e_totais():
    html = gerar_html(tabela())

    assert json.dumps(["2020", "2021"]) in html
    assert json.dumps([15, 7]) in html


def test_salva_painel_em_arquivo(tmp_path):
    destino = salvar_painel("<html></html>", caminho=tmp_path / "docs" / "painel.html")

    assert destino.exists()
    assert destino.read_text(encoding="utf-8") == "<html></html>"


def test_gold_ausente_gera_erro(tmp_path):
    with pytest.raises(FileNotFoundError):
        ler_gold(tmp_path / "nao_existe.csv")
