import pandas as pd
from pathlib import Path

funds = pd.read_csv(
    "data/raw/01_fund_master.csv"
)

print(funds.head())
print(funds.columns.tolist())