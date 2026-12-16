"""Camada silver: limpeza e padronização dos dados de internações.

Regras desta etapa:
- nomes de colunas em letras minúsculas, sem acentos e com "_" no lugar de espaços;
- colunas numéricas convertidas para número (valores inválidos viram vazio);
- linhas sem total ou sem população são removidas;
- linhas repetidas são removidas.
"""

import re
import unicodedata

import pandas as pd

from scripts.qualidade import (
    COL_MULTIPLICADOR,
    COL_POPULACAO,
    COL_TOTAL,
    PREFIXO_TIPO,
    colunas_tipos,
)

NOMES_FIXOS = {
    COL_TOTAL: "total_internacoes",
    COL_POPULACAO: "populacao",
    COL_MULTIPLICADOR: "multiplicador",
}


def _snake_case(texto: str) -> str:
    """Transforma um texto em snake_case sem acentos."""
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("ascii")
    return re.sub(r"[^a-z0-9]+", "_", sem_acento.lower()).strip("_")


def nome_padronizado(coluna: str) -> str:
    """Devolve o nome novo de uma coluna da camada silver."""
    if coluna in NOMES_FIXOS:
        return NOMES_FIXOS[coluna]
    if coluna.startswith(PREFIXO_TIPO):
        return "tipo_" + _snake_case(coluna[len(PREFIXO_TIPO):])
    return _snake_case(coluna)


def construir_silver(df: pd.DataFrame) -> pd.DataFrame:
    """Recebe os dados brutos (bronze) e devolve a tabela limpa (silver)."""
    saida = df.copy()

    colunas_numericas = [c for c in NOMES_FIXOS if c in saida.columns] + colunas_tipos(saida)
    for coluna in colunas_numericas:
        saida[coluna] = pd.to_numeric(saida[coluna], errors="coerce")

    saida = saida.dropna(subset=[COL_TOTAL, COL_POPULACAO])
    saida = saida.drop_duplicates()
    saida = saida.rename(columns={c: nome_padronizado(c) for c in saida.columns})

    return saida.reset_index(drop=True)
