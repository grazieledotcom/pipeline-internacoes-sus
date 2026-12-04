# Pipeline de internações hospitalares (SUS)

Projeto de engenharia de dados que organiza dados públicos de internações hospitalares do SUS (DATASUS) em camadas de tratamento e prepara tabelas prontas para análise.

> Este projeto usa apenas dados públicos ou sintéticos. Nenhum dado real de paciente deve ser enviado ao repositório.

## Objetivo

- Ingerir arquivos de internações hospitalares.
- Limpar e padronizar os dados (camadas bronze, silver e gold).
- Gerar indicadores como número de internações, tempo médio de permanência e custo médio por estado.

## Estrutura do projeto

```
pipeline-internacoes-sus/
├── README.md        # Apresentação do projeto
├── requirements.txt # Bibliotecas Python necessárias
├── .gitignore       # Arquivos que não devem ir para o GitHub
├── dados/           # Arquivos de entrada (não versionados)
├── scripts/         # Código do pipeline
├── testes/          # Testes automatizados
└── docs/            # Documentação e decisões técnicas
```

## Como executar

1. Crie um ambiente virtual e instale as dependências:

```bash
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Coloque um arquivo CSV de exemplo em `dados/` (por exemplo, `internacoes_exemplo.csv`).

3. Rode o script de ingestão:

```bash
python scripts/ingestao.py dados/internacoes_exemplo.csv
```

## Status

- [x] Estrutura inicial do projeto
- [ ] Ingestão dos arquivos do DATASUS
- [ ] Camada silver (limpeza e padronização)
- [ ] Camada gold (indicadores)
- [ ] Testes de qualidade de dados
- [ ] Painel de visualização

## Tecnologias

- Python
- SQL
- DuckDB (planejado)
- dbt (planejado)
