# Interview Questions and Answers

## 1. What was the goal of this project?
The goal was to build a healthcare claims analytics platform that helps insurance stakeholders monitor claims volume, paid amount, denial rates, provider performance, member utilization, and fraud-risk indicators.

## 2. What tools did you use?
I used Python for data generation and ETL, PostgreSQL for the data warehouse, SQL for analysis, and Power BI for dashboard design and KPI reporting.

## 3. Why did you use a star schema?
A star schema is easier for BI reporting because the fact table stores measurable business events while dimension tables provide descriptive context. This improves query simplicity and dashboard performance.

## 4. What are the main KPIs?
The main KPIs are total claims, total paid amount, average claim cost, denial rate, fraud-risk rate, paid ratio, and average processing days.

## 5. How did you identify fraud risk?
I used both rule-based indicators and an Isolation Forest anomaly detection model. High claim amount, unusual paid ratio, duplicate claim patterns, and out-of-network provider behavior were considered risk factors.

## 6. What business value does this project provide?
It helps leaders identify cost drivers, reduce claim denials, monitor provider performance, detect suspicious billing behavior, and improve financial planning.
