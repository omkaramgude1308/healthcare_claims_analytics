# Step-by-Step Project Explanation

## 1. Project Goal
This project simulates how a healthcare insurance company analyzes medical claims. The goal is to help business leaders understand claim cost, denial rates, provider behavior, member utilization, and fraud risk.

## 2. Business Questions
The project answers questions such as:
- How many claims are processed every month?
- Which providers are driving the highest paid amounts?
- Which members have unusually high utilization?
- What are the most common denial reasons?
- Are there duplicate or suspicious claims?
- What is the expected claims cost for upcoming months?

## 3. Data Creation
The `src/generate_data.py` script creates realistic synthetic data for:
- Members
- Providers
- Hospitals
- Diagnosis codes
- Procedure codes
- Claims
- Denials

The data is saved as CSV files in `data/raw/`.

## 4. ETL Process
The `src/etl_pipeline.py` script performs ETL:

### Extract
Reads raw CSV files from `data/raw/`.

### Transform
Cleans missing values, standardizes dates, calculates fields like paid ratio and processing days, and prepares warehouse-friendly tables.

### Load Preparation
Exports cleaned data to `data/processed/`.

## 5. Database Design
The warehouse uses a star schema.

### Fact Table
`fact_claims` stores claim-level measures such as claim amount, paid amount, processing days, denial flag, and fraud-risk score.

### Dimension Tables
- `dim_member`
- `dim_provider`
- `dim_date`
- `dim_diagnosis`
- `dim_procedure`
- `dim_hospital`

This design is common in BI because it makes reporting faster and easier.

## 6. SQL Analytics
The file `sql/03_analytics_queries.sql` contains queries for:
- Monthly claims trends
- Provider performance
- Member utilization
- Denial analysis
- Duplicate claim detection
- Cost outlier detection
- State-level financial analysis

## 7. Fraud Detection
The `src/fraud_detection.py` script uses rules and an Isolation Forest model to flag suspicious claims. Examples include:
- Very high claim amounts
- Duplicate member/provider/procedure/date combinations
- Providers with unusually high average paid amount
- Claims with high paid-to-claim ratios

## 8. Forecasting
The `src/claims_forecasting.py` script aggregates monthly paid amounts and uses time-series modeling to forecast future claims cost.

## 9. Power BI Dashboard
Use the processed CSV files or PostgreSQL warehouse tables as Power BI data sources. Dashboard pages are documented in `powerbi/dashboard_layout.md`, and DAX measures are in `powerbi/dax_measures.md`.

## 10. How to Explain This in an Interview
You can say:

"I built a healthcare claims analytics platform to simulate a real insurance BI environment. I generated synthetic healthcare data, designed a star-schema warehouse, created Python ETL pipelines, loaded the data into PostgreSQL, wrote SQL queries for claims and provider analysis, and designed Power BI dashboards for executives. The project focuses on claim cost trends, denial analysis, member utilization, provider scorecards, and fraud-risk detection."
