import pandas as pd
from sqlalchemy import create_engine
from sklearn.tree import DecisionTreeClassifier
from sklearn.preprocessing import LabelEncoder

# 1. CONEXÃO COM O BANCO
# Conecta o Python direto no seu PostgreSQL local
# Lembre-se de trocar 'sua_senha' pela senha real do banco
engine = create_engine('postgresql://postgres:sua_senha_aqui@localhost:5432/postgres')

print("🔌 Conectando ao Banco de Dados e lendo a tabela...")
# O Python executa o SQL e guarda o resultado numa variável (DataFrame)
df = pd.read_sql("SELECT * FROM funcionarios", engine)

# 2. TRATAMENTO DE DADOS (Pré-processamento)
# A IA não entende palavras como "Sales" ou "Female", ela só entende números.
# O LabelEncoder transforma cada texto em um número único (Ex: Sales = 1, HR = 2).
le = LabelEncoder()
df_ia = df.copy()

for column in df_ia.columns:
    if df_ia[column].dtype == 'object': # Se a coluna for texto
        df_ia[column] = le.fit_transform(df_ia[column])

# 3. SEPARAÇÃO (X e Y)
# X = As variáveis que vamos analisar (Idade, Salário, Cargo, etc.)
# y = O alvo que queremos prever (Attrition/Turnover)
X = df_ia.drop('attrition', axis=1)
y = df_ia['attrition']

# 4. TREINANDO A IA (Machine Learning)
# Usamos uma Árvore de Decisão. Ela cria regras "Se... Então..." para entender o padrão.
modelo = DecisionTreeClassifier(random_state=42)
modelo.fit(X, y)

# 5. RESULTADO (Feature Importance)
# O modelo nos diz matematicamente quais colunas foram mais úteis para prever a saída.
importancia = pd.DataFrame({
    'Fator': X.columns,
    'Importancia': modelo.feature_importances_
}).sort_values(by='Importancia', ascending=False)

print("\n🏆 TOP 5 FATORES QUE CAUSAM DEMISSÃO (SEGUNDO A IA):")
print(importancia.head(5))