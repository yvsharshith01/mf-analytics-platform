-- sql/queries.sql

-- 1. Top 5 funds by baseline returns (Using performance metrics)
SELECT scheme_code, return_3y FROM fact_performance ORDER BY return_3y DESC LIMIT 5;

-- 2. Average NAV grouped by scheme code
SELECT scheme_code, AVG(nav) as avg_daily_nav FROM fact_nav GROUP BY scheme_code;

-- 3. Total Transaction volume across investment options
SELECT transaction_type, SUM(amount) as total_volume FROM fact_transactions GROUP BY transaction_type;

-- 4. Geographical distribution of capital allocation (Transactions by State)
SELECT state, COUNT(*) as tx_count, SUM(amount) as gross_capital FROM fact_transactions GROUP BY state ORDER BY gross_capital DESC;

-- 5. Fund options operating under premium cost thresholds (expense_ratio < 1%)
SELECT scheme_code, expense_ratio FROM fact_performance WHERE expense_ratio < 0.01;

-- 6. High-volume investor profiles with verified KYC clearing state
SELECT kyc_status, COUNT(*) as profile_counts FROM fact_transactions GROUP BY kyc_status;

-- 7. Complete timeline logging of unique trading dates mapped per quarter
SELECT d.year, d.quarter, COUNT(t.id) as transactions_processed 
FROM fact_transactions t 
JOIN dim_date d ON t.date = d.date 
GROUP BY d.year, d.quarter;

-- 8. Deep-dive on structural variance of individual transaction values
SELECT MIN(amount) as min_trade, MAX(amount) as max_trade, AVG(amount) as avg_trade FROM fact_transactions;

-- 9. Correlating high risk schemes to their performance footprints
SELECT f.scheme_code, f.risk_grade, p.return_3y 
FROM dim_fund f 
JOIN fact_performance p ON f.scheme_code = p.scheme_code 
ORDER BY p.return_3y DESC;

-- 10. Flagging systemic exposure risk across different asset management houses
SELECT fund_house, COUNT(scheme_code) as offerings_managed FROM dim_fund GROUP BY fund_house;