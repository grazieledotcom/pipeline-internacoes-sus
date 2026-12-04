"""Regras de cálculo e de qualidade para o indicador de internações por causas externas."""

import pandas as pd

COL_TOTAL = "Numerador - Número de internaçoes causas externas"
COL_POPULACAO = "Denominador - Populaçao estimada"
COL_MULTIPLICADOR = "Multiplicador"
PREFIXO_TIPO = "Numerador - Número intern."


def colunas_tipos(df: pd.DataFrame) -> list[str]:
    """Devolve as colunas de cada tipo de causa externa (transporte, quedas etc.)."""
    return [c for c in df.columns if c.startswith(PREFIXO_TIPO)]


def linhas_com_soma_incorreta(df: pd.DataFrame) -> pd.DataFrame:
    """Devolve as linhas em que a soma dos tipos não bate com o total de internações."""
    soma = df[colunas_tipos(df)].sum(axis=1)
    return df[soma != df[COL_TOTAL]]


def diferenca_soma(df: pd.DataFrame) -> pd.Series:
    """Diferença entre a soma dos tipos e o total (positiva quando a soma passa do total)."""
    return df[colunas_tipos(df)].sum(axis=1) - df[COL_TOTAL]


def linhas_com_soma_menor_que_total(df: pd.DataFrame) -> pd.DataFrame:
    """Linhas em que a soma dos tipos é menor que o total. Esse caso não deveria existir."""
    return df[diferenca_soma(df) < 0]


def calcular_taxa(df: pd.DataFrame) -> pd.Series:
    """Taxa de internação por 100 mil habitantes: numerador ÷ denominador × multiplicador."""
    return df[COL_TOTAL] / df[COL_POPULACAO] * df[COL_MULTIPLICADOR]
