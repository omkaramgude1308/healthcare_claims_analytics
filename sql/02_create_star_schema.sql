DROP TABLE IF EXISTS fact_claims CASCADE;
DROP TABLE IF EXISTS dim_member, dim_provider, dim_hospital, dim_diagnosis, dim_procedure, dim_date CASCADE;

CREATE TABLE dim_member AS SELECT * FROM raw_members;
ALTER TABLE dim_member ADD PRIMARY KEY (member_id);

CREATE TABLE dim_provider AS SELECT * FROM raw_providers;
ALTER TABLE dim_provider ADD PRIMARY KEY (provider_id);

CREATE TABLE dim_hospital AS SELECT * FROM raw_hospitals;
ALTER TABLE dim_hospital ADD PRIMARY KEY (hospital_id);

CREATE TABLE dim_diagnosis AS SELECT * FROM raw_diagnosis;
ALTER TABLE dim_diagnosis ADD PRIMARY KEY (diagnosis_code);

CREATE TABLE dim_procedure AS SELECT * FROM raw_procedures;
ALTER TABLE dim_procedure ADD PRIMARY KEY (procedure_code);

CREATE TABLE dim_date AS
SELECT DISTINCT
    service_date AS date_key,
    EXTRACT(YEAR FROM service_date)::INT AS year,
    EXTRACT(QUARTER FROM service_date)::INT AS quarter,
    EXTRACT(MONTH FROM service_date)::INT AS month,
    TO_CHAR(service_date, 'Month') AS month_name,
    EXTRACT(DOW FROM service_date)::INT AS day_of_week
FROM raw_claims;
ALTER TABLE dim_date ADD PRIMARY KEY (date_key);

CREATE TABLE fact_claims AS
SELECT
    claim_id,
    member_id,
    provider_id,
    hospital_id,
    service_date AS date_key,
    diagnosis_code,
    procedure_code,
    submitted_date,
    processed_date,
    claim_amount,
    paid_amount,
    claim_status,
    processing_days,
    paid_ratio,
    denial_flag,
    fraud_risk_score
FROM raw_claims;

ALTER TABLE fact_claims ADD PRIMARY KEY (claim_id);
ALTER TABLE fact_claims ADD CONSTRAINT fk_member FOREIGN KEY (member_id) REFERENCES dim_member(member_id);
ALTER TABLE fact_claims ADD CONSTRAINT fk_provider FOREIGN KEY (provider_id) REFERENCES dim_provider(provider_id);
ALTER TABLE fact_claims ADD CONSTRAINT fk_hospital FOREIGN KEY (hospital_id) REFERENCES dim_hospital(hospital_id);
ALTER TABLE fact_claims ADD CONSTRAINT fk_date FOREIGN KEY (date_key) REFERENCES dim_date(date_key);
ALTER TABLE fact_claims ADD CONSTRAINT fk_diagnosis FOREIGN KEY (diagnosis_code) REFERENCES dim_diagnosis(diagnosis_code);
ALTER TABLE fact_claims ADD CONSTRAINT fk_procedure FOREIGN KEY (procedure_code) REFERENCES dim_procedure(procedure_code);

CREATE INDEX idx_fact_claims_date ON fact_claims(date_key);
CREATE INDEX idx_fact_claims_provider ON fact_claims(provider_id);
CREATE INDEX idx_fact_claims_member ON fact_claims(member_id);
