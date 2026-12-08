# Baseball Performance Science & Player Development Platform

**Understand the Movement. Develop the Athlete.**

Explore pitching mechanics, monitor performance, and follow player development across testing sessions.

[Open the project platform (owner access)](https://baseball-performance-science-ebenezer.blondmoon15.chatgpt.site/) · [Explore the public research figures](https://olubayode.github.io/baseball-performance-science/#original-figures)

## Research foundation

*Longitudinal Assessment of Biomechanical Sequencing, Fastball Performance, and Injury-Risk Indicators in Professional Baseball Pitchers*

**Ebenezer Olubayode** · Applied baseball biomechanics and player development

**Related study:** *Biomechanical and Neuromuscular Correlates of In-Season Fastball Velocity Gains in Professional Pitchers.*

## Research overview

What changes in a delivery when a pitcher works on fastball quality? And when fastballs are faster on some game days, which measurements on the mound and in the jump lab track that difference? I examined these questions at two time scales.

| Research question | Study design | Principal finding |
|---|---|---|
| Where did the delivery change between starts? | Compare 20 early-start pitches with 26 late-start pitches on a common foot-contact-to-release scale. | In the final 5% of the delivery, average glove-side lean increased by 3.41° and lead-knee velocity became 51.25°/s more negative. |
| Which characteristics accompanied faster fastballs? | Compare daily means across 48 game dates, then link 16 same-day jump tests to mean fastball speed. | Peak pelvis rotation speed had the largest absolute mechanics correlation with velocity (*r* = 0.281). Among jump measures, force at zero velocity tracked speed most closely (*r* = 0.476). |

The first result identifies a specific release pattern a coach can review on video. The second identifies a physical measurement worth following at subsequent assessments. Neither comparison directly measures arm loading or explains the cause of a velocity gain.

[Explore the study figures and data](https://olubayode.github.io/baseball-performance-science/) · [Read the analysis notebook](analysis/original-methods.ipynb) · [Run the Python workflow](#run-the-analyses) · [Platform guide](PLATFORM.md)

## Data and unit of analysis

| Input file in the Python workflow | One row represents | Fields used in these examples |
|---|---|---|
| `pitcher001_start1.csv`, `pitcher001_start2.csv` | One motion-capture frame of one pitch | `pitch_id`, `index`, `event`, `time_from_max_hand`, `pelvis_rot_vel`, `torso_rot_glob_vel`, `glove_knee_vel`, `torso_side` |
| `pitcher002_velo_biomech.csv` | One pitch | `game_date`, `pitch_type`, `velo`, plus discrete measures including `pelvis_rot_vel_max`, `torso_rot_glob_vel_max` and `glove_knee_vel_pmhv` |
| `pitcher002_cmj_data.csv` | One jump-test summary on a test date | `date`, `Jump_Height_Imp_Mom`, `RSI_modified`, `Relative_Power`, `Concentric_Impulse`, `Force_at_Zero_Velocity` |

The benchmark runner expects these filenames, original column names and month/day/two-digit-year date strings. In the private app, staff can map compatible headers, identify the athlete and session, and confirm units and signs. In this study, speed is in mph, trunk lean is in degrees and angular velocity is in degrees per second. A more negative trunk angle means more glove-side lean. For imported jump summaries, confirm the provider’s metric definition and units before comparing tests.

## Scenario 1 · What changed between starts?

Within each pitch, the notebook sorts frames, uses `max_stride` as a foot-contact proxy and `max_dom_hand_velo` as a release proxy. It falls back to the earliest frame or the frame closest to zero in `time_from_max_hand` when the corresponding marker is missing. If endpoints are reversed or coincide, it uses the first and last frames. Windows shorter than five frames are excluded. A fallback changes the anatomical certainty of alignment; inspect event coverage when interpreting an unfamiliar export.

The retained window maps to 0–100% by frame position. At each rounded integer phase the notebook calculates the mean and its pointwise interval (mean ± 1.96 standard errors). It extracts each pitch’s pelvis and trunk peaks and averages lead-knee velocity and trunk side bend over rounded bins 95–100. Session contrasts use the difference in pitch means. The notebook standardizes a difference by the square root of the average of the two sample variances.

![Trunk side bend and lead-knee velocity across two starts, with the final five percent highlighted](docs/figures/delivery.png)

| Result | Start 1 | Start 2 |
|---|---:|---:|
| Pitches / retained frames | 20 / 1,019 | 26 / 1,269 |
| Mean phase of peak trunk speed | 36.95% | 33.04% |
| Mean trunk side bend near release | −16.15° | −19.56° |
| Mean lead-knee velocity near release | −130.41°/s | −181.66°/s |
| Block–Separation counts, Q1 / Q2 / Q3 / Q4 | 6 / 3 / 7 / 4 | 6 / 5 / 11 / 4 |

**How to read the figure.** Follow the two curves into the gold release window. The later start combines 3.41° more glove-side lean with a more negative lead-knee velocity. Under the study convention, the latter is consistent with a softer front-leg block. Review both on video and check the corresponding ball speed, movement and location. Joint loading and injury probability were not measured.

**How to read Block–Separation.** The x-axis standardizes lead-knee velocity within the start. The y-axis standardizes pelvis peak phase minus trunk peak phase. Q3 (negative x, nonnegative y) contained 35% of pitches in Start 1 and 42% in Start 2. These coordinates describe a pitch’s standing within its session. They do not measure hip–shoulder separation angle.

### Block–Separation maps by start

Each point is one pitch. Rightward means a higher lead-knee velocity near release relative to that start. Upward means a higher standardized pelvis-minus-trunk peak-phase score. The zero lines mark the session means.

| Start 1 · 20 pitches | Start 2 · 26 pitches |
|---|---|
| ![Start 1 Block–Separation scatterplot](docs/figures/original/cell-73-0.png) | ![Start 2 Block–Separation scatterplot](docs/figures/original/cell-73-1.png) |

[View all original figures, including the phase overlays, data-quality heatmaps and velocity-model plots](https://olubayode.github.io/baseball-performance-science/#original-figures).

## Scenario 2 · Which measurements tracked faster fastballs?

The workflow keeps two-seam and four-seam fastballs, averages numeric pitch measurements by game date and pairs those means with jump tests on the exact calendar date. It retains 510 fastballs over 48 game dates. Of 42 jump-test dates, 16 matched a game. The mechanics models use game dates; the jump correlations use dates complete for the five jump measures. Twelve repeated within-date pitch identifiers are retained under the original method. Check their provenance before changing that rule.

![Correlations between five CMJ measures and daily fastball speed on matched dates](docs/figures/cmj-velocity.png)

Peak pelvis rotation speed had the largest absolute correlation among candidate mechanics (r = 0.281). The exploratory OLS model uses the three largest absolute mechanics correlations. A second model uses hip speed, trunk speed and lead-knee velocity. Both use HC3 standard errors; their in-sample R² values were 0.088 and 0.081. Feature selection and fitting on the same dates limit predictive interpretation.

Force at zero velocity had r = 0.476 with fastball speed on matched dates, compared with −0.109 for jump height. The notebook groups jump height using its 33rd and 66th percentiles. Mean fastball speed in the Down, Flat and Up bands was 96.50, 96.82 and 96.03 mph. Those groups describe test levels. They do not track three consecutive stages of a season. A force-to-hip-rotation pathway remains a question for subsequent testing.

## Interpretation and limits

The start comparison describes two outings. Differences in pitch mix, intent and capture conditions can affect their comparison. The season models explained about 8–9% of observed daily speed variation. Only 16 dates contributed to the jump correlations, so the estimates can be sensitive to individual testing days. A useful follow-up is to repeat the same jump protocol and compare subsequent readings with pitch-matched radar and video.

## Run the analyses

Use Python 3 with the four authorized CSVs in `private-data/`. From the repository root:

```bash
python -m pip install -r requirements.txt
python analysis/run_study.py private-data outputs
python analysis/plot_results.py private-data outputs docs/figures
```

The runner writes local `outputs/study.json` with input hashes, counts, daily results, correlations, band means and model coefficients. Keep daily results private. The two published figures show aggregate measurements. The complete four-file replay matched the private prototype’s stored Python benchmark.

For the cell-by-cell exploratory analysis, install `analysis/notebook-requirements.txt` and run a local copy of `analysis/original-methods.ipynb` beside the four input files. This edition preserves the original nonempty Python cells, clears execution outputs and removes notebook metadata and narrative cells. The standalone runner and figure script were executed for this release. The notebook requires Jupyter and its additional dependencies.

## Video walkthrough

The interactive page reserves a [walkthrough section](https://olubayode.github.io/baseball-performance-science/#walkthrough). Add your recording at `docs/media/walkthrough.mp4` on main and publish it as `media/walkthrough.mp4` on gh-pages. The player appears once the file loads. Suggested sequence: inspect a dataset, compare two starts, read the release window, open the CMJ–velocity results and export a coach report. A recording has not yet been supplied.

## Public research materials

The repository includes the analytical code, aggregate results, figures and interactive case explorer. Reproducing the full workflow requires authorized access to the four source CSVs. A separate [platform guide](PLATFORM.md) describes how coaches, scientists and families can use the analytical application.
