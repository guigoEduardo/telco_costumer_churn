import pandas as pd

# Guarda o arquivo na memória
df = pd.read_excel('Telco_customer_churn.xlsx')

# Retorna o número de linhas e colunas
print(df.shape)

# Mostra as 5 primeiras linhas 
print(df.head())

# Retorna os tipos de dados, quantos dados nulos e espaço ocupado na memória
print(df.info())