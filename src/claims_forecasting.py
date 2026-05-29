from pathlib import Path
import pandas as pd
from statsmodels.tsa.holtwinters import ExponentialSmoothing

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"

def main():
    claims = pd.read_csv(PROCESSED / "claims.csv", parse_dates=["service_date"])
    monthly = claims.set_index("service_date").resample("MS")["paid_amount"].sum().reset_index()
    monthly = monthly.rename(columns={"service_date": "month", "paid_amount": "actual_paid_amount"})
    series = monthly.set_index("month")["actual_paid_amount"]

    model = ExponentialSmoothing(series, trend="add", seasonal="add", seasonal_periods=12).fit()
    forecast = model.forecast(6).reset_index()
    forecast.columns = ["month", "forecast_paid_amount"]
    monthly.to_csv(PROCESSED / "monthly_paid_amount.csv", index=False)
    forecast.to_csv(PROCESSED / "claims_cost_forecast.csv", index=False)
    print("Wrote monthly_paid_amount.csv and claims_cost_forecast.csv")
    print(forecast)

if __name__ == "__main__":
    main()
