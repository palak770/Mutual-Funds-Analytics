from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).resolve().parent.parent

db_path = BASE_DIR / "data" / "db" / "bluestock_mf.db"

engine = create_engine(f"sqlite:///{db_path}")

# Load CSV files
fund_master = pd.read_csv(
    BASE_DIR / "data" / "raw" / "01_fund_master.csv"
)

nav_history = pd.read_csv(
    BASE_DIR / "data" / "processed" / "nav_history_clean.csv"
)

transactions = pd.read_csv(
    BASE_DIR / "data" / "processed" / "investor_transactions_clean.csv"
)

performance = pd.read_csv(
    BASE_DIR / "data" / "processed" / "scheme_performance_clean.csv"
)

# Write to SQLite
fund_master.to_sql(
    "dim_fund",
    engine,
    if_exists="replace",
    index=False
)

nav_history.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

transactions.to_sql(
    "fact_transactions",
    engine,
    if_exists="replace",
    index=False
)

performance.to_sql(
    "fact_performance",
    engine,
    if_exists="replace",
    index=False
)

print("Database Created Successfully")