import pandas as pd
import os

RAW_DIR = "data/raw"

csv_files = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

dataframes = {}

for filename in csv_files:
    filepath = os.path.join(RAW_DIR, filename)
    df = pd.read_csv(filepath)
    name = filename.replace(".csv", "")
    dataframes[name] = df
    print(f"\n{'='*50}")
    print(f"  {filename}")
    print(f"  Shape   : {df.shape}")
    print(f"  Dtypes  :\n{df.dtypes}")
    print(f"  Head    :\n{df.head(3)}")
    nulls = df.isnull().sum()
    if nulls.any():
        print(f"  NULLS   : {nulls[nulls > 0].to_dict()}")
    dups = df.duplicated().sum()
    if dups:
        print(f"  DUPES   : {dups} duplicate rows")

print("\nAll datasets loaded successfully.")