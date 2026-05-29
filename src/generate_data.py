from pathlib import Path
from datetime import datetime, timedelta
import random
import numpy as np
import pandas as pd
from faker import Faker

fake = Faker()
random.seed(42)
np.random.seed(42)

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

STATES = ["CA", "TX", "FL", "NY", "IL", "PA", "OH", "GA", "NC", "MI", "AZ", "WA", "MA", "TN", "MO"]
REGION_MAP = {
    "CA": "West", "AZ": "West", "WA": "West",
    "TX": "South", "FL": "South", "GA": "South", "NC": "South", "TN": "South",
    "NY": "Northeast", "PA": "Northeast", "MA": "Northeast",
    "IL": "Midwest", "OH": "Midwest", "MI": "Midwest", "MO": "Midwest"
}
SPECIALTIES = ["Primary Care", "Cardiology", "Orthopedics", "Emergency Medicine", "Dermatology", "Oncology", "Neurology", "Radiology", "Pediatrics", "Endocrinology"]
PLAN_TYPES = ["HMO", "PPO", "EPO", "Medicare Advantage", "High Deductible"]
CLAIM_STATUS = ["Paid", "Denied", "Pending", "Adjusted"]
DENIAL_REASONS = ["Missing Information", "Prior Authorization Required", "Coverage Terminated", "Duplicate Claim", "Medical Necessity", "Invalid Procedure Code", "Out of Network"]

DIAGNOSIS = [
    ("I10", "Essential hypertension"), ("E11", "Type 2 diabetes mellitus"),
    ("J45", "Asthma"), ("M54", "Back pain"), ("R07", "Chest pain"),
    ("C50", "Breast cancer"), ("N18", "Chronic kidney disease"),
    ("F41", "Anxiety disorder"), ("K21", "GERD"), ("G43", "Migraine")
]
PROCEDURES = [
    ("99213", "Office visit established patient", "Office Visit"),
    ("99214", "Office visit moderate complexity", "Office Visit"),
    ("93000", "Electrocardiogram", "Cardiology"),
    ("80053", "Comprehensive metabolic panel", "Lab"),
    ("73721", "MRI lower extremity", "Imaging"),
    ("71046", "Chest X-ray", "Imaging"),
    ("45378", "Colonoscopy", "Surgery"),
    ("97110", "Therapeutic exercises", "Therapy"),
    ("36415", "Blood draw", "Lab"),
    ("12001", "Simple wound repair", "Emergency")
]

def random_date(start: datetime, end: datetime) -> datetime:
    delta = end - start
    return start + timedelta(days=random.randint(0, delta.days))

def generate_members(n=1000):
    rows = []
    for i in range(1, n + 1):
        gender = random.choice(["Male", "Female"])
        rows.append({
            "member_id": f"M{i:07d}",
            "first_name": fake.first_name_male() if gender == "Male" else fake.first_name_female(),
            "last_name": fake.last_name(),
            "gender": gender,
            "age": random.randint(1, 90),
            "state": random.choice(STATES),
            "enrollment_date": random_date(datetime(2018, 1, 1), datetime(2025, 12, 31)).date(),
            "plan_type": random.choice(PLAN_TYPES),
            "risk_score": round(float(np.clip(np.random.gamma(2, 0.7), 0.1, 5.0)), 2)
        })
    return pd.DataFrame(rows)

def generate_providers(n=250):
    rows = []
    for i in range(1, n + 1):
        rows.append({
            "provider_id": f"P{i:06d}",
            "provider_name": fake.company() + " Health",
            "specialty": random.choice(SPECIALTIES),
            "state": random.choice(STATES),
            "network_status": random.choices(["In Network", "Out of Network"], weights=[0.82, 0.18])[0]
        })
    return pd.DataFrame(rows)

def generate_hospitals(n=75):
    rows = []
    for i in range(1, n + 1):
        state = random.choice(STATES)
        rows.append({
            "hospital_id": f"H{i:05d}",
            "hospital_name": fake.company() + " Medical Center",
            "state": state,
            "region": REGION_MAP[state]
        })
    return pd.DataFrame(rows)

def claim_amount_for_procedure(procedure_category):
    ranges = {
        "Office Visit": (90, 450), "Cardiology": (150, 1200), "Lab": (20, 350),
        "Imaging": (300, 3500), "Surgery": (1200, 15000), "Therapy": (80, 700), "Emergency": (500, 6000)
    }
    low, high = ranges.get(procedure_category, (100, 1000))
    return round(float(np.random.lognormal(np.log((low + high) / 3), 0.55)), 2)

def generate_claims(members, providers, hospitals, n=10000):
    rows = []
    proc_df = pd.DataFrame(PROCEDURES, columns=["procedure_code", "procedure_description", "procedure_category"])
    for i in range(1, n + 1):
        member = members.sample(1).iloc[0]
        provider = providers.sample(1).iloc[0]
        hospital = hospitals.sample(1).iloc[0]
        proc = proc_df.sample(1).iloc[0]
        diagnosis_code = random.choice(DIAGNOSIS)[0]
        service_date = random_date(datetime(2024, 1, 1), datetime(2025, 12, 31)).date()
        submitted_date = service_date + timedelta(days=random.randint(1, 18))
        processing_days = random.randint(1, 45)
        processed_date = submitted_date + timedelta(days=processing_days)
        status = random.choices(CLAIM_STATUS, weights=[0.76, 0.12, 0.05, 0.07])[0]
        claim_amount = claim_amount_for_procedure(proc["procedure_category"])
        if status == "Denied":
            paid_amount = 0.0
        elif status == "Pending":
            paid_amount = round(claim_amount * random.uniform(0.0, 0.2), 2)
        else:
            network_factor = 0.78 if provider["network_status"] == "In Network" else 0.55
            paid_amount = round(claim_amount * random.uniform(network_factor - 0.15, network_factor + 0.1), 2)
        paid_ratio = round(paid_amount / claim_amount if claim_amount else 0, 4)
        denial_flag = 1 if status == "Denied" else 0
        base_risk = 0
        base_risk += 0.25 if claim_amount > 5000 else 0
        base_risk += 0.2 if provider["network_status"] == "Out of Network" else 0
        base_risk += 0.15 if paid_ratio > 0.9 else 0
        base_risk += float(np.random.uniform(0, 0.35))
        rows.append({
            "claim_id": f"C{i:09d}",
            "member_id": member["member_id"],
            "provider_id": provider["provider_id"],
            "hospital_id": hospital["hospital_id"],
            "service_date": service_date,
            "submitted_date": submitted_date,
            "processed_date": processed_date,
            "claim_amount": claim_amount,
            "paid_amount": paid_amount,
            "claim_status": status,
            "diagnosis_code": diagnosis_code,
            "procedure_code": proc["procedure_code"],
            "processing_days": processing_days,
            "paid_ratio": paid_ratio,
            "denial_flag": denial_flag,
            "fraud_risk_score": round(min(base_risk, 1.0), 4)
        })
    claims = pd.DataFrame(rows)
    # Inject a small number of duplicate-like claims to support fraud analysis.
    dupes = claims.sample(max(20, n // 500), random_state=42).copy()
    dupes["claim_id"] = [f"C_DUP_{i:06d}" for i in range(len(dupes))]
    claims = pd.concat([claims, dupes], ignore_index=True)
    return claims

def generate_denials(claims):
    denied = claims[claims["claim_status"] == "Denied"].copy()
    rows = []
    for i, row in enumerate(denied.itertuples(index=False), start=1):
        rows.append({
            "denial_id": f"D{i:08d}",
            "claim_id": row.claim_id,
            "denial_reason": random.choice(DENIAL_REASONS),
            "denial_date": row.processed_date
        })
    return pd.DataFrame(rows)

def main():
    members = generate_members()
    providers = generate_providers()
    hospitals = generate_hospitals()
    diagnosis = pd.DataFrame(DIAGNOSIS, columns=["diagnosis_code", "diagnosis_description"])
    procedures = pd.DataFrame(PROCEDURES, columns=["procedure_code", "procedure_description", "procedure_category"])
    claims = generate_claims(members, providers, hospitals)
    denials = generate_denials(claims)

    tables = {
        "members.csv": members, "providers.csv": providers, "hospitals.csv": hospitals,
        "diagnosis.csv": diagnosis, "procedures.csv": procedures,
        "claims.csv": claims, "denials.csv": denials
    }
    for filename, df in tables.items():
        df.to_csv(RAW / filename, index=False)
        print(f"Wrote {RAW / filename}: {len(df):,} rows")

if __name__ == "__main__":
    main()
