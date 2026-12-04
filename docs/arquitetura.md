# Arquitetura do pipeline

## Fluxo geral

```
Arquivos do DATASUS (CSV)
        │
        ▼
  Bronze  →  dados brutos, exatamente como chegaram
        │
        ▼
  Silver  →  dados limpos e padronizados (tipos, datas, nomes de colunas)
        │
        ▼
  Gold    →  indicadores prontos para análise e painel
```

## Decisões técnicas

- **Por que camadas?** Manter os dados brutos permite refazer a limpeza sem baixar tudo de novo.
- **Por que DuckDB?** Roda localmente, sem servidor, e é rápido para arquivos grandes.
- **Privacidade:** apenas dados públicos ou sintéticos entram no repositório.

## Pendências

- Definir colunas obrigatórias na camada silver.
- Definir indicadores da camada gold.
