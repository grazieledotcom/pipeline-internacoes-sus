# Pipeline de internações hospitalares (SUS)

> **Painel online:** https://grazieledotcom.github.io/pipeline-internacoes-sus/

Projeto de engenharia de dados que organiza dados públicos de internações hospitalares do SUS (DATASUS) em camadas de tratamento e prepara tabelas prontas para análise.

> Este projeto usa apenas dados públicos ou sintéticos. Nenhum dado real de paciente deve ser enviado ao repositório.

## Objetivo

- Ingerir arquivos de internações hospitalares.
- Limpar e padronizar os dados (camadas bronze, silver e gold).
- Gerar indicadores como número de internações, tempo médio de permanência e custo médio por estado.

## Estrutura do projeto

```
pipeline-internacoes-sus/
├── README.md              # Apresentação do projeto
├── requirements.txt       # Bibliotecas Python necessárias
├── .gitignore             # Arquivos que não devem ir para o GitHub
├── dados/                 # Arquivos de entrada (não versionados)
├── scripts/
│   ├── ingestao.py        # Camada bronze: leitura e validação do CSV
│   ├── silver.py          # Camada silver: limpeza e padronização
│   ├── gold.py            # Camada gold: indicadores por ano e por sexo
│   ├── painel.py          # Gera o painel HTML a partir da gold
│   └── qualidade.py       # Cálculo da taxa e regras de qualidade
├── testes/
│   ├── test_ingestao.py
│   ├── test_silver.py
│   ├── test_gold.py
│   ├── test_painel.py
│   └── test_qualidade.py
└── docs/
    ├── arquitetura.md     # Desenho do pipeline e decisões técnicas
    ├── painel.html        # Painel de internações por ano
    └── qualidade-dados.md # Achados da checagem de qualidade
```

## Resultados

A primeira etapa do pipeline foi a checagem de qualidade sobre o indicador MRB.4.01 (taxa de internação hospitalar por causas externas, SUS).

- **3.342.068 linhas** analisadas.
- **149.304 linhas** (cerca de 4,5%) em que a soma dos tipos de causa não bate com o total de internações.
- **Nenhuma linha** com soma menor que o total. Em todos os casos, a soma fica igual ou acima do total, e a diferença mais comum é de exatamente 1.
- As diferenças se concentram nos primeiros anos da série.

A regra e os números completos estão em [docs/qualidade-dados.md](docs/qualidade-dados.md).

![Painel de qualidade dos dados](docs/painel.png)

## Como executar

1. Crie um ambiente virtual e instale as dependências:

```bash
python -m venv .venv
source .venv/bin/activate   # no Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

2. Baixe um arquivo CSV do [Portal de Dados Abertos do SUS](https://dadosabertos.saude.gov.br) e salve em `dados/`.

3. Gere a camada bronze (ingestão), trocando `NOME_DO_ARQUIVO.csv` pelo nome do seu arquivo:

```bash
python -m scripts.ingestao dados/NOME_DO_ARQUIVO.csv
```

4. Gere a camada gold (indicadores por ano e por sexo):

```bash
python -m scripts.gold
```

5. Gere o painel, que cria o arquivo `docs/painel.html`:

```bash
python -m scripts.painel
```

6. Rode os testes:

```bash
python -m pytest testes
```

## Status

- [x] Estrutura inicial do projeto
- [x] Ingestão dos arquivos do DATASUS
- [x] Camada silver (limpeza e padronização)
- [x] Camada gold (indicadores)
- [x] Testes de qualidade de dados
- [x] Painel de visualização

## Tecnologias

- Python
- Pandas
- Pytest
- SQL
- DuckDB (planejado)
- dbt (planejado)
