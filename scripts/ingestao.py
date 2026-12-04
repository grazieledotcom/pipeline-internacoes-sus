"""Ingestão inicial de dados de internações.

Uso:
    python scripts/ingestao.py caminho/para/arquivo.csv

Por enquanto, o script lê o CSV, mostra as colunas e o número de linhas.
As próximas etapas (limpeza e carga) serão adicionadas depois.
"""

import sys
from pathlib import Path

import pandas as pd


def ler_internacoes(caminho: Path) -> pd.DataFrame:
    """Lê um arquivo CSV de internações e devolve um DataFrame."""
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
    return pd.read_csv(caminho)


def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python scripts/ingestao.py caminho/para/arquivo.csv")
        sys.exit(1)

    caminho = Path(sys.argv[1])
    df = ler_internacoes(caminho)

    print(f"Arquivo lido: {caminho}")
    print(f"Linhas: {len(df)}")
    print(f"Colunas: {list(df.columns)}")


if __name__ == "__main__":
    main()
