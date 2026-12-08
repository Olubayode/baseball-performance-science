# Baseball Performance Science & Player Development Platform

**Understand the Movement. Develop the Athlete.**  
Ebenezer Olubayode · Sports biomechanics and player development

A coach sees a pitcher lean farther toward the glove side late in the season. A performance scientist sees fastball velocity improve on some game days. This project gives each observation a testable question: **where in the delivery did the movement change, and which measurements tracked faster fastballs?**

[Open the interactive explorer](https://olubayode.github.io/baseball-performance-science/) · [Original notebook code](analysis/original-methods.ipynb) · [Python benchmark runner](analysis/run_study.py) · [Video walkthrough](#video-walkthrough)

## Who can use it?

| Reader | Decision the analysis supports |
|---|---|
| Pitching coach | Select a delivery phase and pitches to revisit on synchronized video. Check whether a mechanical change accompanies the intended ball-flight outcome. |
| Strength and conditioning coach | Decide which jump measures deserve repeat testing alongside game-day speed. |
| Performance scientist or analyst | Inspect the event definitions, measurement units, inclusion rules, effective sample sizes and models. Reproduce the analysis with authorized inputs. |
| Athlete or parent | Discuss what changed relative to the athlete’s own history and what the next assessment can clarify. The professional samples supply case examples rather than youth targets. |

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

## Scenario 2 · Which measurements tracked faster fastballs?

The workflow keeps two-seam and four-seam fastballs, averages numeric pitch measurements by game date and pairs those means with jump tests on the exact calendar date. It retains 510 fastballs over 48 game dates. Of 42 jump-test dates, 16 matched a game. The mechanics models use game dates; the jump correlations use dates complete for the five jump measures. Twelve repeated within-date pitch identifiers are retained under the original method. Check their provenance before changing that rule.

![Correlations between five CMJ measures and daily fastball speed on matched dates](docs/figures/cmj-velocity.png)

Peak pelvis rotation speed had the largest absolute correlation among candidate mechanics (r = 0.281). The exploratory OLS model uses the three largest absolute mechanics correlations. A second model uses hip speed, trunk speed and lead-knee velocity. Both use HC3 standard errors; their in-sample R² values were 0.088 and 0.081. Feature selection and fitting on the same dates limit predictive interpretation.

Force at zero velocity had r = 0.476 with fastball speed on matched dates, compared with −0.109 for jump height. The notebook groups jump height using its 33rd and 66th percentiles. Mean fastball speed in the Down, Flat and Up bands was 96.50, 96.82 and 96.03 mph. Those groups describe test levels. They do not track three consecutive stages of a season. A force-to-hip-rotation pathway remains a question for subsequent testing.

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

## Explore the project

Open docs/index.html in a browser. Select either scenario, change the measurement and expand the data table. All charts work offline. docs/aggregates.json contains the same rounded summary data embedded in the HTML.

## Data contract and intended use

For a start comparison, bring one row per motion-capture frame with athlete and session identity, pitch ID, frame order, foot-contact and release events, time relative to maximum hand velocity and the channels of interest. For season analysis, bring one row per pitch with game date, pitch type, ball speed and unit, plus any discrete mechanics. Pair it with one protocol-defined jump summary per athlete and test date. Match athlete IDs and verify units. Keep rows without a matching date visible in the data-quality review.

The prototype accepts CSV and XLSX. Current per-file limits are 128 MB, one million data rows, 16,384 columns and eight million populated cells per sheet. These limits apply together. Public demo visitors can explore the summaries. Role-based team and guardian accounts require additional deployment work.

## Modules

### Home

**Who is this for?** Coaches and analysts can start with a development question. Parents and athletes can start with the plain-language explanation of a result.

### Upload and Analyze

**Can we use our own data?** Import a CSV or XLSX table. Confirm the athlete, session, mapped columns, units and coordinate conventions. Check missing values and duplicates before interpreting results.

### Player Dashboard

**What was measured today?** Select the athlete, session, pitch type and available variable. Review the observations and graph together to spot missing readings or an unusual session.

### Athlete Profiles

**How can staff review an athlete’s testing history?** Open a player profile to review available sessions and choose a baseline for the next assessment.

### Team Dashboard

**How can staff review a roster?** Inspect imported team and athlete records, filter the active dataset and open compatible sessions for comparison. Compare like pitch types and testing protocols.

### Pitching Biomechanics Lab

**When do the hips and trunk reach peak rotational speed?** Use event-labelled frame data to align foot contact at 0% and release at 100%. Review mean movement curves and the release window specified by the research method.

### Block–Separation Analysis

**How do front-leg behavior and rotation timing vary across pitches?** Inspect lead-knee velocity near release alongside pelvis–trunk peak timing. Quadrants describe relative positions within the research framework. Youth performance standards would require separate validation.

### Compare Pitchers

**What changed between starts?** Choose a reference and comparison, confirm comparable measurements, and overlay the curves. Within-athlete comparisons describe development. Between-athlete differences need each player’s own baseline for context.

### Fastball Velocity

**Which game days were faster?** Use one row per pitch with date, type and measured velocity. The season analysis averages two-seam and four-seam fastballs by game date.

### Neuromuscular Performance

**What does the jump test capture?** Import dated jump summaries with compatible definitions. Available metrics include jump height, modified reactive strength index, relative power, concentric impulse and force at zero velocity. Raw force traces require a verified processing pipeline.

### CMJ–Velocity Analysis

**Do better jump-test days coincide with faster fastballs?** Pair the same athlete’s pitching and jump files on exact calendar dates. Inspect the number of matched days, correlations, jump-height bands and available mechanics models.

### Longitudinal Development

**Does a change persist?** Compare repeat assessments with compatible units, protocols and pitch mix. A first-to-last difference describes endpoints. More sessions are needed to judge the path between them.

### Coach’s Corner

**What should we do at the next bullpen?** Review a measurable change, match representative pitches to video and ball flight, then decide which cue or measurement to revisit.

### Parent’s Guide

**How do I explain this to a family?** Use the same athlete results in everyday language. Discuss what changed, what the coach is monitoring and how comparable future tests will help.

### Reports and Downloads

**Can we take the findings into a player meeting?** Select the session, available baseline, player-plan goal and audience. Print or save a PDF and export available results.

### Research and Evidence

**How was the method checked?** The private prototype was benchmarked against original Python results for the two starts and linked season analysis. Source identities, inclusion rules, date matches and calculation limits matter when applying it elsewhere.

### About the Researcher

**Who built it?** Ebenezer Olubayode developed the platform from his baseball biomechanics and neuromuscular performance research.

### Account and Data Management

**Where do player records go?** The analytical workspace is currently owner-private. Imported records live in its browser tab. Team accounts, durable records and guardian-specific access are production requirements. This public walkthrough uses aggregate results only.

## Methods and provenance

The two cases derive from Ebenezer Olubayode’s longitudinal pitching biomechanics and neuromuscular–velocity projects. The private application reproduces selected outputs from the original Python notebook with a browser implementation. Case 001 uses 0–100% phase alignment and the final 5% release window. Case 002 uses daily fastball means, exact-date matching, Pearson correlations and OLS mechanics models with HC3 standard errors. The public repository distributes aggregate examples and presentation code. Raw professional records and unpublished manuscripts remain private.

## Publish updates

The public explorer is served from the root of the gh-pages branch. Edit the source under docs/ on main, then publish its contents to gh-pages. Local analysis outputs and raw data belong outside the published tree.

## Verification

Switch between both scenarios and all seven metrics. Signed values should extend to the correct side of zero. Compare plotted values with the expandable table and docs/aggregates.json.
