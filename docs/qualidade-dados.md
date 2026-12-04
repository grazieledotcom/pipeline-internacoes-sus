# Qualidade dos dados: soma das causas x total de internações

## Contexto

Os dados do indicador MRB.4.01 (taxa de internação hospitalar por causas externas, SUS), disponíveis no Portal de Dados Abertos do SUS, trazem um total de internações e a separação desse total em oito tipos de causa externa (acidente de transporte terrestre, quedas, demais acidentes, agressões, intoxicações, lesões autoprovocadas, eventos de intenção indeterminada e demais causas externas).

A regra esperada é que a soma dos oito tipos seja igual ao total.

## O que foi medido

Arquivo: `mgdi_ms_km8.csv` (3.342.068 linhas).

- Linhas em que a soma dos tipos é diferente do total: **149.304** (cerca de 4,5% do arquivo).
- Distribuição da diferença (soma dos tipos menos total):

| Diferença | Linhas |
|---|---|
| +1 | 97.368 |
| +2 | 23.524 |
| +3 | 10.194 |
| +4 | 5.394 |
| +5 | 3.129 |

- Não foram encontradas linhas com diferença negativa. Em todas as linhas com erro, a soma dos tipos é maior que o total.
- Por sexo, as linhas com erro são: Masculino 87.522, Feminino 61.780 e Ignorado 2.
- Por ano, a quantidade de linhas com erro é maior no início da série (2001: 10.140) e cai até 2024 (4.089).

## Interpretação (hipótese, ainda não confirmada)

O padrão mais comum é a soma ultrapassar o total em exatamente 1. Uma explicação possível é que algumas internações sejam contadas em mais de uma categoria de causa, ou que o total não inclua alguma delas. A concentração nos primeiros anos também pode indicar mudança na forma de classificação ao longo do tempo.

Ainda é preciso confirmar essas explicações na ficha técnica ou nos metadados oficiais do indicador.

## Decisão para o projeto

Em vez de exigir igualdade, o teste de qualidade deve:

1. Verificar que a soma dos tipos nunca é menor que o total.
2. Registrar quantas linhas têm diferença maior que zero, sem falhar o pipeline.
3. Manter esta documentação atualizada quando a origem for confirmada.
