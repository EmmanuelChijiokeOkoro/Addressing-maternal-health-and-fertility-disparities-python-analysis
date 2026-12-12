"""OLS regressions for the Abuja maternal health policy paper.

Question: does maternal care rise with household wealth while unmet need for
family planning stays flat? (NDHS 2023-24, national values by wealth quintile.)

Run from anywhere:  python src/regression_model.py
The summary is saved as report/abuja_regression_summary.txt.
"""
from pathlib import Path
import pandas as pd
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parent.parent
data = pd.read_csv(ROOT / "data" / "ndhs_wealth_quintile_2023_24.csv")
X = sm.add_constant(data["Quintile_Rank"])

out = []
for outcome in ["Skilled_Birth_Attendance", "Skilled_ANC", "Modern_CPR_Married", "Unmet_Need_Married"]:
    model = sm.OLS(data[outcome], X).fit(cov_type="HC3")
    print(model.summary())
    out.append(f"===== Outcome: {outcome} =====\n{model.summary()}\n")

(ROOT / "report" / "abuja_regression_summary.txt").write_text("\n".join(out))
print("Saved report/abuja_regression_summary.txt")
