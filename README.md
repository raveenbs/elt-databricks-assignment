# elt-databricks-assignment

This project implements an ELT pipeline on Databricks using the Telecom Customer Churn dataset.


Ingest raw CSV files from Azure Data Lake Storage Gen2 (ADLS) using Databricks Autoloader

Transform data to handle missing values and anonymize PII (CustomerID)

Store cleaned & aggregated data in Delta Lake tables (Bronze → Silver → Gold)

Orchestrate hourly refreshes with Databricks Workflows

Enable analytics & reporting via Power BI, Tableau, or Metabase

🏗️ Architecture
ADLS (Raw CSV) → Bronze (Raw Delta) → Silver (Clean Delta) → Gold (Aggregated Delta) → BI Reports


Bronze → Raw ingested data (CSV as-is)

Silver → Cleaned data (missing values handled, CustomerID anonymized)

Gold → Aggregated tables optimized for reporting (e.g., churn rate, revenue analysis)

🛠️ Tech Stack

Databricks (Delta Lake, Spark, Autoloader, Workflows)

Azure Data Lake Storage Gen2 (data lake)

Python / PySpark (transformations)

Unity Catalog (data governance & security)

BI Tools (Metabase / Power BI / Tableau)

📂 Dataset Schema

CustomerID → Unique identifier (anonymized)

Age → Customer’s age

Gender → Male / Female

Tenure → Months with provider

MonthlyCharges → Monthly fee charged

ContractType → Month-to-Month / One-Year / Two-Year

InternetService → DSL / Fiber Optic / None

TechSupport → Yes / No

TotalCharges → MonthlyCharges × Tenure

Churn → Target variable (Yes / No)

🔐 PII Anonymization

CustomerID is hashed with SHA-256 for privacy

Raw identifiers are dropped after the Silver stage
