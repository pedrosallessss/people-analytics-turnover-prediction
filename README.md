# 📊 Análise de Turnover com Machine Learning & Power BI

## 🎯 Objetivo
Projeto de People Analytics para identificar os principais fatores que levam ao turnover (demissão) de funcionários, utilizando dados reais da IBM (Kaggle).

## 🛠️ Tecnologias Utilizadas
- **Python**: Extração e Tratamento de Dados (Pandas).
- **Machine Learning**: Algoritmo Decision Tree para descobrir a importância das variáveis (Scikit-Learn).
- **SQL (PostgreSQL)**: Armazenamento e consulta dos dados.
- **Power BI**: Dashboard interativo para tomada de decisão.

## 🚀 Como rodar este projeto
1. Instale as dependências: `pip install -r requirements.txt`
2. Configure seu banco de dados PostgreSQL.
3. Rode `restaurar_rh.py` para criar as tabelas e carregar os dados.
4. Rode `analise_turnover.py` para ver os insights de Machine Learning.

## 📊 Resultados
O modelo identificou que **Renda Mensal** e **Horas Extras** são os fatores mais críticos para a retenção de talentos.
![Dashboard Preview](![alt text](dashboard_preview.png))