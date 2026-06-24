import os
import pandas as pd
import numpy as np

# Ensure the output directory exists
os.makedirs("data/processed", exist_ok=True)

print("Starting Day 2 Data Cleaning Process...")
print("=" * 50)

# ==========================================
# 1. CLEANING NAV HISTORY
# ==========================================
if os.path.exists("data/raw/02_nav_history.csv"):
    print("Processing: 02_nav_history.csv...")
    nav_df = pd.read_csv("data/raw/02_nav_history.csv")
    nav_df.columns = nav_df.columns.str.strip()

    code_col = next((col for col in nav_df.columns if 'code' in col.lower() or 'amfi' in col.lower()), None)
    date_col = next((col for col in nav_df.columns if 'date' in col.lower()), None)

    if code_col and date_col:
        nav_df[date_col] = pd.to_datetime(nav_df[date_col], errors='coerce')
        nav_df = nav_df.sort_values(by=[code_col, date_col]).reset_index(drop=True)
        nav_df = nav_df.drop_duplicates(subset=[code_col, date_col])
        
        if 'nav' in nav_df.columns:
            nav_df['nav'] = nav_df.groupby(code_col)['nav'].ffill()
            nav_df = nav_df[nav_df['nav'] > 0]
        elif 'NAV' in nav_df.columns:
            nav_df['NAV'] = nav_df.groupby(code_col)['NAV'].ffill()
            nav_df = nav_df[nav_df['NAV'] > 0]

        nav_df = nav_df.rename(columns={code_col: 'scheme_code', date_col: 'date'})
        if 'NAV' in nav_df.columns:
            nav_df = nav_df.rename(columns={'NAV': 'nav'})
        
        nav_df.to_csv("data/processed/cleaned_nav_history.csv", index=False)
        print(f" Cleaned NAV History saved. Rows: {len(nav_df)}")
    else:
        print(" Error: Could not automatically map code or date columns from headers.")
else:
    print(" 02_nav_history.csv not found in data/raw/")


# ==========================================
# 2. DYNAMIC TRANSACTIONS CLEANING
# ==========================================
raw_files = os.listdir("data/raw")
tx_file = next((f for f in raw_files if 'transaction' in f.lower()), None)

if tx_file:
    print(f"\nProcessing transaction file dynamically found: {tx_file}...")
    tx_df = pd.read_csv(f"data/raw/{tx_file}")
    tx_df.columns = tx_df.columns.str.strip()

    # Standardise transaction_type values
    if 'transaction_type' in tx_df.columns:
        tx_df['transaction_type'] = tx_df['transaction_type'].astype(str).str.strip().str.upper()
        tx_df['transaction_type'] = tx_df['transaction_type'].replace({
            'SIP': 'SIP', 'LUMP_SUM': 'Lumpsum', 'LUMP': 'Lumpsum', 
            'PURCHASE': 'Lumpsum', 'WITHDRAWAL': 'Redemption', 'REDEMPTION': 'Redemption'
        })

    # Validate amount > 0
    if 'amount' in tx_df.columns:
        tx_df['amount'] = pd.to_numeric(tx_df['amount'], errors='coerce')
        tx_df = tx_df[tx_df['amount'] > 0]

    # Fix date formats
    tx_date_col = next((col for col in tx_df.columns if 'date' in col.lower()), None)
    if tx_date_col:
        tx_df[tx_date_col] = pd.to_datetime(tx_df[tx_date_col], errors='coerce')
        tx_df = tx_df.rename(columns={tx_date_col: 'date'})

    tx_code_col = next((col for col in tx_df.columns if 'code' in col.lower() or 'amfi' in col.lower()), None)
    if tx_code_col:
        tx_df = tx_df.rename(columns={tx_code_col: 'scheme_code'})

    tx_df.to_csv("data/processed/cleaned_investor_transactions.csv", index=False)
    print(f" Cleaned Investor Transactions saved. Rows: {len(tx_df)}")
else:
    print("\n No transaction file containing 'transaction' found in data/raw/")


# ==========================================
# 3. CLEANING SCHEME PERFORMANCE
# ==========================================
if os.path.exists("data/raw/07_scheme_performance.csv"):
    print("\nProcessing: 07_scheme_performance.csv...")
    perf_df = pd.read_csv("data/raw/07_scheme_performance.csv")
    perf_df.columns = perf_df.columns.str.strip()

    return_cols = [col for col in perf_df.columns if 'return' in col.lower() or 'cagr' in col.lower()]
    for col in return_cols:
        perf_df[col] = pd.to_numeric(perf_df[col], errors='coerce')

    if 'expense_ratio' in perf_df.columns:
        perf_df['expense_ratio'] = pd.to_numeric(perf_df['expense_ratio'], errors='coerce')
        perf_df['expense_ratio_anomaly'] = np.where((perf_df['expense_ratio'] < 0.001) | (perf_df['expense_ratio'] > 0.025), 1, 0)

    perf_code_col = next((col for col in perf_df.columns if 'code' in col.lower() or 'amfi' in col.lower()), None)
    if perf_code_col:
        perf_df = perf_df.rename(columns={perf_code_col[0]: 'scheme_code'})

    perf_df.to_csv("data/processed/cleaned_scheme_performance.csv", index=False)
    print(f" Cleaned Scheme Performance saved. Rows: {len(perf_df)}")
else:
    print(" 07_scheme_performance.csv not found in data/raw/")

print("\n" + "=" * 50)
print("Data cleaning execution sequence finished successfully!")