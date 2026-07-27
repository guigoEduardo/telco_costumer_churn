import pandas as pd

# Carrega a base de dados
df = pd.read_excel("Telco_customer_churn.xlsx")

# Corrige a coluna 'Total Charges'
df["Total Charges"] = pd.to_numeric(df["Total Charges"], errors="coerce")
df["Total Charges"] = df["Total Charges"].fillna(0)

# Remove colunas desnecessárias
colunas_para_remover = [
    "CustomerID", "Count", "Country", "State", "City", 
    "Zip Code", "Lat Long", "Latitude", "Longitude", 
    "Churn Score", "CLTV", "Churn Reason", "Churn Label"
]
df = df.drop(columns=colunas_para_remover)

# Salva os dados limpos em um novo arquivo CSV na pasta raiz
df.to_csv("telco_clean.csv", index=False)
print("Dados limpos salvos em 'telco_clean.csv'")