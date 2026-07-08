import pandas as pd
import sys

def recommend_top_3_funds(risk_input, filepath='../data/processed/cleaned_scheme_performance.csv'):
    try:
        scheme_perf = pd.read_csv(filepath)
    except FileNotFoundError:
        # Fallback path if run from a different relative location
        scheme_perf = pd.read_csv('data/processed/cleaned_scheme_performance.csv')

    clean_input = risk_input.strip().title()
    matched_funds = scheme_perf[scheme_perf['risk_grade'].str.title() == clean_input]

    if matched_funds.empty:
        print(f"No funds found matching risk profile: {risk_input}")
        return

    top_3 = matched_funds.sort_values(by='sharpe_ratio', ascending=False).head(3)

    print(f"\n=== TOP 3 FUND RECOMMENDATIONS FOR: {clean_input.upper()} RISK ===")
    display_cols = ['scheme_name', 'risk_grade', 'sharpe_ratio']
    print(top_3[display_cols].to_string(index=False))

if __name__ == "__main__":
    # Allows running via cmd line: python recommender.py High
    user_risk = sys.argv[1] if len(sys.argv) > 1 else 'Moderate'
    recommend_top_3_funds(user_risk)
