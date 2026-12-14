import sys, pandas as pd, numpy as np, matplotlib, matplotlib.ticker
matplotlib.use("Agg"); import matplotlib.pyplot as plt
src, out = sys.argv[1], sys.argv[2]
d = pd.read_csv(src, na_values=["NA"]); d = d[d.glove_color != "unknown"]
BLUE, ORANGE, TXT, TXT2, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": GRID,
  "axes.labelcolor": TXT2, "xtick.color": TXT2, "ytick.color": TXT2, "axes.spines.top": False, "axes.spines.right": False})
order = ["white", "black", "red"]
rng = np.random.default_rng(1)
fig, axes = plt.subplots(1, 2, figsize=(10, 4.6), sharey=True)
for ax, lvl in zip(axes, ["College", "NFL"]):
    g = d[d.level == lvl]
    for i, c in enumerate(order):
        y = g[g.glove_color == c].yds.values
        if len(y) == 0: continue
        x = i + rng.uniform(-0.12, 0.12, len(y))
        ax.scatter(x, y, s=42, color=BLUE, alpha=0.75, edgecolor="white", linewidth=1.5, zorder=3)
        m = y.mean()
        ax.plot([i - 0.28, i + 0.28], [m, m], color=TXT, lw=2, zorder=4)
        ax.text(i + 0.32, m, f"{m:.0f}", va="center", color=TXT, fontsize=10)
    ax.set_xticks(range(3)); ax.set_xticklabels([f"{c.title()}\n(n = {(g.glove_color==c).sum()})" for c in order])
    ax.set_title(lvl, color=TXT, loc="left", fontsize=12, fontweight="bold")
    ax.yaxis.grid(True, color=GRID, lw=1); ax.set_axisbelow(True); ax.tick_params(length=0)
    ax.set_xlim(-0.5, 2.7)
axes[0].set_ylabel("Receiving yards in the game")
fig.suptitle("Receiving yards per game by glove color, college vs. NFL", x=0.06, ha="left", color=TXT, fontsize=13, fontweight="bold")
fig.text(0.06, 0.005, "Each dot is one game; the black line and number mark the mean. Games with unknown glove color (12 of 76) are excluded.", color=TXT2, fontsize=9)
fig.tight_layout(rect=(0, 0.04, 1, 0.97)); fig.savefig(f"{out}/fig1_yards_by_glove.png", dpi=180, facecolor="white")

ct = d.groupby(["glove_color", "level"]).size().unstack(fill_value=0).loc[order]
fig, ax = plt.subplots(figsize=(8, 3.8))
yb = np.arange(3); h = 0.36
for j, (lvl, col) in enumerate([("College", BLUE), ("NFL", ORANGE)]):
    vals = ct[lvl].values; ys = yb - h/2 - 0.01 + j*(h + 0.02)
    ax.barh(ys, vals, height=h, color=col, label=lvl)
    for yy, v in zip(ys, vals): ax.text(v + 0.3, yy, str(v), va="center", color=TXT, fontsize=10)
ax.set_yticks(yb); ax.set_yticklabels([c.title() for c in order]); ax.invert_yaxis()
ax.set_xlabel("Number of games"); ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.legend(frameon=False, loc="lower right"); ax.xaxis.set_major_locator(matplotlib.ticker.MultipleLocator(5))
ax.set_title("Glove color depends heavily on level of play", color=TXT, loc="left", fontsize=13, fontweight="bold")
fig.tight_layout(); fig.savefig(f"{out}/fig2_glove_by_level.png", dpi=180, facecolor="white")

# Figure 3: NFL drop rate (drops per target) by glove color
n = d[(d.level == "NFL") & d.drops.notna()]
agg = n.groupby("glove_color").agg(drops=("drops", "sum"), tgt=("tgt", "sum")).reindex(order)
rate = agg.drops / agg.tgt * 100
fig, ax = plt.subplots(figsize=(8, 3.4))
ax.barh(range(3), rate.values, height=0.55, color=BLUE)
for i, (r_, dr, t) in enumerate(zip(rate.values, agg.drops.values, agg.tgt.values)):
    ax.text(r_ + 0.15, i, f"{r_:.1f}%  ({int(dr)} drops on {int(t)} targets)", va="center", color=TXT, fontsize=10)
ax.set_yticks(range(3)); ax.set_yticklabels([c.title() for c in order]); ax.invert_yaxis()
ax.set_xlim(0, 10); ax.set_xlabel("Drops per 100 targets"); ax.xaxis.grid(True, color=GRID); ax.set_axisbelow(True); ax.tick_params(length=0)
ax.set_title("NFL drop rate by glove color (PFR charting)", color=TXT, loc="left", fontsize=13, fontweight="bold")
fig.text(0.01, 0.01, "NFL regular-season games, 2024 to 2026. College drops are not publicly charted.", color=TXT2, fontsize=9)
fig.tight_layout(rect=(0, 0.05, 1, 1)); fig.savefig(f"{out}/fig3_nfl_drop_rate.png", dpi=180, facecolor="white")
