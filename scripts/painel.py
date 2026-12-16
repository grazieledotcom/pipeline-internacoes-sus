"""Painel de visualização: gera uma página HTML com gráficos a partir da camada gold.

Uso:
    python -m scripts.painel

O script lê dados/gold/internacoes_por_ano.csv e gera docs/painel.html.
Para ver o painel, dê um duplo clique no arquivo gerado.
"""

import json
from pathlib import Path

import pandas as pd

ARQUIVO_GOLD = Path("dados/gold/internacoes_por_ano.csv")
ARQUIVO_PAINEL = Path("docs/painel.html")

MODELO = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>Internações por ano (SUS)</title>
<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.min.js"></script>
<style>
body { font-family: Arial, sans-serif; margin: 40px; color: #222; }
h1 { font-size: 22px; }
.grafico { max-width: 900px; }
</style>
</head>
<body>
<h1>Total de internações por ano (SUS)</h1>
<div class="grafico"><canvas id="grafico"></canvas></div>
<script>
const anos = __ANOS__;
const totais = __TOTAIS__;
new Chart(document.getElementById("grafico"), {
  type: "bar",
  data: {
    labels: anos,
    datasets: [{ label: "Internações", data: totais, backgroundColor: "#2e7d32" }]
  },
  options: { plugins: { legend: { display: false } } }
});
</script>
</body>
</html>
"""


def ler_gold(caminho: Path = ARQUIVO_GOLD) -> pd.DataFrame:
    """Lê a tabela de internações por ano da camada gold."""
    if not caminho.exists():
        raise FileNotFoundError(
            f"Tabela gold não encontrada: {caminho}. Rode python -m scripts.gold antes."
        )
    return pd.read_csv(caminho)


def gerar_html(tabela: pd.DataFrame) -> str:
    """Monta o HTML do painel com os anos e os totais em ordem."""
    tabela = tabela.sort_values("ano")
    anos = [str(a) for a in tabela["ano"]]
    totais = [int(t) for t in tabela["total_internacoes"]]
    return MODELO.replace("__ANOS__", json.dumps(anos)).replace(
        "__TOTAIS__", json.dumps(totais)
    )


def salvar_painel(html: str, caminho: Path = ARQUIVO_PAINEL) -> Path:
    """Salva o HTML do painel e devolve o caminho do arquivo."""
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(html, encoding="utf-8")
    return caminho


def main() -> None:
    destino = salvar_painel(gerar_html(ler_gold()))
    print(f"Painel salvo em: {destino}")


if __name__ == "__main__":
    main()
