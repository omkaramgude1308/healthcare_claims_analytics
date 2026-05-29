from pathlib import Path
import os
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
load_dotenv(ROOT / ".env")

def get_engine():
    user = os.getenv("DB_USER", "postgres")
    password = os.getenv("DB_PASSWORD", "")
    host = os.getenv("DB_HOST", "localhost")
    port = os.getenv("DB_PORT", "5432")
    db = os.getenv("DB_NAME", "healthcare_claims")
    return create_engine(f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}")

def main():
    engine = get_engine()
    load_order = {
        "members.csv": "raw_members",
        "providers.csv": "raw_providers",
        "hospitals.csv": "raw_hospitals",
        "diagnosis.csv": "raw_diagnosis",
        "procedures.csv": "raw_procedures",
        "claims.csv": "raw_claims",
        "denials.csv": "raw_denials",
    }
    for csv_file, table_name in load_order.items():
        df = pd.read_csv(PROCESSED / csv_file)
        df.to_sql(table_name, engine, if_exists="append", index=False)
        print(f"Loaded {len(df):,} rows into {table_name}")

if __name__ == "__main__":
    main()
