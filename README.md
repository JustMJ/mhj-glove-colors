# Does Glove Color Track Marvin Harrison Jr.'s Receiving Output?

This project began with a speculative question about Marvin Harrison Jr., the former Ohio State and Arizona Cardinals wide receiver now with the Houston Texans: is he red-green color blind? Color vision cannot be observed from the stands, but one behavior that can be observed is the color of the gloves a receiver wears. If color perception played some role in how he tracks the ball or his own hands, his receiving output might differ systematically by glove color, and red gloves would be the natural place to look. This repository assembles a game-by-game dataset to test that idea and reports what a first pass at the data shows.

The short answer is that it does not. Raw averages make red gloves look like a good-luck charm, but that pattern disappears once the analysis accounts for the fact that most of his red-glove games came in college, where his production was much higher across the board. Per-game drop data for his NFL games, charted by Pro Football Reference, tell the same story: he dropped passes at nearly identical rates in white and dark gloves.

## Prior discussion

The idea is not original to this project. In December 2026 a social media video arguing that Harrison has undiagnosed red-green color blindness, and that he tracks the ball worse in dark gloves, circulated widely and drew coverage from several outlets (Flavius, 2026; Witte, 2026a), including support from former Chiefs receiver Gehrig Dieter (Witte, 2026b; Wisevoter Sports Desk, 2026). The statistical checks published so far have used NFL charting data and reported mixed results: a lower career drop rate in white gloves (6.0%) than in black or red (7.1%), a gap described as not significant, alongside slightly more yards per route run in dark gloves (Champagne, 2026; NFL Desk, 2026; Toole, 2026). The present analysis complements that work in two ways. It adds his college games, and it shows that comparisons pooling college and NFL games need to account for level of play, because glove color and level are strongly related. It also ties drops to the specific game in which each occurred, so that glove color is coded game by game from photographs rather than assumed. Drop rates here (drops per target) are defined differently from the per-route figures in that coverage, so the two sets of numbers are not directly comparable.

## Data and method

The starting point is a 76-game receiving log covering his college career at Ohio State (2021 to 2023, 38 games) and his NFL career with Arizona and Houston (2024 to 2026, 38 games). Each game carries context variables (home or away, dome or open stadium, kickoff window, weather, starting quarterback, and his health or depth-chart role) alongside receptions, yards, touchdowns, and targets where available.

For the 38 NFL games, I added per-game drops and filled in missing targets from the nflverse data project (nflverse, 2026), which republishes Pro Football Reference's advanced receiving data and the NFL's official play-by-play statistics. Pro Football Reference charts a drop as an incomplete pass that, in the charter's judgment, the receiver should have caught; drop rate is reported here as drops per target. As a check on the merge, receptions and yards from nflverse matched the original log in all 38 games. Targets agreed in 9 of the 10 NFL games where the log already had them; for the one disagreement (game 64, 10 targets in the log versus 12 in nflverse), the log value was kept. No comparable public source charts drops for college games, so drops cover the NFL only.

Glove color was then coded for each game from dated, captioned game photographs in the Alamy and Imagn sports photo archives. Each coded game records the photo used, a link to it, and a confidence rating reflecting how clearly the gloves were visible. Of the 76 games, 64 could be coded (48 with high confidence, 13 medium, 3 low): 31 games in white gloves, 25 in black, and 8 in red. The 12 uncoded games are mostly from 2021, when he was a reserve with few or no catches and rarely appeared in photographs.

## Findings

The first complication is that glove color is closely tied to level of play. White and red gloves dominate his college games, whereas black gloves account for most of his NFL games. This matters because his per-game output was considerably higher in college, so any comparison of glove colors that pools the two levels is partly a comparison of college against the NFL.

![Games by glove color and level](figures/fig2_glove_by_level.png)

Looking within each level, the differences between glove colors are modest and inconsistent in direction. In college, he averaged 81 yards in white gloves, 86 in black, and 106 in red. In the NFL, the figures were 46, 54, and 28, though the red NFL estimate rests on only two games. Red gloves look best in college and worst in the NFL, which is the opposite of what a stable glove effect would produce.

![Receiving yards per game by glove color](figures/fig1_yards_by_glove.png)

To put a single number on this, I fit an ordinary least squares regression predicting yards per game from glove color while holding level of play and health role constant. In plain terms, the model asks how much yardage changes with glove color when we compare games at the same level and with him in the same role. Compared with white gloves, black gloves were associated with about 2 additional yards per game (95% confidence interval from 24 fewer to 29 more) and red gloves with about 1 additional yard (from 34 fewer to 35 more). Both intervals are wide and centered near zero, meaning the data are consistent with no glove effect at all. By contrast, playing in the NFL was associated with about 48 fewer yards per game, and a reserve role with about 72 fewer, both clearly distinguishable from zero. A parallel model for receptions tells the same story.

Drops are the outcome closest to the original theory, since a receiver who loses the ball against his gloves should fail to secure catchable passes. Across his NFL games, he dropped 3 of 62 targets in white gloves (4.8%), 7 of 137 in black (5.1%), and none of 13 in red. Pooling black and red as dark gloves gives a drop rate of 4.7%, essentially the same as white. A logistic regression of drops per target on dark versus white gloves, holding his health role constant, yields an estimate almost exactly at zero (an odds ratio of 0.98, with a 95% confidence interval from 0.24 to 3.98), and the same model for catch rate is similarly flat (odds ratio 0.90, interval 0.49 to 1.65). With only 10 drops in total, however, these data could miss a moderate difference, so the fairest reading is that there is no evidence of a glove effect on drops rather than firm evidence that none exists.

![NFL drop rate by glove color](figures/fig3_nfl_drop_rate.png)

## Limitations

Several features of the data limit what can be concluded. The most basic is that performance data cannot diagnose color vision, so even a strong glove effect would have been only indirect evidence; a null result here says that glove color does not predict his production, not that his color vision is typical. The sample is also small, particularly for red gloves (8 games), so modest effects would be hard to detect. Drops are charted only for NFL games, the total number of drops is small (10), and drop charting involves judgment, so different charting services report different counts for the same games. Finally, each game was coded from a single photograph, so a mid-game glove change would be missed, and glove color does not follow uniform color, which means it could not be inferred for games without a usable photo.

## References

Apart from the nflverse data set, these are news and media sources rather than peer-reviewed research, cited to document the public discussion of the theory.

Champagne, R. (2026, December 13). *Marvin Harrison Jr.: What do the numbers say about his gloves?* DAZN. https://www.dazn.com/en-US/news/football/marvin-harrison-jr-texans-white-gloves-receptions-nfl/1q0tsfb5forvq18qi7x3jlnezl

Flavius, L. (2026, December 11). *Social media detective uncovers wild theory that Marvin Harrison Jr. has "undiagnosed color blindness," and the evidence is hard to dispute* [Video]. Total Pro Sports, via NewsBreak. https://www.newsbreak.com/total-pro-sports-313944020/5063383218116-social-media-detective-uncovers-wild-theory-that-marvin-harrison-jr-has-undiagnosed-color-blindness-and-the-evidence-is-hard-to-dispute-video

nflverse. (2026). *nflverse-data* [Data set]. GitHub. https://github.com/nflverse/nflverse-data (Pro Football Reference advanced receiving stats, release `pfr_advstats`, and weekly player stats, release `stats_player`; accessed December 14, 2026.)

NFL Desk. (2026, December 13). *The white glove theory: Marvin Harrison Jr. drops fewer passes in white, but gains more yards in dark colors.* Archysport. https://www.archysport.com/2026/12/the-white-glove-theory-marvin-harrison-jr-drops-fewer-passes-in-white-but-gains-more-yards-in-dark-colors/

Toole, C. (2026, December 11). *Viral theory linking Marvin Harrison Jr.'s struggles with colorblindness doesn't seem to be supported by the stats.* BroBible. https://brobible.com/sports/article/marvin-harrison-jr-gloves-colorblindness-theory-stats/

Wisevoter Sports Desk. (2026, December 10). *Former Chiefs receiver Gehrig Dieter backs white gloves theory for Marvin Harrison Jr.* Wisevoter. https://wisevoter.com/world/us/2026/12/10/gehrig-dieter-white-gloves-theory-marvin-harrison

Witte, C. (2026a, December 9). *NFL fans react to bizarre theory linking Marvin Harrison Jr.'s performance to possible color blindness.* Pro Football Network. https://www.profootballnetwork.com/nfl-fans-react-marvin-harrison-jr-possible-color-blindness-theory/ (Also syndicated on Yahoo Sports: https://sports.yahoo.com/nfl/articles/makes-lot-sense-insane-nfl-033118463.html)

Witte, C. (2026b, December 10). *Texans WR Marvin Harrison Jr. draws white gloves theory support from former Chiefs WR Gehrig Dieter.* Pro Football Network. https://www.profootballnetwork.com/sb-champ-buy-color-blindness-theory-marvin-harrison-jr/

## Repository contents

| Path | Contents |
|---|---|
| `data/mhj_game_log.csv` | The original 76-game log. |
| `data/mhj_game_log_with_gloves.csv` | The same log with six glove-coding columns, NFL drops, and NFL targets filled from nflverse. |
| `analysis/stats.py` | Descriptive tables, the yards and receptions regressions, and the drop and catch-rate models reported above. |
| `analysis/merge_drops.py` | Merges nflverse drops and targets into the glove file (expects the nflverse CSVs downloaded locally). |
| `analysis/figs.py` | Code that produces both figures. |
| `figures/` | The figures shown in this README. |

To reproduce the results, install `pandas`, `statsmodels`, and `matplotlib`, then run `python analysis/stats.py data/mhj_game_log_with_gloves.csv` and `python analysis/figs.py data/mhj_game_log_with_gloves.csv figures`.

## Variable dictionary

| Column | Meaning |
|---|---|
| `game_num` | Sequential game index (1 to 76). |
| `date` | Game date (YYYY-MM-DD). |
| `season` | Season year. |
| `level` | `College` or `NFL`. |
| `team` | His team in that game. |
| `opponent` | Opposing team. |
| `location` | `H` home, `A` away, `N` neutral site. |
| `roof` | `Open` or `Dome`. |
| `time_window` | Kickoff window: `Day`, `Twilight`, `Night`, or `Intl_AM` (international morning game). |
| `weather_code` | Ordinal weather rating from 0 (dome) to 4 (rain, snow, or high wind). |
| `weather_desc` | Short description of the weather. |
| `qb_id` | Starting quarterback. |
| `health_role` | `WR1` (healthy, primary receiver), `Res` (reserve role), or `Inj_Lim` (limited by injury). |
| `tgt` | Targets. In the merged file, NFL targets missing from the original log are filled from nflverse; college targets are `NA` where not recorded. |
| `rec` | Receptions. |
| `yds` | Receiving yards. |
| `td` | Receiving touchdowns. |
| `catch_rate` | Receptions divided by targets. |
| `y_per_rec` | Yards per reception. |
| `y_per_tgt` | Yards per target. |
| `glove_color` | `white`, `black`, `red`, or `unknown` (merged file only). |
| `glove_confidence` | `high`, `medium`, `low`, or `none` when no usable photo was found. |
| `glove_source` | Photo archive and image ID (Alamy or Imagn). |
| `glove_source_url` | Link to the source photograph. |
| `glove_note` | Coder's note on the photo, or why the game is unknown. |
| `glove_dark` | `1` for black or red gloves, `0` for white, `NA` if unknown. |
| `drops` | Dropped passes charted by Pro Football Reference (NFL games only; `NA` for college). |
| `drops_source` | Source of the drop count, with the PFR game ID. |
| `tgt_source` | Whether `tgt` came from the original log or from nflverse player stats. |

Photographs are linked, not reproduced, and remain the property of their respective agencies. Statistics were compiled for this project and may contain errors; corrections are welcome.
