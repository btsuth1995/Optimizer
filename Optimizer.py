# Basic mean-variance portfolio optimizer
# Maximizes U = E[R] - (alpha / 2) * variance for each risk-aversion level alpha.
# Long-only, fully invested (weights sum to 1, no risk-free asset), with min/max caps.
#
# Input: an Excel file with two sheets
#   "Assets"     columns: Asset | Expected Return | Min Weight | Max Weight   (decimals, e.g. 0.0966)
#   "Covariance" annualized covariance matrix, asset names across the first row and down the first column
# Output: weights printed to the screen and saved to an Excel file

import numpy as np
import pandas as pd
from scipy.optimize import minimize

# 1. Ask for the inputs
file = input("Input Excel file (e.g. inputs_1yr.xlsx): ").strip()
alpha_text = input("Risk-aversion levels, comma-separated [2,4,8]: ").strip() or "2,4,8"
alphas = [float(a) for a in alpha_text.split(",")]

# 2. Read the inputs
assets = pd.read_excel(file, sheet_name="Assets")
cov = pd.read_excel(file, sheet_name="Covariance", index_col=0)

names = assets["Asset"].tolist()
mu = assets["Expected Return"].to_numpy()
lo = assets["Min Weight"].to_numpy()
hi = assets["Max Weight"].to_numpy()
Sigma = cov.loc[names, names].to_numpy()

# 3. Solve for each alpha
def optimize(alpha):
    n = len(mu)
    neg_utility = lambda w: -(w @ mu - 0.5 * alpha * w @ Sigma @ w)
    gradient = lambda w: -(mu - alpha * Sigma @ w)
    result = minimize(neg_utility, np.full(n, 1 / n), jac=gradient, method="SLSQP",
                      bounds=list(zip(lo, hi)),
                      constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}],
                      options={"ftol": 1e-12, "maxiter": 1000})
    w = result.x
    return w, w @ mu, np.sqrt(w @ Sigma @ w)

weights, summary = {}, {}
for alpha in alphas:
    w, er, vol = optimize(alpha)
    label = f"alpha = {alpha:g}"
    weights[label] = w
    summary[label] = [er, vol]

# 4. Show and save the results
weights = pd.DataFrame(weights, index=names)
summary = pd.DataFrame(summary, index=["Expected Return", "Volatility"])
print("\nPortfolio summary:\n", summary.round(4))
print("\nWeights:\n", weights.round(4))

out = file.replace(".xlsx", "_weights.xlsx")
with pd.ExcelWriter(out) as writer:
    summary.to_excel(writer, sheet_name="Summary")
    weights.to_excel(writer, sheet_name="Weights")
print(f"\nSaved to {out}")