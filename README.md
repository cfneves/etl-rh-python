# ETL RH — Python (Bronze | Silver | Gold)

Projeto de **ETL em Python** estruturado no padrão **Bronze, Silver e Gold**, aplicado a uma base de Recursos Humanos em Excel.  
O foco do projeto é **engenharia de dados**, com rastreabilidade, padronização, tratamento e entrega de dados curados em formato **Parquet**.

---

## 🎯 Objetivo do Projeto

Construir um pipeline ETL completo que:

- Preserve o dado original (raw)
- Realize limpeza, padronização e tratamento
- Modele os dados para consumo analítico
- Entregue tabelas finais prontas para uso
- Seja reproduzível, versionável e executável localmente

---

## 🏗️ Arquitetura do Projeto

O pipeline segue rigorosamente a arquitetura **Bronze → Silver → Gold**:


### Estrutura de Pastas

rh/
├── data/
│ ├── landing/
│ │ └── Base_dados_rh.xlsx
│ ├── bronze/
│ │ └── Base_dados_rh.xlsx
│ ├── silver/
│ │ └── rh_silver.parquet
│ └── gold/
│ ├── dim_colaborador.parquet
│ ├── dim_departamento.parquet
│ ├── dim_cargo.parquet
│ ├── fact_rh.parquet
│ ├── mart_headcount_departamento.parquet
│ ├── mart_salary_stats_departamento.parquet
│ └── mart_hires_by_month.parquet
│
├── logs/
│
├── src/
│ ├── extract_bronze.py
│ ├── transform_silver.py
│ └── build_gold.py
│
├── run_pipeline.py
├── requirements.txt
└── README.md


---

## 🧱 Camadas do ETL

### 🔹 Landing
- Entrada manual do arquivo Excel
- Nenhuma transformação
- Simula ingestão externa

### 🔹 Bronze (Raw)
- Cópia **1:1** do arquivo da landing
- Mantém o dado original imutável
- Permite auditoria e reprocessamento

### 🔹 Silver (Tratamento)
Aplicações realizadas:
- Padronização de nomes de colunas
- Remoção de acentos e normalização de texto
- Conversão de tipos (datas e numéricos)
- Split da coluna `Salario-Cargo` em:
  - `salario` (numérico)
  - `cargo` (texto)
- Normalização de campos como sexo, status e satisfação

Entrega:
- `rh_silver.parquet`

### 🔹 Gold (Dados Curados)

Modelagem e agregações finais para consumo.

#### Dimensões
- `dim_colaborador`
- `dim_departamento`
- `dim_cargo`

#### Fato
- `fact_rh`

#### Marts (Agregados)
- `mart_headcount_departamento`
- `mart_salary_stats_departamento`
- `mart_hires_by_month`

---

## ▶️ Execução do Pipeline

1️⃣ Criar ambiente virtual
```bash
python -m venv .venv

2️⃣ Ativar o ambiente

Windows
.venv\Scripts\activate

Linux / Mac
source .venv/bin/activate

3️⃣ Instalar dependências
pip install -r requirements.txt

4️⃣ Executar o ETL
python run_pipeline.py

✔ Saída esperada
▶ BRONZE
▶ SILVER
▶ GOLD
✔ PIPELINE FINALIZADO


📦 Dependências
Todas as dependências estão declaradas em requirements.txt:

pandas
openpyxl
pyarrow
unidecode

🔍 Visualização dos Dados (Gold)
Os dados finais podem ser visualizados via:

Jupyter Notebook no VS Code
Extensões de visualização Parquet
Scripts Python auxiliares

import pandas as pd
df = pd.read_parquet("data/gold/fact_rh.parquet")
df.head()

📌 Observações Finais

Projeto 100% ETL, sem ferramentas de BI
Streamlit ou notebooks são usados apenas para inspeção
Estrutura preparada para evolução com:
Data Quality
Logs
Orquestração
Novas fontes de dados

👤 Autor

Projeto desenvolvido para fins de estudo, portfólio e prática em Engenharia de Dados com Python - ETL
Cláudio Ferreira Neves