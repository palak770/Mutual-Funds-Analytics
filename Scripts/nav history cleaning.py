import pandas as pd
from pathlib import Path

RAW_PATH = Path("data/raw")
PROCESSED_PATH = Path("data/processed")

PROCESSED_PATH.mkdir(exist_ok=True)

# --------------------------
# Load Data
# --------------------------

df = pd.read_csv(
    RAW_PATH / "02_nav_history.csv"
)

# --------------------------
# Date Conversion
# --------------------------

df["date"] = pd.to_datetime(
    df["date"],
    errors="coerce"
)

# --------------------------
# Remove Invalid NAV
# --------------------------

df = df[df["nav"] > 0]

# --------------------------
# Sort
# --------------------------

df = df.sort_values(
    ["amfi_code", "date"]
)

# --------------------------
# Remove Duplicates
# --------------------------

before = len(df)

df = df.drop_duplicates()

after = len(df)

print(
    f"Duplicates Removed: {before-after}"
)

# --------------------------
# Forward Fill Missing NAV
# --------------------------

cleaned = []

for code, group in df.groupby("amfi_code"):

    group = group.set_index("date")

    full_dates = pd.date_range(
        start=group.index.min(),
        end=group.index.max(),
        freq="D"
    )

    group = group.reindex(full_dates)

    group["amfi_code"] = code

    group["nav"] = group["nav"].ffill()

    group = group.reset_index()

    group.rename(
        columns={"index": "date"},
        inplace=True
    )

    cleaned.append(group)

nav_df = pd.concat(cleaned)

# --------------------------
# Save
# --------------------------

nav_df.to_csv(
    PROCESSED_PATH /
    "nav_history_clean.csv",
    index=False
)

print("\nSaved Successfully")
print(nav_df.shape)