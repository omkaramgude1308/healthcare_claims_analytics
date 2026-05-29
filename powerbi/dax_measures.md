# Power BI DAX Measures

```DAX
Total Claims = COUNTROWS(fact_claims)
```

```DAX
Total Claim Amount = SUM(fact_claims[claim_amount])
```

```DAX
Total Paid Amount = SUM(fact_claims[paid_amount])
```

```DAX
Average Claim Cost = AVERAGE(fact_claims[claim_amount])
```

```DAX
Average Paid Amount = AVERAGE(fact_claims[paid_amount])
```

```DAX
Denied Claims = CALCULATE(COUNTROWS(fact_claims), fact_claims[denial_flag] = 1)
```

```DAX
Denial Rate % = DIVIDE([Denied Claims], [Total Claims], 0)
```

```DAX
Paid Ratio = DIVIDE([Total Paid Amount], [Total Claim Amount], 0)
```

```DAX
Average Processing Days = AVERAGE(fact_claims[processing_days])
```

```DAX
High Fraud Risk Claims = CALCULATE(COUNTROWS(fact_claims), fact_claims[fraud_risk_score] >= 0.75)
```

```DAX
Fraud Risk Rate % = DIVIDE([High Fraud Risk Claims], [Total Claims], 0)
```

```DAX
Claims YoY Growth % =
VAR CurrentClaims = [Total Claims]
VAR PriorYearClaims = CALCULATE([Total Claims], SAMEPERIODLASTYEAR(dim_date[date_key]))
RETURN DIVIDE(CurrentClaims - PriorYearClaims, PriorYearClaims, 0)
```

```DAX
Provider Performance Score =
100 - ([Denial Rate %] * 50) - ([Fraud Risk Rate %] * 50)
```
```
