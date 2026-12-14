# Does Glove Color Track Marvin Harrison Jr.'s Receiving Output?

This project began with a speculative question about Marvin Harrison Jr., the former Ohio State and Arizona Cardinals wide receiver now with the Houston Texans (per the game log): is he red-green color blind? Color vision cannot be observed from the stands, but one behavior that can be observed is the color of the gloves a receiver wears. If color perception played some role in how he tracks the ball or his own hands, his receiving output might differ systematically by glove color, and red gloves would be the natural place to look. This repository assembles a game-by-game dataset to test that idea and reports what a first pass at the data shows.

The short answer is that it does not. Raw averages make red gloves look like a good-luck charm, but that pattern disappears once the analysis accounts for the fact that most of his red-glove games came in college, where his production was much higher across the board.

## Data and method

The starting point is a 76-game receiving log covering his college career at Ohio State (2021 to 2023, 38 games) and his NFL career with Arizona and Houston (2024 to 2026, 38 games). Each game carries context variables (home or away, dome or open stadium, kickoff window, weather, starting quarterback, and his health or depth-chart role) alongside receptions, yards, touchdowns, and targets where available.

Glove color was then coded for each game from dated, captioned game photographs in the Alamy and Imagn sports photo archives. Each coded game records the photo used, a link to it, and a confidence rating reflecting how clearly the gloves were visible. Of the 76 games, 64 could be coded (48 with high confidence, 13 medium, 3 low): 31 games in white gloves, 25 in black, and 8 in red. The 12 uncoded games are mostly from 2021, when he was a reserve with few or no catches and rarely appeared in photographs.

## Findings

The first complication is that glove color is closely tied to level of play. White and red gloves dominate his college games, whereas black gloves account for most of his NFL games. This matters because his per-game output was considerably higher in college, so any comparison of glove colors that pools the two levels is partly a comparison of college against the NFL.

![Games by glove color and level](figures/fig2_glove_by_level.png)

Looking within each level, the differences between glove colors are modest and inconsistent in direction. In college, he averaged 81 yards in white gloves, 86 in black, and 106 in red. In the NFL, the figures were 46, 54, and 28, though the red NFL estimate rests on only two games. Red gloves look best in college and worst in the NFL, which is the opposite of what a stable glove effect would produce.

![Receiving yards per game by glove color](figures/fig1_yards_by_glove.png)

To put a single number on this, I fit an ordinary least squares regression predicting yards per game from glove color while holding level of play and health role constant. In plain terms, the model asks how much yardage changes with glove color when we compare games at the same level and with him in the same role. Compared with white gloves, black gloves were associated with about 2 additional yards per game (95% confidence interval from 24 fewer to 29 more) and red gloves with about 1 additional yard (from 34 fewer to 35 more). Both intervals are wide and centered near zero, meaning the data are consistent with no glove effect at all. By contrast, playing in the NFL was associated with about 48 fewer yards per game, and a reserve role with about 72 fewer, both clearly distinguishable from zero. A parallel model for receptions tells the same story.

## Limitations

Several features of the data limit what can be concluded. The most basic is that performance data cannot diagnose color vision, so even a strong glove effect would have been only indirect evidence; a null result here says that glove color does not predict his production, not that his color vision is typical. The sample is also small, particularly for red gloves (8 games), so modest effects would be hard to detect. Targets are missing for most NFL games, which prevents a catch-rate comparison at that level, and catch rate is arguably the outcome most relevant to visual tracking. Finally, each game was coded from a single photograph, so a mid-game glove change would be missed, and glove color does not follow uniform color, which means it could not be inferred for games without a usable photo.

## Repository contents

| Path | Contents |
|---|---|
| `data/mhj_game_log.csv` | The original 76-game log. |
| `data/mhj_game_log_with_gloves.csv` | The same log with six glove-coding columns added. |
| `analysis/stats.py` | Descriptive table and the two regressions reported above. |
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
| `tgt` | Targets (`NA` where not recorded, which includes most NFL games). |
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

Photographs are linked, not reproduced, and remain the property of their respective agencies. Statistics were compiled for this project and may contain errors; corrections are welcome.
