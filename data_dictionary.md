# Data Dictionary - Bluestock Mutual Fund Analytics Platform

### 1. dim_fund (Dimension Table)
* `scheme_code` (TEXT, Primary Key): Unique AMFI identifier code for each mutual fund choice.
* `scheme_name` (TEXT): Official name of the mutual fund scheme option.
* `fund_house` (TEXT): Asset Management Company (AMC) managing the fund asset group.
* `category` (TEXT): Asset class division (e.g., Equity, Debt).
* `sub_category` (TEXT): Specific investment mandate.
* `risk_grade` (TEXT): Risk rating characterization.

### 2. dim_date (Dimension Table)
* `date` (TEXT, Primary Key): Calendar baseline timestamp formatted as YYYY-MM-DD.
* `year` / `quarter` / `month` / `day` (INTEGER): Granular temporal breakdown attributes.
* `day_of_week` (TEXT): Day label string (e.g., Monday, Tuesday).

### 3. fact_nav (Fact Table)
* `scheme_code` (TEXT, Foreign Key): Cross-references `dim_fund`.
* `date` (TEXT, Foreign Key): Cross-references `dim_date`.
* `nav` (REAL): Net Asset Value price logged for the given tracking session.

### 4. fact_transactions (Fact Table)
* `scheme_code` (TEXT, Foreign Key): Links to target fund registry.
* `date` (TEXT, Foreign Key): Trading operational timestamp.
* `transaction_type` (TEXT): Standardized categorizations (SIP, Lumpsum, Redemption).
* `amount` (REAL): Transacted value volume metric.
* `state` (TEXT): Demographics source state classification.
* `kyc_status` (TEXT): Compliance verification standing.

### 5. fact_performance (Fact Table)
* `scheme_code` (TEXT, Foreign Key): Links to fund registry.
* `return_1y` / `return_3y` / `return_5y` (REAL): Standardized historical time-series return metrics.
* `expense_ratio` (REAL): Internal structural management operational fees percentage.