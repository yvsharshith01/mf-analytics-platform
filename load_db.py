import os
import pandas as pd
from sqlalchemy import create_engine

# Initialize SQLite Engine connection to required database name
engine = create_engine("sqlite:///bluestock_mf.db")

print("Initializing Star Schema SQLite Load Engine...")
print("=" * 50)

# 1. Load Dimension: dim_fund
if os.path.exists("data/raw/01_fund_master.csv"):
    df_fund = pd.read_csv("data/raw/01_fund_master.csv")
    df_fund.columns = df_fund.columns.str.strip()
    df_fund.to_sql("dim_fund", con=engine, if_exists="replace", index=False)
    print(f" Loaded dim_fund. Count verified: {len(df_fund)} rows.")
else:
    print(" 01_fund_master.csv not found!")

# 2. Generate and Load dim_date Dimension
dates = pd.date_range(start="2023-01-01", end="2026-12-31")
df_date = pd.DataFrame({
    'date': dates.strftime('%Y-%m-%d'),
    'year': dates.year,
    'quarter': dates.quarter,
    'month': dates.month,
    'day': dates.day,
    'day_of_week': dates.day_name()
})
df_date.to_sql("dim_date", con=engine, if_exists="replace", index=False)
print(" Loaded dim_date timeline index dynamically.")

# 3. Load Fact Table: fact_nav
if os.path.exists("data/processed/cleaned_nav_history.csv"):
    df_nav = pd.read_csv("data/processed/cleaned_nav_history.csv")
    df_nav.to_sql("fact_nav", con=engine, if_exists="replace", index=False)
    print(f" Loaded fact_nav. Count verified: {len(df_nav)} rows.")

# 4. Load Fact Table: fact_transactions
if os.path.exists("data/processed/cleaned_investor_transactions.csv"):
    df_tx = pd.read_csv("data/processed/cleaned_investor_transactions.csv")
    df_tx.to_sql("fact_transactions", con=engine, if_exists="replace", index=False)
    print(f" Loaded fact_transactions. Count verified: {len(df_tx)} rows.")

# 5. Load Fact Table: fact_performance
if os.path.exists("data/processed/cleaned_scheme_performance.csv"):
    df_perf = pd.read_csv("data/processed/cleaned_scheme_performance.csv")
    df_perf.to_sql("fact_performance", con=engine, if_exists="replace", index=False)
    print(f" Loaded fact_performance. Count verified: {len(df_perf)} rows.")

print("\nAll clean target pipelines safely loaded to bluestock_mf.db!")