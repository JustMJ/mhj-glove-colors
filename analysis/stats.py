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

# Drops and catch rate (NFL only; drops are charted by PFR for NFL games)
import statsmodels.api as sm
n = d[(d.level == "NFL") & d.drops.notna() & (d.tgt > 0)].copy()
print("\nNFL drops and targets by glove color")
print(n.groupby("glove_color").agg(games=("drops", "size"), drops=("drops", "sum"), tgt=("tgt", "sum"), rec=("rec", "sum")))
n["nodrop"] = n.tgt - n.drops; n["norec"] = n.tgt - n.rec
for f in ["drops + nodrop", "rec + norec"]:
    m = smf.glm(f + " ~ glove_dark + C(health_role)", n, family=sm.families.Binomial()).fit()
    print(f"\nBinomial GLM: {f.split(' +')[0]} per target (n = {int(m.nobs)} games)")
    print(m.summary().tables[1])
