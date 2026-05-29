# Healthcare Claims Analytics Platform

A portfolio-ready Business Intelligence / Data Analyst project that simulates a healthcare insurance analytics environment. The project covers synthetic healthcare claim generation, ETL, data warehouse modeling, SQL analysis, fraud-risk scoring, forecasting, and Power BI dashboard planning.

## Business Problem
A healthcare insurance company needs centralized reporting to monitor claims cost, claim volume, denial rates, provider performance, member utilization, and possible fraud indicators.

## Tools Used
- Python: data generation, ETL, fraud scoring, forecasting
- PostgreSQL: source tables and star-schema warehouse
- SQL: KPI queries and analytics
- Power BI: dashboard design and DAX measures
- GitHub: version control and documentation

## Folder Structure
```text
healthcare_claims_analytics/
├── data/
│   ├── raw/                  # generated source CSV files
│   └── processed/            # cleaned warehouse-ready CSV files
├── docs/                     # project explanation and data dictionary
├── notebooks/                # analysis notebook placeholder
├── powerbi/                  # DAX measures and dashboard layout
├── sql/                      # DDL and analytics SQL
├── src/                      # Python source code
├── .env.example
├── requirements.txt
└── README.md
```

## How to Run

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Generate synthetic healthcare data
Default record counts are portfolio-friendly and run on most laptops. You can increase counts inside `src/generate_data.py`.
```bash
python src/generate_data.py
```

### 3. Clean and transform data
```bash
python src/etl_pipeline.py
```

### 4. Create PostgreSQL database objects
Create a PostgreSQL database named `healthcare_claims`, then run:
```bash
psql -U postgres -d healthcare_claims -f sql/01_create_source_tables.sql
psql -U postgres -d healthcare_claims -f sql/02_create_star_schema.sql
```

### 5. Load data into PostgreSQL
Update `.env` using `.env.example`, then run:
```bash
python src/load_to_postgres.py
```

### 6. Run analytics queries
```bash
psql -U postgres -d healthcare_claims -f sql/03_analytics_queries.sql
```

### 7. Optional advanced analytics
```bash
python src/fraud_detection.py
python src/claims_forecasting.py
```

## Dashboard Pages
1. Executive Summary
2. Claims Analysis
3. Provider Performance
4. Member Analytics
5. Denial Management
6. Fraud Risk Monitoring
7. Financial Insights

## Key KPIs
- Total Claims
- Total Claim Amount
- Total Paid Amount
- Average Claim Cost
- Denial Rate
- Paid Ratio
- Average Processing Days
- Fraud Risk Claims
- Top Providers by Cost
- High Utilization Members

## Resume Bullets
- Designed and implemented a healthcare claims analytics platform using Python, PostgreSQL, SQL, and Power BI to analyze claims cost, denial trends, provider performance, and fraud-risk indicators.
- Developed a star-schema data warehouse with fact and dimension tables, improving analytics readiness and enabling executive-level KPI reporting.
- Built Python ETL pipelines to clean, validate, transform, and load healthcare claims datasets into PostgreSQL for scalable BI analysis.
- Created SQL analytics and Power BI DAX measures for claims trends, denial rates, member utilization, provider scorecards, and financial performance tracking.
