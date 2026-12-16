"""Camada gold: indicadores prontos para análise e para o painel.

Uso:
    python -m scripts.gold

O script:
1. lê a camada bronze (dados/bronze/internacoes.csv.gz);
2. aplica a limpeza da camada silver;
3. gera as tabelas de indicadores em dados/gold/.
"""

from pathlib import Path

import pandas as pd

from scripts.silver import construir_silver

ARQUIVO_BRONZE = Path("dados/bronze/internacoes.csv.gz")
PASTA_GOLD = Path("dados/gold")


def ler_bronze(caminho: Path = ARQUIVO_BRONZE) -> pd.DataFrame:
    """Lê a camada bronze gerada pela ingestão."""
    if not caminho.exists():
        raise FileNotFoundError(f"Camada bronze não encontrada: {caminho}. Rode a ingestão antes.")
    return pd.read_csv(caminho)


def internacoes_por_ano(silver: pd.DataFrame) -> pd.DataFrame:
    """Total de internações por ano."""
    return silver.groupby("ano", as_index=False)["total_internacoes"].sum()


def internacoes_por_sexo_ano(silver: pd.DataFrame) -> pd.DataFrame:
    """Total de internações por sexo e por ano."""
    return silver.groupby(["ano", "sexo"], as_index=False)["total_internacoes"].sum()


def salvar_gold(tabela: pd.DataFrame, nome: str, pasta: Path = PASTA_GOLD) -> Path:
    """Salva uma tabela gold em CSV e devolve o caminho do arquivo."""
    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / f"{nome}.csv"
    tabela.to_csv(destino, index=False)
    return destino


def main() -> None:
    silver = construir_silver(ler_bronze())

    por_ano = internacoes_por_ano(silver)
    por_sexo_ano = internacoes_por_sexo_ano(silver)

    destino_ano = salvar_gold(por_ano, "internacoes_por_ano")
    destino_sexo = salvar_gold(por_sexo_ano, "internacoes_por_sexo_ano")

    print(f"Tabela salva: {destino_ano} ({len(por_ano)} linhas)")
    print(f"Tabela salva: {destino_sexo} ({len(por_sexo_ano)} linhas)")


if __name__ == "__main__":
    main()
