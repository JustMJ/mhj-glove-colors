# Marvin Harrison Jr. Glove Colors and Receiving Performance

This repository holds the data for an informal test of a single hypothesis: that Marvin Harrison Jr. is red-green color blind, and that this might show up as a difference in receiving performance depending on the color of the gloves he wore in a given game. The dataset pairs a per-game receiving log (college at Ohio State, 2021 to 2023, and NFL, 2024 onward) with a glove color coded from dated game photographs.

## Files

| File | Description |
|---|---|
| `data/mhj_game_log.csv` | The original game log: 76 games with context variables and receiving statistics. |
| `data/mhj_game_log_with_gloves.csv` | The same 76 games with six glove columns appended. Glove color is coded for 64 games; 12 are `unknown`. |

## Columns in the original game log

| Column | Meaning |
|---|---|
| `game_num` | Sequential game index (1 to 76). |
| `date` | Game date (YYYY-MM-DD). |
| `season` | Season year. |
| `level` | `College` or `NFL`. |
| `team` | Team he played for in that game. |
| `opponent` | Opposing team. |
| `location` | `H` home, `A` away, `N` neutral site. |
| `roof` | `Open` or `Dome`. |
| `time_window` | Kickoff window: `Day`, `Twilight`, `Night`, or `Intl_AM` (international morning game). |
| `weather_code` | Ordinal weather code (0 = dome; higher values indicate less favorable conditions). |
| `weather_desc` | Short text description of the weather. |
| `qb_id` | Starting quarterback identifier. |
| `health_role` | `WR1` (healthy, primary receiver), `Res` (reserve role), or `Inj_Lim` (limited by injury). |
| `tgt` | Targets (`NA` where not recorded; most NFL games are `NA`). |
| `rec` | Receptions. |
| `yds` | Receiving yards. |
| `td` | Receiving touchdowns. |
| `catch_rate` | Receptions divided by targets. |
| `y_per_rec` | Yards per reception. |
| `y_per_tgt` | Yards per target. |

## Glove columns (merged file only)

| Column | Meaning |
|---|---|
| `glove_color` | `white`, `black`, `red`, or `unknown`. |
| `glove_confidence` | `high`, `medium`, `low`, or `none` (when no usable photo was found). |
| `glove_source` | Photo agency and image ID (Alamy or Imagn) used for the coding. |
| `glove_source_url` | Link to the source photo. |
| `glove_note` | Coder's note on the photo or the reason a game is unknown. |
| `glove_dark` | `1` for dark gloves (black or red), `0` for white, `NA` if unknown. |

## Coding summary

Of the 76 games, 64 have a coded glove color (48 high confidence, 13 medium, 3 low). Counts are 31 white, 25 black, and 8 red. Most of the 12 unknown games are 2021 games in which he played a reserve role and had few or no catches.

## Known limitations

Glove color does not simply follow uniform color, so it cannot be inferred from the home or away jersey. Targets are missing for most NFL games, which means catch rate by glove color can currently be computed only for the college games. Each game was coded from a single photograph, so a mid-game glove change would not be captured.
