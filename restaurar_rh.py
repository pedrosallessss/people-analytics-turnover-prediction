import pandas as pd
from sqlalchemy import create_engine, text

# --- CONFIGURAÇÕES ---
ARQUIVO_CSV = "WA_Fn-UseC_-HR-Employee-Attrition.csv"
SENHA_BANCO = "sua_senha_aqui" 

# --- 1. CONEXÃO ---
engine = create_engine(f'postgresql://postgres:{SENHA_BANCO}@localhost:5432/postgres')
conn = engine.connect()

print("⏳ Iniciando restauração...")

# --- 2. RECRIAR A ESTRUTURA ---
# O PostgreSQL vai criar tudo em minúsculo (age, attrition, etc)
sql_estrutura = text("""
    DROP TABLE IF EXISTS public.funcionarios;

    CREATE TABLE public.funcionarios (
        Age INTEGER,
        Attrition VARCHAR(10),
        BusinessTravel VARCHAR(50),
        DailyRate INTEGER,
        Department VARCHAR(50),
        DistanceFromHome INTEGER,
        Education INTEGER,
        EducationField VARCHAR(50),
        EmployeeCount INTEGER,
        EmployeeNumber INTEGER,
        EnvironmentSatisfaction INTEGER,
        Gender VARCHAR(10),
        HourlyRate INTEGER,
        JobInvolvement INTEGER,
        JobLevel INTEGER,
        JobRole VARCHAR(50),
        JobSatisfaction INTEGER,
        MaritalStatus VARCHAR(20),
        MonthlyIncome INTEGER,
        MonthlyRate INTEGER,
        NumCompaniesWorked INTEGER,
        Over18 VARCHAR(5),
        OverTime VARCHAR(5),
        PercentSalaryHike INTEGER,
        PerformanceRating INTEGER,
        RelationshipSatisfaction INTEGER,
        StandardHours INTEGER,
        StockOptionLevel INTEGER,
        TotalWorkingYears INTEGER,
        TrainingTimesLastYear INTEGER,
        WorkLifeBalance INTEGER,
        YearsAtCompany INTEGER,
        YearsInCurrentRole INTEGER,
        YearsSinceLastPromotion INTEGER,
        YearsWithCurrManager INTEGER
    );
""")

print("🔨 Criando tabela 'funcionarios'...")
conn.execute(sql_estrutura)
conn.commit()

# --- 3. INSERIR OS DADOS DO CSV ---
print("📂 Lendo CSV e inserindo dados...")
try:
    df = pd.read_csv(ARQUIVO_CSV)
    
    # Transforma 'Age' em 'age', 'JobRole' em 'jobrole', etc...
    df.columns = df.columns.str.lower()
    
    # Insere no banco
    df.to_sql('funcionarios', engine, if_exists='append', index=False)
    
    print(f"✅ SUCESSO! {len(df)} linhas inseridas na tabela 'funcionarios'.")
    print("Agora seu Power BI e Scripts vão rodar liso!")

except Exception as e:
    print(f"❌ Erro ao inserir dados: {e}")

conn.close()