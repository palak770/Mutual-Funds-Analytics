import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

PROCESSED_PATH.mkdir(exist_ok=True)

df = pd.read_csv(
    RAW_PATH / "07_scheme_performance.csv"
)

# -----------------------------
# Numeric Validation
# -----------------------------

numeric_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "expense_ratio_pct"
]

for col in numeric_cols:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# -----------------------------
# Missing Values Check
# -----------------------------

print("\nMissing Values:")
print(df[numeric_cols].isnull().sum())

# -----------------------------
# Expense Ratio Validation
# -----------------------------

invalid_expense = df[
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
]

print(
    f"\nInvalid Expense Ratios: {len(invalid_expense)}"
)

# -----------------------------
# Return Anomaly Detection
# -----------------------------

anomalies = df[
    (df["return_1yr_pct"] > 100) |
    (df["return_1yr_pct"] < -100)
]

print(
    f"\nReturn Anomalies: {len(anomalies)}"
)

# -----------------------------
# Remove Duplicates
# -----------------------------

before = len(df)

df = df.drop_duplicates()

after = len(df)

print(
    f"\nDuplicates Removed: {before-after}"
)

# -----------------------------
# Save Cleaned File
# -----------------------------

df.to_csv(
    PROCESSED_PATH /
    "scheme_performance_clean.csv",
    index=False
)

print("\nSaved Successfully")
print(df.shape)