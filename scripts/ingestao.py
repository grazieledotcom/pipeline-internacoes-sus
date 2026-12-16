"""Ingestão dos arquivos de internações (camada bronze).

Uso:
    python scripts/ingestao.py caminho/para/arquivo.csv

O script:
1. lê o CSV;
2. confere se as colunas necessárias existem;
3. salva uma cópia dos dados em dados/bronze/internacoes.csv.gz.
"""

import sys
from pathlib import Path

import pandas as pd

from scripts.qualidade import COL_MULTIPLICADOR, COL_POPULACAO, COL_TOTAL

PASTA_BRONZE = Path("dados/bronze")
COLUNAS_OBRIGATORIAS = [COL_TOTAL, COL_POPULACAO, COL_MULTIPLICADOR]


def ler_internacoes(caminho: Path) -> pd.DataFrame:
    """Lê um arquivo CSV de internações e devolve um DataFrame."""
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
    return pd.read_csv(caminho)


def validar_colunas(df: pd.DataFrame) -> pd.DataFrame:
    """Confere se as colunas obrigatórias existem. Se faltar alguma, gera erro."""
    faltando = [c for c in COLUNAS_OBRIGATORIAS if c not in df.columns]
    if faltando:
        raise ValueError(f"Colunas obrigatórias ausentes: {faltando}")
    return df


def salvar_bronze(df: pd.DataFrame, pasta: Path = PASTA_BRONZE) -> Path:
    """Salva os dados brutos em CSV compactado e devolve o caminho do arquivo."""
    pasta.mkdir(parents=True, exist_ok=True)
    destino = pasta / "internacoes.csv.gz"
    df.to_csv(destino, index=False, compression="gzip")
    return destino


def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python scripts/ingestao.py caminho/para/arquivo.csv")
        sys.exit(1)

    caminho = Path(sys.argv[1])
    df = validar_colunas(ler_internacoes(caminho))
    destino = salvar_bronze(df)

    print(f"Arquivo lido: {caminho}")
    print(f"Linhas: {len(df)}")
    print(f"Colunas: {list(df.columns)}")
    print(f"Camada bronze salva em: {destino}")


if __name__ == "__main__":
    main()
