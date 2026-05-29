DROP TABLE IF EXISTS raw_denials, raw_claims, raw_hospitals, raw_providers, raw_members, raw_diagnosis, raw_procedures CASCADE;

CREATE TABLE raw_members (
    member_id VARCHAR(20) PRIMARY KEY,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    gender VARCHAR(20),
    age INT,
    state VARCHAR(2),
    enrollment_date DATE,
    plan_type VARCHAR(50),
    risk_score NUMERIC(5,2)
);

CREATE TABLE raw_providers (
    provider_id VARCHAR(20) PRIMARY KEY,
    provider_name VARCHAR(150),
    specialty VARCHAR(100),
    state VARCHAR(2),
    network_status VARCHAR(30)
);

CREATE TABLE raw_hospitals (
    hospital_id VARCHAR(20) PRIMARY KEY,
    hospital_name VARCHAR(150),
    state VARCHAR(2),
    region VARCHAR(50)
);

CREATE TABLE raw_diagnosis (
    diagnosis_code VARCHAR(20) PRIMARY KEY,
    diagnosis_description VARCHAR(150)
);

CREATE TABLE raw_procedures (
    procedure_code VARCHAR(20) PRIMARY KEY,
    procedure_description VARCHAR(150),
    procedure_category VARCHAR(100)
);

CREATE TABLE raw_claims (
    claim_id VARCHAR(20) PRIMARY KEY,
    member_id VARCHAR(20),
    provider_id VARCHAR(20),
    hospital_id VARCHAR(20),
    service_date DATE,
    submitted_date DATE,
    processed_date DATE,
    claim_amount NUMERIC(12,2),
    paid_amount NUMERIC(12,2),
    claim_status VARCHAR(30),
    diagnosis_code VARCHAR(20),
    procedure_code VARCHAR(20),
    processing_days INT,
    paid_ratio NUMERIC(8,4),
    denial_flag INT,
    fraud_risk_score NUMERIC(8,4)
);

CREATE TABLE raw_denials (
    denial_id VARCHAR(20) PRIMARY KEY,
    claim_id VARCHAR(20),
    denial_reason VARCHAR(150),
    denial_date DATE
);
