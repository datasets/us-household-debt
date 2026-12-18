A record 5.7% of US car loan balances are 90 days or more late, the highest since the series began in 2003, and US household debt reached $19.1 trillion in the third quarter of 2026. What Americans owe on mortgages, cars, credit cards and student loans, every quarter since 2003, from the New York Fed's Household Debt and Credit Report.

Updated quarterly when the New York Fed publishes a new report (see Upkeep).

## What stands out

- **A record share of car loan balances is seriously late.** In the third quarter of 2026, 5.7% of auto loan balances were 90 days or more late, the highest since the series began in 2003 and up from 4.9% at the end of 2019.
- **Credit cards are close to their 2010 peak.** 12.9% of credit card balances were seriously late, against 8.4% at the end of 2019 and a peak of 13.7% in 2010.
- **Mortgages are not the problem this time.** Only 1.1% of mortgage balances are seriously late, against 8.9% in early 2010.
- **Student debt has grown nearly sevenfold**, from $240 billion in 2003 to $1.7 trillion, and has been bigger than credit card debt ($1.3 trillion) since 2010. Car loans overtook it in 2023 and now stand at $1.7 trillion.
- **Total debt** is $19.1 trillion, more than two and a half times the $7.2 trillion of 2003 and well above the $12.7 trillion peak before the 2008 crash. These are nominal dollars, not adjusted for inflation.

## Data

All three files have one row per quarter from 2003 Q1 (95 rows to 2026 Q3), with `quarter` (e.g. `2026-Q3`) and `date` (the first day of the quarter).

### data/debt-by-type.csv

Balances outstanding at the end of each quarter, in trillions of dollars: `mortgage`, `home_equity_revolving` (home equity lines of credit), `auto_loan`, `credit_card`, `student_loan`, `other` (retail cards and other consumer loans) and their `total`. From the workbook's "Page 3 Data" sheet.

### data/delinquency-90-plus-by-type.csv

The percent of each type's balance that is 90 or more days delinquent (including severely derogatory), same columns, with `all` for all household debt. From "Page 12 Data".

### data/debt-by-delinquency-status.csv

All household debt split by status, in percent of the balance: `current`, `days_30_late`, `days_60_late`, `days_90_late`, `days_120_plus_late` and `severely_derogatory` (repossession, charge-off or foreclosure). From "Page 11 Data".

Values are copied from the workbook, rounded to six decimal places to drop spreadsheet noise.

## Caveats

- **Student loan delinquency gap.** Federal student loan payments were paused from 2020, and missed payments were not reported to credit bureaus until 2025. The student loan delinquency rate fell below 1% from late 2022 to 2024, then jumped back to 8% to 11%. The low readings reflect the pause, not borrowers catching up.
- **Nominal dollars.** Balances are not adjusted for inflation or population.
- **A sample.** The figures are estimates from the New York Fed Consumer Credit Panel, a 5% random sample of US adults with an Equifax credit report; the New York Fed revises the history when it changes method.

## Source and licence

Source: Federal Reserve Bank of New York, Quarterly Report on Household Debt and Credit, 2026 Q3 (published November 2026), data workbook https://www.newyorkfed.org/medialibrary/interactives/householdcredit/data/xls/HHD_C_Report_2026Q3.xlsx, retrieved 18 December 2026. Underlying data: New York Fed Consumer Credit Panel / Equifax. Landing page: https://www.newyorkfed.org/microeconomics/hhdc. `archive/` holds the workbook as downloaded, the Terms of Use page and `sources.json` (URLs, sizes, sha256).

Terms: the New York Fed's Terms of Use (https://www.newyorkfed.org/privacy/termsofuse, last updated 9 June 2023) grant "a non-exclusive license, subject to the Terms, to use, copy, and distribute Content for your personal or business purposes", including to "Copy and distribute the Content in any format or media" and "Modify and create derivative works from the Content". Conditions: keep the source's notices, use the attribution "© [year] Federal Reserve Bank of New York. Content from the New York Fed subject to the Terms of Use at newyorkfed.org.", label modifications, pass the content on under the same terms, and do not imply endorsement.

The Terms' Use Restrictions for the Household Debt and Credit Report ask that the underlying data be credited as "New York Fed Consumer Credit Panel / Equifax."

© 2026 Federal Reserve Bank of New York. Content from the New York Fed subject to the Terms of Use at newyorkfed.org. Data: New York Fed Consumer Credit Panel / Equifax. This dataset reformats the workbook's tables (quarter labels, column names, rounding); the changes are ours, not the New York Fed's, and it does not endorse this copy.

## Upkeep

Living: a GitHub Actions workflow (`.github/workflows/update.yml`) runs on the 16th of each month, looks for the newest `HHD_C_Report_<year>Q<n>.xlsx` workbook, and rebuilds `data/`. When the data changed and passes the data gate it is committed to main, and an issue asks an agent to update the figures quoted here. The build stops if a sheet's headers change, a quarter is missing, or the parts stop adding up to the total. To refresh by hand, run `python3 scripts/fetch.py` and `python3 scripts/build.py` (needs `openpyxl`).
