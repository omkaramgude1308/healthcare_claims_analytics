from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
PROCESSED.mkdir(parents=True, exist_ok=True)

def clean_claims(df: pd.DataFrame) -> pd.DataFrame:
    date_cols = ["service_date", "submitted_date", "processed_date"]
    for col in date_cols:
        df[col] = pd.to_datetime(df[col], errors="coerce").dt.date
    money_cols = ["claim_amount", "paid_amount"]
    for col in money_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0).round(2)
    df["processing_days"] = pd.to_numeric(df["processing_days"], errors="coerce").fillna(0).astype(int)
    df["paid_ratio"] = df.apply(lambda r: round(r["paid_amount"] / r["claim_amount"], 4) if r["claim_amount"] else 0, axis=1)
    df["denial_flag"] = (df["claim_status"] == "Denied").astype(int)
    df["fraud_risk_score"] = pd.to_numeric(df["fraud_risk_score"], errors="coerce").fillna(0).clip(0, 1)
    return df.drop_duplicates(subset=["claim_id"])

def main():
    for filename in ["members.csv", "providers.csv", "hospitals.csv", "diagnosis.csv", "procedures.csv", "denials.csv"]:
        df = pd.read_csv(RAW / filename)
        df.to_csv(PROCESSED / filename, index=False)
        print(f"Copied {filename}: {len(df):,} rows")

    claims = pd.read_csv(RAW / "claims.csv")
    claims = clean_claims(claims)
    claims.to_csv(PROCESSED / "claims.csv", index=False)
    print(f"Processed claims.csv: {len(claims):,} rows")

    date_dim = pd.DataFrame({"date_key": pd.to_datetime(claims["service_date"]).dropna().sort_values().unique()})
    date_dim["year"] = date_dim["date_key"].dt.year
    date_dim["quarter"] = date_dim["date_key"].dt.quarter
    date_dim["month"] = date_dim["date_key"].dt.month
    date_dim["month_name"] = date_dim["date_key"].dt.month_name()
    date_dim["day_of_week"] = date_dim["date_key"].dt.dayofweek
    date_dim.to_csv(PROCESSED / "dim_date.csv", index=False)
    print(f"Created dim_date.csv: {len(date_dim):,} rows")

if __name__ == "__main__":
    main()
