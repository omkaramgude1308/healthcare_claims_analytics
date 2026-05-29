from pathlib import Path
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

def main():
    claims = pd.read_csv(PROCESSED / "claims.csv")
    features = claims[["claim_amount", "paid_amount", "processing_days", "paid_ratio"]].copy()
    features = features.fillna(0)
    scaled = StandardScaler().fit_transform(features)

    model = IsolationForest(n_estimators=100, contamination=0.03, random_state=42)
    claims["anomaly_flag"] = model.fit_predict(scaled)
    claims["model_fraud_risk"] = (model.decision_function(scaled) * -1)
    claims["model_fraud_risk"] = (claims["model_fraud_risk"] - claims["model_fraud_risk"].min()) / (claims["model_fraud_risk"].max() - claims["model_fraud_risk"].min())
    claims["risk_category"] = pd.cut(
        claims["model_fraud_risk"],
        bins=[-0.01, 0.35, 0.70, 1.0],
        labels=["Low", "Medium", "High"]
    )
    output = claims.sort_values("model_fraud_risk", ascending=False)
    output.to_csv(PROCESSED / "fraud_scored_claims.csv", index=False)
    print("Wrote fraud_scored_claims.csv")
    print(output[["claim_id", "claim_amount", "paid_amount", "paid_ratio", "model_fraud_risk", "risk_category"]].head(10))

if __name__ == "__main__":
    main()
