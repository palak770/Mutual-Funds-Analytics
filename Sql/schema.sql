CREATE TABLE dim_fund (
fund_id INTEGER PRIMARY KEY AUTOINCREMENT,
amfi_code INTEGER UNIQUE,
fund_house TEXT,
scheme_name TEXT,
category TEXT,
sub_category TEXT,
plan TEXT,
launch_date TEXT,
benchmark TEXT,
expense_ratio_pct REAL,
exit_load_pct REAL,
min_sip_amount REAL,
min_lumpsum_amount REAL,
fund_manager TEXT,
risk_category TEXT,
sebi_category_code TEXT
);

CREATE TABLE fact_nav (
nav_id INTEGER PRIMARY KEY AUTOINCREMENT,
amfi_code INTEGER,
date DATE,
nav REAL,
FOREIGN KEY(amfi_code)
REFERENCES dim_fund(amfi_code)
);

CREATE TABLE fact_transactions (
transaction_id INTEGER PRIMARY KEY AUTOINCREMENT,
investor_id TEXT,
transaction_date DATE,
amfi_code INTEGER,
transaction_type TEXT,
amount_inr REAL,
state TEXT,
city TEXT,
city_tier TEXT,
age_group TEXT,
gender TEXT,
annual_income_lakh REAL,
payment_mode TEXT,
kyc_status TEXT,
FOREIGN KEY(amfi_code)
REFERENCES dim_fund(amfi_code)
);

CREATE TABLE fact_performance (
performance_id INTEGER PRIMARY KEY AUTOINCREMENT,
amfi_code INTEGER,
return_1yr_pct REAL,
return_3yr_pct REAL,
return_5yr_pct REAL,
benchmark_3yr_pct REAL,
alpha REAL,
beta REAL,
sharpe_ratio REAL,
sortino_ratio REAL,
std_dev_ann_pct REAL,
max_drawdown_pct REAL,
aum_crore REAL,
expense_ratio_pct REAL,
morningstar_rating INTEGER,
risk_grade TEXT,
FOREIGN KEY(amfi_code)
REFERENCES dim_fund(amfi_code)
);
