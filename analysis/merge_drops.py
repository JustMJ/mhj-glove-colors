"""Merge nflverse (PFR advanced) per-game drops and nflverse targets into the glove file.
Usage: python merge_drops.py <glove_csv> <nflverse_dir> <out_csv>"""
import sys, pandas as pd
src, ndir, out = sys.argv[1:4]
d = pd.read_csv(src, keep_default_na=False)
yrs = (2024, 2025, 2026)
r = pd.concat([pd.read_csv(f"{ndir}/rec_{y}.csv") for y in yrs])
r = r[r.pfr_player_id == "HarrMa09"][["season", "week", "opponent", "receiving_drop", "pfr_game_id"]]
p = pd.concat([pd.read_csv(f"{ndir}/ps_{y}.csv", low_memory=False) for y in yrs])
p = p[(p.player_display_name == "Marvin Harrison Jr.") & (p.season_type == "REG")][["season", "week", "targets", "receptions", "receiving_yards"]]
n = r.merge(p, on=["season", "week"], how="left").sort_values(["season", "week"])
nfl = d[d.level == "NFL"].copy()
nfl["season_i"] = nfl.season.astype(int)
nfl["ord"] = nfl.groupby("season_i").cumcount()
n["ord"] = n.groupby("season").cumcount()
m = nfl.merge(n, left_on=["season_i", "ord"], right_on=["season", "ord"], how="left", suffixes=("", "_nv"))
bad = m[(m.rec.astype(int) != m.receptions) | (m.yds.astype(int) != m.receiving_yards)]
print("NFL rows:", len(m), " stat mismatches:", len(bad))
if len(bad): print(bad[["game_num", "date", "opponent", "opponent_nv", "rec", "receptions", "yds", "receiving_yards"]].to_string())
for c in ["drops", "drops_source", "tgt_source"]: d[c] = "NA" if c == "drops" else ""
for _, row in m.iterrows():
    i = d.index[d.game_num == row.game_num][0]
    d.at[i, "drops"] = str(int(row.receiving_drop))
    d.at[i, "drops_source"] = f"PFR via nflverse ({row.pfr_game_id})"
    if d.at[i, "tgt"] in ("NA", ""):
        t = int(row.targets); d.at[i, "tgt"] = str(t); d.at[i, "tgt_source"] = "nflverse player stats"
        rec = int(d.at[i, "rec"]); yds = int(d.at[i, "yds"])
        d.at[i, "catch_rate"] = f"{rec/t:.3f}" if t else "NA"
        d.at[i, "y_per_tgt"] = f"{yds/t:.1f}" if t else "NA"
    else:
        d.at[i, "tgt_source"] = "original log"
d.loc[(d.level == "College") & (d.tgt != "NA"), "tgt_source"] = "original log"
d.to_csv(out, index=False)
