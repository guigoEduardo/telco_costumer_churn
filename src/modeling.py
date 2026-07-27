import os
import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

# Carrega as variáveis do arquivo .env
load_dotenv()

usuario = os.getenv("DB_USER")
senha = os.getenv("DB_PASSWORD")
host = os.getenv("DB_HOST")
porta = os.getenv("DB_PORT")
banco = os.getenv("DB_NAME")

# Lê diretamente o arquivo CSV limpo
df = pd.read_csv("telco_clean.csv")

# Converte variáveis categóricas em numéricas com One-Hot Encoding
df_encoded = pd.get_dummies(df, drop_first=True)

# Separa variáveis preditoras (X) da variável alvo (y)
X = df_encoded.drop(columns=["Churn Value"])
y = df_encoded["Churn Value"]

# Divide os dados em treino (80%) e teste (20%)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Treina o modelo de Regressão Logística
modelo = LogisticRegression(max_iter=1000)
modelo.fit(X_train, y_train)

# Avalia o modelo no terminal
previsoes = modelo.predict(X_test)
print(f"Acurácia do modelo: {accuracy_score(y_test, previsoes):.2f}")
print("\nRelatório de Classificação:")
print(classification_report(y_test, previsoes))

# Calcula a probabilidade de churn (coluna 1) para todos os clientes originais
probabilidades_churn = modelo.predict_proba(X)[:, 1]

# Adiciona a probabilidade de volta ao DataFrame original
df['Probabilidade_Churn'] = probabilidades_churn

# Cria a conexão com o MySQL usando variáveis de ambiente
engine = create_engine(f"mysql+pymysql://{usuario}:{senha}@{host}:{porta}/{banco}")

# Salva a base enriquecida com as previsões em uma nova tabela no banco
df.to_sql("customers_com_previsoes", con=engine, if_exists="replace", index=False)