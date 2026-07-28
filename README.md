# Churn Analysis — Dashboard Executivo

Projeto de portfólio para análise preditiva e evasão de clientes, construído com o dataset público **Telco Customer Churn** (https://www.kaggle.com/datasets/blastchar/telco-customer-churn). O objetivo foi estruturar um pipeline completo englobando Machine Learning para predição de churn, engenharia de dados em banco relacional e visualização executiva no Metabase.

![Painel Churn Analysis](metabase_dashboard.png)

## Perguntas que o projeto busca responder

1. Qual é o volume total de clientes ativos e a taxa média geral de churn na base?
2. Quantos clientes apresentam alta probabilidade de cancelamento prevista pelo modelo e como se distribuem por faixas de risco?
3. Quais perfis contratuais concentram as maiores taxas de cancelamento?

## Sobre o dataset

O dataset contém dados demográficos e transacionais de clientes de uma empresa de telecomunicação, utilizados como base para aplicação de algoritmos de Machine Learning.

**Colunas principais:**
- `probabilidade_churn` — probabilidade estimada de cancelamento gerada pelo modelo preditivo
- `Contract` — tipo de contrato (Month-to-month, One year, Two year)
- `InternetService` — tipo de serviço de internet
- `PaymentMethod` — forma de pagamento

## Tecnologias utilizadas

- **Python** (pandas, SQLAlchemy, Scikit-Learn) - extração, modelagem preditiva, limpeza e carga dos dados
- **MySQL** - armazenamento da tabela processada com as previsões
- **Metabase** - construção dos indicadores e painel executivo
- **Git/GitHub** - versionamento do código

## Estrutura do projeto

```
TELCO_COSTUMER_CHURN/
├── queries_metabase/
│   ├── cancellation_profile.sql
│   ├── costumer_distribution.sql
│   ├── costumers_likely_to_cancel.sql
│   ├── general_fee.sql
│   └── total_costumers.sql
├── src/
│   ├── cleaning.py
│   ├── explore.py
│   └── modeling.py
├── venv/
├── .env
├── .gitignore
├── metabase_dashboard.png
├── README.md
├── requiriments.txt
├── telco_clean.csv
└── Telco_customer_churn.xlsx
```

## Pipeline de dados e Machine Learning (ETL + ML)

**1. Extract**
Leitura da planilha original `Telco_customer_churn.xlsx` utilizando pandas.

**2. Transform & Modeling (Python)**
- Limpeza inicial e tratamento de valores nulos e inconsistentes na base de dados.
- **Machine Learning (`modeling.py`)**: Aplicação de algoritmos preditivos para calcular a `probabilidade_churn` de cada cliente com base em seu comportamento e características contratuais.
- Exportação da base processada e enriquecida para `telco_clean.csv`.

**3. Load**
Carga dos dados tratados e preditos para o banco de dados MySQL utilizando SQLAlchemy, criando a tabela `customers_com_previsoes` com suporte a parâmetros de conexão seguros (`allowPublicKeyRetrieval=true`).

**4. Visualização (Metabase)**
Conexão do Metabase ao MySQL para construção de consultas SQL modulares que alimentam os cartões macro de saúde e distribuição de risco.

## Decisões de limpeza e tratamentos realizados

| Ponto | Decisão | Motivo |
|---|---|---|
| Valores nulos em colunas categóricas e numéricas | Imputação ou remoção pontual | Garantir que o modelo de Machine Learning recebesse dados consistentes sem ruídos de nulos não tratados. |
| Variáveis irrelevantes para o modelo | Descarte de colunas identificadoras (ex: ID sem padrão preditivo) | Evitar sobreajuste (overfitting) e focar o aprendizado apenas nas features com poder preditivo real sobre o churn. |
| Padronização de tipos de dados | Conversão explícita de tipos no pipeline | Assegurar compatibilidade correta entre o pandas, a inserção no MySQL e os cálculos executados nas queries do Metabase. |

## Painel — Churn Analysis

O painel final conta com:
- **Total customers**: Volume total de clientes ativos na base.
- **General Fee**: Taxa média geral de churn representada em velocímetro com escala invertida.
- **Customers likely to cancel**: Quantidade de clientes sob risco imediato de cancelamento apontada pelo modelo.
- **Customer distribution**: Gráfico de barras com a distribuição de clientes por faixa de risco preditivo (Baixo, Médio e Alto).
- **Cancellation profile**: Tabela detalhada com as taxas de churn e volumetria segmentadas por perfil contratual.