FIN 614 Portfolio Optimizer

Mean-variance optimizer used for our FIN 614 Global Asset Allocation Report (December 2026).

Group: Brooke Sutherland, Sahil Patel, Anthony Bergren-Salinas, Piyawat Eakthanyawong, Matthew Steinborn

What it does

For each level of risk aversion α, the script finds the portfolio weights that maximize mean-variance utility:

U = E[R] − ½ × α × σ²

subject to:

weights sum to 1 (fully invested, no risk-free asset)
no short selling
a minimum and maximum weight for each asset (caps by market size)

By default it solves for α = 2 (aggressive), 4 (moderate) and 8 (conservative).

Files
File	Description
Optimizer.py	The optimizer script
inputs_1yr.xlsx	1-year inputs (tactical: Black-Litterman with momentum and macro views)
inputs_3yr.xlsx	3-year inputs (Black-Litterman with momentum views)
inputs_5yr.xlsx	5-year inputs (strategic, no tactical overlay)
Input format

Each input file is an Excel workbook with two sheets:

Assets: columns Asset, Expected Return, Min Weight, Max Weight (decimals, e.g. 0.0966 = 9.66%)
Covariance: annualized covariance matrix, with asset names across the first row and down the first column

Expected returns and the covariance matrix were estimated in Excel (World CAPM for equities, a yield-based model for bonds, and Black-Litterman for the tactical views). See Appendix A of the report for details.

How to run
Install the required packages:
pip install numpy pandas scipy openpyxl
Run the script:
python Optimizer.py
When prompted, enter the input file name (e.g. inputs_1yr.xlsx) and press Enter to use the default risk-aversion levels (2, 4, 8).

The script prints each portfolio's expected return, volatility and weights, and saves them to <input file>_weights.xlsx.

Results
Horizon	α = 2	α = 4	α = 8
1 year	10.38% / 15.44%	8.48% / 10.44%	6.95% / 7.16%
3 years	10.04% / 15.16%	8.11% / 9.50%	6.77% / 6.18%
5 years	9.60% / 14.70%	7.68% / 8.63%	6.70% / 6.09%

Expected return / volatility. These match Table 1 of the report.

Full version

We also built a web version of the optimizer with an efficient frontier, tangency portfolio and Excel export: https://portfolio-optimizer-lilac.vercel.app
