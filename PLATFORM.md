# Player development platform guide

## Who can use it?

| Reader | Decision the analysis supports |
|---|---|
| Pitching coach | Select a delivery phase and pitches to revisit on synchronized video. Check whether a mechanical change accompanies the intended ball-flight outcome. |
| Strength and conditioning coach | Decide which jump measures deserve repeat testing alongside game-day speed. |
| Performance scientist or analyst | Inspect the event definitions, measurement units, inclusion rules, effective sample sizes and models. Reproduce the analysis with authorized inputs. |
| Athlete or parent | Discuss what changed relative to the athlete’s own history and what the next assessment can clarify. The professional samples supply case examples rather than youth targets. |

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

## Publish updates

The public explorer is served from the root of the gh-pages branch. Edit the source under docs/ on main, then publish its contents to gh-pages. Local analysis outputs and raw data belong outside the published tree.

## Verification

Switch between both scenarios and all seven metrics. Signed values should extend to the correct side of zero. Compare plotted values with the expandable table and docs/aggregates.json.
