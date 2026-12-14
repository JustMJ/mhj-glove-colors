"""Descriptive statistics and regression for glove color vs. receiving output.
Usage: python stats.py data/mhj_game_log_with_gloves.csv"""
import sys, pandas as pd, statsmodels.formula.api as smf
d = pd.read_csv(sys.argv[1], na_values=["NA"])
d = d[d.glove_color != "unknown"]
print(d.groupby(["level", "glove_color"]).agg(games=("yds", "size"), rec=("rec", "mean"), yds=("yds", "mean"), td=("td", "mean")).round(1))
for y in ["yds", "rec"]:
    m = smf.ols(f'{y} ~ C(glove_color, Treatment("white")) + level + C(health_role)', d).fit()
    print(f"\nOLS: {y}  (n = {int(m.nobs)}, R^2 = {m.rsquared:.2f})")
    print(m.summary().tables[1])
