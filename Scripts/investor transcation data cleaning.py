import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

PROCESSED_PATH.mkdir(exist_ok=True)

df = pd.read_csv(
    RAW_PATH / "08_investor_transactions.csv"
)

# -------------------------
# Date Conversion
# -------------------------

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

# -------------------------
# Amount Validation
# -------------------------

df = df[df["amount_inr"] > 0]

# -------------------------
# Standardize Transaction Types
# -------------------------

df["transaction_type"] = (
    df["transaction_type"]
    .str.strip()
    .str.title()
)

# -------------------------
# KYC Validation
# -------------------------

valid_kyc = [
    "Verified",
    "Pending",
    "Rejected"
]

invalid_kyc = df[
    ~df["kyc_status"].isin(valid_kyc)
]

print("\nInvalid KYC Records:")
print(len(invalid_kyc))

# -------------------------
# Remove Duplicates
# -------------------------

before = len(df)

df = df.drop_duplicates()

after = len(df)

print(f"Duplicates Removed: {before-after}")

# -------------------------
# Save Cleaned File
# -------------------------

df.to_csv(
    PROCESSED_PATH /
    "investor_transactions_clean.csv",
    index=False
)

print("\nSaved Successfully")
print(df.shape)