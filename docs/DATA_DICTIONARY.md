# Data Dictionary

## members.csv / dim_member
| Field | Description |
|---|---|
| member_id | Unique member identifier |
| first_name | Synthetic first name |
| last_name | Synthetic last name |
| gender | Member gender |
| age | Member age |
| state | Member state |
| enrollment_date | Date member enrolled in plan |
| plan_type | Insurance plan type |
| risk_score | Numeric health risk score |

## providers.csv / dim_provider
| Field | Description |
|---|---|
| provider_id | Unique provider identifier |
| provider_name | Provider or clinic name |
| specialty | Medical specialty |
| state | Provider state |
| network_status | In-network or out-of-network |

## hospitals.csv / dim_hospital
| Field | Description |
|---|---|
| hospital_id | Unique hospital identifier |
| hospital_name | Hospital name |
| state | Hospital state |
| region | US region |

## diagnosis.csv / dim_diagnosis
| Field | Description |
|---|---|
| diagnosis_code | ICD-style diagnosis code |
| diagnosis_description | Diagnosis description |

## procedures.csv / dim_procedure
| Field | Description |
|---|---|
| procedure_code | Procedure code |
| procedure_description | Procedure description |
| procedure_category | Procedure category |

## claims.csv / fact_claims
| Field | Description |
|---|---|
| claim_id | Unique claim identifier |
| member_id | Member foreign key |
| provider_id | Provider foreign key |
| hospital_id | Hospital foreign key |
| service_date | Date of healthcare service |
| submitted_date | Date claim was submitted |
| processed_date | Date claim was processed |
| claim_amount | Original billed claim amount |
| paid_amount | Amount paid by insurance company |
| claim_status | Paid, Denied, Pending, Adjusted |
| diagnosis_code | Diagnosis foreign key |
| procedure_code | Procedure foreign key |
| processing_days | Days between submitted and processed dates |
| paid_ratio | Paid amount divided by claim amount |
| denial_flag | 1 if denied, else 0 |
| fraud_risk_score | Model/rule-based fraud risk score |

## denials.csv
| Field | Description |
|---|---|
| denial_id | Unique denial identifier |
| claim_id | Claim foreign key |
| denial_reason | Reason claim was denied |
| denial_date | Date of denial |
