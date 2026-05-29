-- 1. Executive KPI Summary
SELECT
    COUNT(*) AS total_claims,
    ROUND(SUM(claim_amount), 2) AS total_claim_amount,
    ROUND(SUM(paid_amount), 2) AS total_paid_amount,
    ROUND(AVG(claim_amount), 2) AS avg_claim_amount,
    ROUND(AVG(processing_days), 2) AS avg_processing_days,
    ROUND(100.0 * SUM(denial_flag) / COUNT(*), 2) AS denial_rate_pct,
    ROUND(AVG(fraud_risk_score), 4) AS avg_fraud_risk_score
FROM fact_claims;

-- 2. Monthly Claims Trend
SELECT
    d.year,
    d.month,
    COUNT(*) AS claims_count,
    ROUND(SUM(f.claim_amount), 2) AS total_claim_amount,
    ROUND(SUM(f.paid_amount), 2) AS total_paid_amount,
    ROUND(AVG(f.claim_amount), 2) AS avg_claim_amount
FROM fact_claims f
JOIN dim_date d ON f.date_key = d.date_key
GROUP BY d.year, d.month
ORDER BY d.year, d.month;

-- 3. Top Providers by Paid Amount
SELECT
    p.provider_id,
    p.provider_name,
    p.specialty,
    p.network_status,
    COUNT(*) AS claims_count,
    ROUND(SUM(f.paid_amount), 2) AS total_paid_amount,
    ROUND(AVG(f.paid_amount), 2) AS avg_paid_amount,
    ROUND(100.0 * SUM(f.denial_flag) / COUNT(*), 2) AS denial_rate_pct
FROM fact_claims f
JOIN dim_provider p ON f.provider_id = p.provider_id
GROUP BY p.provider_id, p.provider_name, p.specialty, p.network_status
ORDER BY total_paid_amount DESC
LIMIT 20;

-- 4. High Utilization Members
SELECT
    m.member_id,
    m.age,
    m.state,
    m.plan_type,
    m.risk_score,
    COUNT(*) AS claims_count,
    ROUND(SUM(f.paid_amount), 2) AS total_paid_amount
FROM fact_claims f
JOIN dim_member m ON f.member_id = m.member_id
GROUP BY m.member_id, m.age, m.state, m.plan_type, m.risk_score
HAVING COUNT(*) >= 5
ORDER BY total_paid_amount DESC
LIMIT 25;

-- 5. Denial Reasons
SELECT
    d.denial_reason,
    COUNT(*) AS denial_count
FROM raw_denials d
GROUP BY d.denial_reason
ORDER BY denial_count DESC;

-- 6. Provider Denial Comparison
SELECT
    p.provider_name,
    p.specialty,
    COUNT(*) AS total_claims,
    SUM(f.denial_flag) AS denied_claims,
    ROUND(100.0 * SUM(f.denial_flag) / COUNT(*), 2) AS denial_rate_pct
FROM fact_claims f
JOIN dim_provider p ON f.provider_id = p.provider_id
GROUP BY p.provider_name, p.specialty
HAVING COUNT(*) > 25
ORDER BY denial_rate_pct DESC
LIMIT 20;

-- 7. Duplicate Claim Indicator
SELECT
    member_id,
    provider_id,
    procedure_code,
    date_key,
    COUNT(*) AS duplicate_count,
    ROUND(SUM(claim_amount), 2) AS duplicate_claim_amount
FROM fact_claims
GROUP BY member_id, provider_id, procedure_code, date_key
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC, duplicate_claim_amount DESC;

-- 8. Fraud Risk Claims
SELECT
    f.claim_id,
    f.member_id,
    p.provider_name,
    f.claim_amount,
    f.paid_amount,
    f.paid_ratio,
    f.fraud_risk_score,
    f.claim_status
FROM fact_claims f
JOIN dim_provider p ON f.provider_id = p.provider_id
WHERE f.fraud_risk_score >= 0.75
ORDER BY f.fraud_risk_score DESC, f.claim_amount DESC
LIMIT 50;

-- 9. State-Level Cost Analysis
SELECT
    m.state,
    COUNT(*) AS total_claims,
    ROUND(SUM(f.paid_amount), 2) AS total_paid_amount,
    ROUND(AVG(f.paid_amount), 2) AS avg_paid_amount
FROM fact_claims f
JOIN dim_member m ON f.member_id = m.member_id
GROUP BY m.state
ORDER BY total_paid_amount DESC;
