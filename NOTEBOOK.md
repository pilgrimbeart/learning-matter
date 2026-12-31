# Sheet notebook

## 2026-12-28 · Predictions before the first run

Use the graded light rule from [neuron2025](https://github.com/pilgrimbeart/neuron2025/tree/cc562f141bf6406542f180f9b9ce621aad473a73/experiments/propagation). An 81 × 81 square with open boundaries, gain 16, Gaussian σ 1.5 cells, q = 0.30. At each step each cell independently updates with probability 0.8. Each emitter has fresh uniform ±1% light noise. Use the same random draws in each condition. Explore seed 11 at 5 ms, then check seeds 23, 47 and 91 at 5 and 2.5 ms. Record 8 simulated seconds. Observers never feed measurements back.

1. Strike the line x = 4 once. Raise q to 0.38 inside a radius-15 disc centred at (40,40). Predict later first ignition at (60,40) than on the blank twin. Expect less delay at (60,10). Use time of first ignition, without interpreting a dent as focusing.
2. Strike x = 4 and x = 76 together and separately. Predict no second crossing at x = 20 or 60 after collision. Compare peak incident illumination in the central column against the larger of the two single-front peaks, per cell in rows 10–70. Measure whether cells at the meeting receive more light even when their own flame saturates. Peak over the whole run is an observer statistic. No cell stores it. A null result is useful.

The earlier [ring notebook](ring/NOTEBOOK.md) is archived separately.

## 2026-12-28 · Follow-up prediction after inspecting seed 11

Peak light was almost unchanged (ratio 1.0014). Once a broad band is glowing, a cell can be surrounded by light even in the one-front control. The threshold crossing may be more revealing. Without changing any cell dynamics, measure the light received on the very update that first ignites each cell. Compare the median over the same centre line with the stronger matched single-front value per cell. Prediction: the combined front will more often overshoot threshold. A larger median alone would not demonstrate reliable single-cell recognition. Check how it changes with step size.

## 2026-12-28 · Third prediction after the ignition test

Across the seven runs the ignition ratio ranges from 0.980 to 1.008. The ignition threshold itself selects similar values. Look a little later, using an event already present in the cell. On the first update that raises the flame through q, measure the incident light used for that update. By then two incoming fronts should illuminate a larger fraction of the neighbourhood than one. Predict a ratio above one in every trial. Compare to the stronger of the two singles at each site, and check the distributions separately. This is exploratory reuse of seeds. Confirm with new seeds 101 and 137. No new state or feedback.

## 2026-12-28 · Launch speed prediction

Change only the initial flame of the line at x = 4 from 0.12 to 0.24 or 0.36. All other cells have the same q = 0.30. Predict an earlier arrival, but less than 5% change in established speed on average. Measure median first arrival across y = 10…70 at x = 20, 44 and 68. Compare the head start at 20 and 68 and speed over 24-cell intervals. Match seed 11 at 5 ms, then 23, 47, 91 at both 5 and 2.5 ms. The apparatus supplies the stronger flame only once. This tests amplitude, not all possible ways of encoding speed.

## 2026-12-28 · Outcomes

[Reproduce](sheet/README.md) · [paired trials](sheet/measurements.csv) · [launch trials](sheet/launch.csv) · [animated comparisons](README.md)

All 11 matched sets (including the four new seed/step combinations) reached all 6,561 cells in every condition. The imposed disc delayed the centre 0.730–0.780 s and the flank 0 s. The two-front probes in columns 20 and 60 each ignited once. This counts events, without tracking wave identity.

Each ratio below is the median across 61 centre-line cells of the two-front signal divided by that same cell’s larger single-front signal. Intervals are ranges of trial medians, not confidence intervals. Cells in a trial are correlated.

| Observation | Range |
|---|---:|
| Peak flame | 1.000 |
| Peak incident light | 1.0008–1.0014 |
| Incident light at ignition | 0.979–1.014 |
| Incident light on the update crossing q | 1.619–1.679 |

For the last measurement, fresh seeds 101 and 137 gave 1.620–1.670. Within each trial the two-front fifth percentile exceeded the single-control 95th percentile, narrowly for seed 11. The two tails can overlap. Do not infer a general collision detector. q marks the midpoint of the emission ramp. The sample uses the incoming light **before** the update that carries flame through that midpoint. The display remembers the reading. The sheet does not.

For launch strengths 0.12, 0.24 and 0.36, respectively, mean speeds over x = 44–68 were 12.312, 12.344 and 12.344 cells/s. Comparing the extremes, the mean lead was 0.245 s at x = 20 and 0.255 s at x = 68. The largest paired change in late speed was 0.77%. These means pool seven seed/step pairs. A difference in arrival time alone is insufficient evidence of a different mode of propagation.

## 2026-12-28 · Oblique encounters, prediction and controls

Measure the angle between the two directions of travel, so 180° is head-on. At t = 0 strike two straight lines at perpendicular distance 28 from the centre of an 81 × 81 sheet. Their inward normals are symmetric around the downward vertical. Each line launches in both directions. Compare simultaneous strikes with each alone under the same draws. Use unchanged uniform dynamics. Test 60°, 90°, 120° and 180°. Expect a moving intersection with speed approximately v/cos(angle/2) for the oblique cases, where v is the speed of either single front. Expect less contrast at shallow angles. Count repeat ignitions near the intersection. Sample the centre column over rows 25–55, use the median ratio of incoming light at q against the stronger matched single, and fit arrival time versus row. Estimate v using the projection of each single-front arrival gradient onto its normal in the central square. Use seed 11 at 5 ms, then independent seeds 23 at 5 ms and 47 at 2.5 ms. Run for 6 s.

### Orientation control

The 90° fronts travel on diagonals whereas 180° travels along the lattice axes. Repeat 90° with one horizontal line and one vertical line, both 28 cells from centre. Compare readings and speed along the diagonal bisector with the original 90° case. Use the same three seeds/steps. Expect a similar relative enhancement if it comes from meeting geometry.

### Oblique results

![Live flame and sampled incident light at 90 and 180 degrees](sheet/meeting.gif)

The 90° meeting point swept down the sheet at 16.92 cells/s while each front advanced at 12.06 cells/s. The intersection of two straight fronts of speed v moves along the bisector at v/cos(θ/2). At 180° the ideal fronts meet along a line at once. All cells in the central square fired exactly once in all 12 paired trials. There was no second front through already fired cells within six seconds.

![Progressively stronger line of sampled light as collision angle grows](sheet/angle-light.gif)

| Angle | Mean single speed | Intersection speed | Mean of median light ratios |
|---|---:|---:|---:|
| 60° | 12.06 | 13.89 | 1.15 |
| 90° | 12.06 | 16.92 | 1.30 |
| 120° | 12.08 | 24.18 | 1.44 |
| 180° | 12.31 | simultaneous in ideal geometry | 1.74 |

The rotated 90° control gave 1.28–1.30. The dark lines are the imposed sources. Each one emits in both directions. The observer freezes local readings. These cells retain no mark. The monotone contrast is a population result for this geometry and does not establish that one cell can infer an angle from a single reading.

From sheet/ run `python3 angles.py`, `python3 angle_movie.py` and `python3 rotate.py > rotated.txt`. The two films show seed 11, 5 ms updates sampled every 80 ms. See [measurements](sheet/angles.csv) and [rotated results](sheet/rotated.txt) (seed, step, single and sweep speeds, ratio and maximum ignition count).

## 2026-12-28 · Can A and B make a lens? Predictions before running

Use the unchanged 81 × 81 flame and fuel kernel. A=(18,40), B=(62,40) in (x,y). Strike both four times, allowing complete recovery between episodes. On each upward crossing of the **original** flame reference 0.30 add ±0.01 × max(0, incoming light − 4.5) to q, clipping to [0.22,0.38]. The reference is fixed so raising q cannot cause another crossing of a moving threshold. Light is sampled before the update and the changed q applies immediately afterwards. The 4.5 level is a hypothesis from the planar collision study. No cell knows the sites or test conditions. Plus should write a slow strip, minus a fast one.

Predict a vertically elongated mark strongest near (40,40). A slow centre might bend a future front inward. Demand enhanced incident light near B compared with a reset copy, its surroundings and the rest of the sheet before calling it a selective focus. Probe A only after full fuel recovery with plasticity frozen. Compare matched noisy probes, using three-by-three spatial averages of first-ignition time and incoming light on rising through 0.30. Report B and its annulus (5–9 cells), and locate extrema five or more cells away from edges and A. Also score the absolute peak light. Keep full fields. Run seed 11 at 5 ms, then 23 at 5 ms and 47 at 2.5 ms. Test equal counts of A and B with timing dispersed across −1.2, +0.6, +1.2 and −0.6 s for a control. Inspect any surprising failure before changing physics.

### Follow-up after inspecting seed 11, before testing replay

The faster mark appears to increase the illumination at the original 0.30 crossing during the frozen A-only probe. That would tend to reinforce a fast mark. This observation could simply reflect sampling later relative to local emission. Measure drive max(incident − 4.5, 0) in the central five columns and rows 30…50 versus the same patch in the q-reset twin, with and without clipping by the remaining headroom. Compare with the response at B. This is potential writing on the first rising crossing in a frozen probe. A sustained memory requires a separate active test. For a causal check, reset only the central five columns of each synchronously trained sheet, then repeat the same A probe. Predict a smaller arrival shift at B if the central mark is responsible.

### Active replay prediction

From the stored synchronously trained q fields, give four more well-separated strikes at A alone with writing enabled. Compare with a blank twin with the same four inputs. Predict an increase in the fast mark around (40,40) and little growth of the slow mark. Measure mean absolute q change from 0.30 in the same 21 × 5 patch and the two neighbouring strips (x=28…32 and 48…52), so global drift does not count as a maintained local association. Use original three training seeds plus 20000 for replay. Test only these four extra episodes before drawing conclusions.

### Specificity check

If the change in feedback is tied to when cells emit, many sources may strengthen the mark. On fresh copies of the fast sheet compare one frozen strike from A with strikes from the north at (40,18) and the northwest at (24,24). No strikes at B. All are about 22 cells from the patch centre. Measure the potential q change at the same fixed reference in the central patch, allowing for clipping, and matched reset controls. Expect some reinforcement even from unfamiliar directions. Compare with replay before calling this associative recall.

### The first mark and the first probe

![Four pairings at A and B write a strip](sheet/write.gif)

The two rules each wrote a narrow strip at the perpendicular bisector, wider or brighter near the middle. They also changed scattered cells elsewhere. In the five central columns the slow rule put 54–86% of its total absolute q change and the fast rule 75–94%. Both rules used a supplied threshold, sign, learning rate and bounds. Only the location of the mark emerged.

![Travel of the first A-only strike and timing comparison](sheet/read.gif)

Three matched A probes gave a mean delay of 27 ms with the slow mark or a 104 ms advance with the fast mark at B. Resetting q only in columns 38–42 left 5 ms delay or 3 ms advance. Dispersing training in time gave 43 ms delay or 67 ms advance. These are exploratory small samples. The annulus around B had shifts of 24 ms and 104 ms in the synchronous trials. Mean absolute peak-light changes at B were below 0.02% in each sign. Here peak is the maximum of incident light over time, separate from the sample on rising through 0.30. At that reference the slow B patch was 1.8% higher on average while the fast B patch was 0.4% lower. Across the interior the largest relative change was near the strip itself in all three fast trials (a 53% rise averaged over trial maxima). A 3 × 3 patch smooths all these spatial measurements. There is no convincing reconstruction of B.

[Full results](sheet/lens.csv) and [central strip reset](sheet/lens_check.csv). Probe noise is shared across the reset and trained copies. Training starts with the same seed but episodes of different lengths consume different random draws. Equal counts with dispersed timing control for stimulation, not every aspect of exposure. Comparisons are against complete recovery with q retained, so they do not measure forgetting.

### Additional A strikes with learning enabled

![Four strikes at A, trained versus untrained](sheet/reinforce.gif)

[Measurements](sheet/replay.csv). Four A-only waves increased the mean magnitude of the fast mark from 0.02969 to 0.04324 in the predefined middle patch. The three individual relative increases were 45.8%, 44.8% and 46.2%. In the initially blank twin four strikes at A produced only 0.00015 there. Trained flanks ended at 0.00047. The slow mark changed from 0.00907 to 0.00910. Replay resets the random generator at each launch to training seed + 20000 + 1000 × zero-based episode for both twins.

The positive feedback has a plausible explanation. Once q falls, neighbours start emitting earlier, yet sampling still happens when the flame reaches 0.30. So at sampling time the region can look unusually bright even with only one incoming wave. The supplied rule can only grow or saturate its mark. This test measures additional writing, not protection against decay.

### Does the mark recognise A?

![Three single strikes on identical copies of the fast sheet](sheet/directions.gif)

[Measurements](sheet/direction.csv). With writing frozen, the mean potential decrease in q in the central patch was 0.002936 from A, 0.002325 from the northwest and 0.000395 from the north. The latter two are 79% and 13% of A respectively. On reset sheets the corresponding values were 0.000024, 0.000050 and 0.000052. These are one-pass estimates. Changes within a pass could affect later cells if writing were enabled.

The mark may favour waves that cross its length at a steep angle. To separate strip orientation from grid orientation, rotate the training pair around the centre and probe from a circle. Include B and unfamiliar points on the same axis at other distances.

## 2026-12-28 · Does the preference turn with the pair?

Prediction before running. After four synchronous fast-rule pairings at radius 22, potential reinforcement should be larger along the pair axis than at right angles. Train at 0, 45, 90 and 135 degrees clockwise from east. Probe 16 equally spaced nominal angles, rounding source offsets to whole cells. Use a fixed circular observer of radius 10 at the centre to avoid rotating the measurement window. Compare each frozen field with a fully reset sheet under identical probe noise. Report the axis of the second angular harmonic of the trained minus reset response and check opposite directions separately. Repeat with independent noise and a smaller time step. No change to the cells.

After the first seed, all four axes showed larger responses along than across. All four are grid symmetry axes. Before examining intermediate orientations, predict the same tracking for 22.5, 67.5, 112.5 and 157.5 degrees. Keep the same probes, noise and reset baselines.

### The axis turns with the training pair

![Eight separately trained sheets, reset and trained west probes and full angular responses](sheet/compass.gif)

Each scene shows the same west probe on reset and trained copies (seed 11, seconds since launch). The lower left shows the frozen decrease in q, brighter up to 0.08. White circles mark supplied training sites. The lower right shows mean potential decrease per cell for each of 16 probe directions over three trials. The small central trace is the reset control. The dashed line joins the two training directions. Each change of orientation starts a separately trained sheet.

The trained response along the pair axis averaged 0.001031 versus 0.000219 perpendicular, a pooled ratio of 4.72. Opposite ends averaged 0.001038 and 0.001025. Reset probes averaged 0.000045. All 24 trained sheets favoured the pair axis, with individual ratios 3.00–12.95. Relative to the nominal axes 0, 22.5, 45, 67.5, 90, 112.5, 135 and 157.5 degrees, the corresponding fitted axes from mean curves were 1.0, 22.9, 45.1, 65.2, 90.9, 111.9, 134.6 and 156.8 degrees. Maximum individual fit error was 3.8 degrees. The fit is half the angle of the sum of reset-subtracted responses weighted by exp(2iθ). It estimates the symmetry axis of a broad response, not angular resolution. Offsets of 22.5 degrees retained about 99% of the aligned response.

A fixed grid preference cannot explain the rotation alone. The result is consistent with the strip's geometry favouring waves crossing it. The observer estimates how much would be written at first crossing with q frozen, including clipping. This is neither a local output signal nor evidence of selective recall. Noise and step size change together in the third trial, so magnitude sensitivity needs a separate check.

Run from sheet/ with Python 3 and requirements.txt installed.

```sh
python3 compass.py
python3 compass.py --intermediate
python3 compass_stats.py
python3 compass_movie.py
```

[Grid symmetry axes and resets](sheet/compass.csv) and [intermediate angles](sheet/intermediate.csv). Axis −1 means reset. Seeds 11 and 73 use 5 ms, 97 uses 2.5 ms. Probe seed is training seed + 30000 + zero-based angle index. Same sheet, noise and fixed 0.30 sampling reference as the lens study. The observer averages over 317 cells within radius 10, including unchanged cells. Rounding places sources at radii 21.54–22.63 cells. Angles increase clockwise from east. Probe copies start fully recovered. The movie samples every 0.2 s for 3 s. Measurements continue until every observer cell has crossed.

## 2026-12-28 · Can a learned axis launch another wave?

Prediction before running. On an uninterrupted recovered sheet, a single probe should burn through once with no second ignition. Check this directly. Then couple the centre to a fresh resting copy using the existing local event (incident light > 4.5 on rising through flame 0.30). For the first attempt let each such event strike the corresponding cell of the receiving sheet, one way, with the ordinary 0.12 ignition. Try one central contact and a 3 × 3 contact patch. Predict more outgoing waves along than across the trained axis. The larger contact could trigger too easily. Success means propagation to radius 15 in the receiver. The bridge and its location are supplied. No global decision or extra clock in either sheet.

Train as in compass, four pairings per axis. Compare opposite ends and perpendicular probes with identical probes on reset copies. Use the same probe noise across training axes. Start with horizontal and vertical training, then check diagonals, fresh seeds and smaller dt. Report both failed and successful transfers.

### Prediction after the relay trials

With nine contacts every trained probe launched a wave, but perpendicular probes reached receiver radius 15 earlier than aligned probes in every trial. Test relative timing by feeding the recorded 3 × 3 contact events into opposite ends of one 61 × 61 resting sheet at (15,30) and (45,30). Use perpendicular training axes in the two sources and the same input angle. Predict that the meeting point moves towards the aligned side. Estimate its position by the last first-ignition time along the centre line between contacts. This is observer data only. Swap the feeds and duplicate the same feed to both ends as controls. Check a stricter local readout by recording which immediate neighbour of the centre fires first. Test fresh independent noise in the two sources after the matched trials. No feedback from the receiver so replaying contact events at original times is equivalent to live coupling.

### A local contact launches a pulse

![West probe and receiver flame for one and nine contacts](sheet/relay.gif)

The original sheet burned once. No cell reignited in the observation windows. For the three west probes shown (seed 11, first four seconds), we checked to extinction at 7.45–7.62 s. Other probes ran for four seconds. The bottom row is an added resting 41 × 41 sheet, with its own local dynamics. White boxes mark the supplied contact on each 81 × 81 source. At each rising crossing of 0.30 with incoming light above 4.5, the corresponding receiving cell gets a normal strike. The source q field stays frozen. This reuses the local condition for writing, before any clipping of q.

| Contact | Along training axis | Perpendicular | Reset |
|---|---:|---:|---:|
| Centre only | 22/24 | 12/24 | 0/24 |
| Central 3 × 3 | 24/24 | 24/24 | 2/24 |

[Relay trials](sheet/relay.csv). A hit requires propagation to radius 15 by four seconds. The larger bridge lost binary selectivity. But the first qualifying contact averaged 1.865 s for perpendicular inputs and 2.247 s for aligned inputs. The wave can run along the fast strip when the input is perpendicular to the training axis. That geometry plausibly explains why the weaker reinforcement arrives first. Mean arrival at receiver radius 15 was 3.182 vs 3.539 s.

### Two patches can turn orientation into a collision position

![Opposite contacts feed a common receiver, with duplicate inputs below](sheet/race.gif)

Top row, seed 11. Two differently trained sheets receive the same probe. Their central 3 × 3 patches drive the boxed sites in the receiver. The left input was trained east–west and the right north–south. In the lower control both contacts receive identical east–west sheet events. The white triangle estimates the final centre-line arrival between contacts from 80 ms frames. Numerical measurements use every simulation step. The dashed line marks the midpoint. The display is cropped vertically.

Across [24 matched probes](sheet/race.csv), the last point to ignite between the contacts lay towards the aligned side 24 times, on average 2.27 cells off centre. Swapping contacts reversed the result in 24/24. With duplicated events, 14/24 landed exactly at the centre. The two cells either side of centre fired in the predicted order 24/24 times with distinct training and 12/24 with duplicate input. Their mean lead was 190 ms with distinct training.

[Fresh trials](sheet/race_fresh.csv) used independently trained sources with independent noise. Both contacts launched on every trial. Both the collision side and immediate neighbour order agreed with the prediction on 16/16 probes, with mean displacement 2.19 cells and mean lead 181 ms. These are four new pairs of trained sheets with four probes per pair. Only the two trained axes and their opposites were tested. The observations share training histories.

The three sheets, simultaneous copies of the input, contact positions and local transfer rule were supplied. No cell compares distant times or receives a direction label. The observer determines the collision position and the order of the two neighbours. No device inside the sheet yet converts that order into a decision. A differential delay in delivering the same probe to the two sources could bias or overturn the result.

### Reproduction

Run in sheet/ with requirements.txt installed. The replay uses recorded local contact times because the connections are one way. A contact is applied at the start of the corresponding receiver step. All times are simulated seconds. The receiver starts fully recovered. The opposing contacts are 30 cells apart. The measured shift is the mean x offset of tied latest first ignitions along the line between their centres. Positive lead means the left neighbour fired first. In the swap control left_axis records the original assignment before swapping.

```sh
python3 relay.py
python3 race.py
python3 race_fresh.py
python3 race_stats.py
python3 relay_movie.py
```

Matched training seeds 11, 73, 97 use axes 0° and 90°. Seeds 131, 157, 199 use 45° and 135°. Train with four paired strikes at radius 22 as in compass. Probe seed equals training seed + 40000 + angle in degrees clockwise from east. Receiver adds 50000 to probe seed for the single relay, or uses training seed + 60000 + angle for the race. Fresh pairs use left seeds 211, 223, 241, 257 respectively with axes 0°, 45°, 0°, 45°. Right seed is left + 1 and right axis is left + 90°. Add 70000 + angle to each training seed for fresh probes and 80000 + angle to left seed for the receiver. Use 5 ms steps except for 97, 199 and the last two fresh pairs at 2.5 ms. Emission noise is ±1% and each cell updates with probability 0.8 per step. Receiver races run for 4.8 s. The scripts use one pool of five workers per simulation command.

## 2026-12-28 · One sheet and turning fronts

Predictions before runs. Train one continuous sheet with four simultaneous points per episode, two 10 cells either side of (20,40) horizontally and two either side of (60,40) vertically. Four episodes, full recovery. No masked writing. Expect extra marks between the pairs. A single central strike (40,40) should reach the right patch first by travelling down its fast strip. A single northern strike (40,0) should favour the left. Compare swapped training and reset under identical noise. Measure first ignition times near both nominal centres and look for a collision or repeat firing, without attaching a receiver.

For turning, strike the upper left edge above an opaque horizontal divider that ends 25 cells before the right edge. Expect the front to spread into the shadow, first down then west. Check a closed wall for leakage, measure the arrival gradient and repeat with a thinner time step. For a free spiral, first try an eastward conditioning front and a single further strike over the upper left part of a 121 square sheet as it recovers. Predict that a broken end may curl around the refractory wake, but sustaining rotation may fail if fuel recovers too late. Check against the first wave alone. Test several delays before changing anything in the material.

Exploratory spiral runs with delays 7 and 9 s remained active through 42 s, while 11 and 13 s died. Check 9 s to 80 s at 5 and 2.5 ms, mirror the second strike vertically to reverse handedness, and repeat the 11 s failure. Measure winding of the angular flame centroid in a ring 33–37 cells from the centre from 20 s onwards. Check for any gaps in activity on that ring.

The fixed ring centroid was unreliable. The angular contributions nearly cancel at times (minimum normalised magnitude 0.013 for seed 23), so unwrapping it grossly undercounts turns. Preserve the failed measure and use two separate checks, local repeated crossings at the centre and phase winding along the entire perimeter in successive six-second windows. For the edge the tip fit is diagonal and the return fit slightly beyond west. Check the full range of local headings on a fixed vertical line just below the tip and across the return arm to distinguish passing through south and west from exact collimation.

Seed 11 shows an extra fork where the four training waves interact. Before attributing the timing to just the intended marks, retain only learned q inside two radius-10 discs at the nominal centres, then only outside. Expect most of the centre-probe lead to survive in the discs. The northern result could depend on incidental structure. Use identical probe noise.

### One input, two learned regions

![One sheet, two alternative single probes with reset controls](sheet/continuous.gif)

[Measurements](sheet/continuous.csv). Rows show trained and reset copies. Each probe starts separately after full recovery. Left panels show q decrease from 0.30 (brightest at 0.08) and supplied training sites. The squares show the 3 × 3 areas over which the observer averages first ignition times. With east–west training on the left and north–south on the right, the centre probe reached the right first. The north probe reached the left first. Swapping the training sites swapped both results in every seed.

| Retained memory | Centre probe, mean lead of vertically trained patch | North probe, mean lead of horizontally trained patch |
|---|---:|---:|
| All | 241 ms | 51 ms |
| Only inside the two discs | 92 ms | 56 ms |
| Only outside the discs | 142 ms | 0.3 ms |

In reset sheets the absolute difference was at most 12 ms. Extra marks include a fork from interactions between pairs. Outside memory alone accounts for a substantial timing effect on the centre probe. The two ablations are separate simulations and delays need not add. No cell fired twice. A single input sufficed to change arrival order. We saw no distinct second launch or new collision at the readout. The observer still compares distant sites. Input direction and source distance both vary here.

Run python3 continuous.py. Indices start at zero. Swap 0 uses the layout shown, 1 its reversed training assignment and −1 a reset. Probe RNG seed is training seed + 90000 + source y. Lead is right time minus left in seconds. As for the divider, seeds 11 and 73 use 5 ms, 97 uses 2.5 ms. Both movies show seed 11 every 100 ms.

### How far can a front turn?

![Closed divider versus free end](sheet/edge.gif)

The earlier slow disc delayed and curved a front. Here the wave spreads into a geometric shadow around an edge, an analogue of diffraction in an excitable medium. There is no claim of oscillatory interference or reflection. A portion of the front goes east, south and then west through fresh cells.

Run python3 edge.py then python3 headings.py. In an 81 × 81 sheet hold fuel at zero for rows 36–44, across all columns or only 0–55. Strike x=0 above the divider once. Over 14 s, all 2916 lower cells fired in each open trial and none in closed controls. Local least-squares slopes of first arrival time in 7 × 7 windows excluding the divider estimate direction clockwise from east. At x=56 the estimates move from 72° at y=40 to 97–99° at y=42. At x=22 the fan spans 189–191° at y=45 and 171–174° at y=50. These bracket south and west within sampling resolution. The front spreads over many directions. [Raw fits](sheet/edge.csv) use signed angles.

### A free rotating spiral

![Mirrored spirals and a late failed strike](sheet/spiral.gif)

On an obstacle-free 121 × 121 sheet with q fixed at 0.30, ignite the left column. At 9 s strike x < 60 and y < 60 once. A broken front curls into the recovering wake. Reversing the second region to y > 60 reverses the winding. At 11 s the second strike instead produces a transient. Only the initial conditions and stimuli break symmetry. No further drive, learned q or change to the cell rule.

Run python3 turning.py for the initial sweep (seed 11, 10 ms, delays 0 meaning no second strike, 7, 9, 11, 13 s). Then python3 spin_check.py and python3 winding.py. The signed delay indicates upper (+) or lower (−) strike. The GIF shows the first 40 s of seed 23 at 5 ms, sampled every 200 ms. Both handednesses and the upper strike on seed 47 at 2.5 ms stayed active through 80 s. The seed 23 late strike died by 20.2 s, and the single front by 11.2 s.

[Perimeter check](sheet/winding.csv). During 20–80 s each successful run had ten rising flame passages at the centre, about 6.0–6.1 s apart. For each of ten 6 s windows take the phase of the first temporal harmonic of flame on the perimeter, then sum wrapped differences clockwise around the boundary. All ten windows had winding −1 for the upper strike and +1 for the lower. This measures handedness separately from passage count. The [original centroid metric](sheet/spin.csv) is unreliable. The simulation establishes persistence over the run only.

Run python3 turns_movie.py after all simulations to regenerate the three GIFs. Run commands from sheet/ with requirements.txt installed. All use the original Sheet, independent 80% cell updates and ±1% emitted light noise.

## 2026-12-28 · Six quick tests with q alone

Predictions before running. Keep the Sheet and existing clip [0.22, 0.38]. Try the slowest allowed wall, a half wall, a fast lane beside a slow region, and a fast ring with one strike in a rested sheet. Expect delays, curvature and no second ignition. Include a reset and q=0.46 as an explicitly unreachable comparison (a rested flame peaks near 0.426). Use four paired plane-front collisions with the existing slow rule to write a barrier, then read with one front. Try a point pair with the fast rule to look for refiring or a spiral. Watch to extinction or 22 s. Check a fresh seed and smaller step.

The update has fixed sign. It cannot undo its own changes. Test whether a new experience can instead obscure the first memory's timing effect. Write a horizontal fast mark with a vertical point pair, then add a second pair at right angles and compare the orientation bias with repeating the first pair and a reset. For composition first try a painted horizontal lane on the left. Then train with a vertical pair on the left. Predict that a later pair of opposed horizontal inputs will meet further right and write a displaced mark, relative to reset. Track incremental writing away from the original lane. Use matched noise and keep the learning sign fixed. All regions and statistics are observer choices.

One follow-up before stopping. The slowest allowed wall passed a rested front. Can earlier experience instead determine whether a second strike in recovering material becomes a wave at all? Strike the centre twice, 4.8, 5.6 or 7.5 s apart. Predict that a trained fast strip may pass a pulse earlier than a blank copy. Check matched input on both, no more training. Count remote cells previously ignited and firing again. Compare to a one-strike control. No search for a critical interval.

The trained centre relayed the 5.6 s doublet while a reset centre failed in three trials. One check for the origin of this difference, with fresh seeds. Leave the same fast learning rule on during both test pulses. Compare paired training with reset, a trained copy with only the central cell reset and a reset copy retaining only that cell. If that cell alone emits but its neighbours are still refractory, initiation may require more than one modified cell. Also compare the same eight training strikes one by one with complete recovery to rule out simple exposure. Stop after this check.

### A learned change in one cell can admit a second pulse

![Central doublets in fresh and trained material](sheet/again.gif)

After four simultaneous pairings at (40,18) and (40,62), let the entire 81 × 81 sheet recover. Freeze q and strike the centre twice. At 4.8 and 5.6 seconds the trained copy fired across the sheet again. On reset copies only the externally struck cell fired again. At 7.5 seconds both passed the second input. With only one strike neither repeated. All three seeds agreed. At 4.8 s some trained cells fired three times, an open question. The movies show flame. [Counts](sheet/again.csv) include imposed strikes, with remote defined as radius at least 15.

![Learning enabled throughout, with exposure and centre-cell controls](sheet/live.gif)

At 5.6 s with fresh seeds, leave learning on through both probes, using the same fixed-reference fast rule throughout. Compare four simultaneous pairs with the same eight stimuli alternating one at a time after complete recovery. Intervene on q before the first probe in two extra copies. The lower right repeats the paired reference.

| Condition | Trials with second wave | Remote cells firing again in each trial |
|---|---:|---:|
| Paired | 3/3 | 5864 |
| Separate | 0/3 | 0 |
| No training | 0/3 | 0 |
| Retain only centre q | 3/3 | 5864 |
| Reset only centre q | 0/3 | 0 |

[Fresh trials](sheet/play_check.csv). This is a local switch for a supplied doublet at a chosen location. The experimenter selected the intersection for the probes. The timing window and position tolerance are unknown. The paired centre had q=0.22, versus about 0.30 after separate inputs. In seed 101 the sampled central flame peaked near 0.283 on the second strike in both paired and reset copies. That lights up strongly with q=0.22 and only weakly with q=0.30. A neighbour then fires only in the former. The ordinary material dynamics amplify this difference. The rule and geometry were supplied. No second communication channel, trigger or different cell type was added.

### One mark displaces the next

![Earlier mark, later wave pair and new local writing](sheet/compose.gif)

First paint a fast lane (q=0.22 for x ≤ 28 within two rows of y=40), or train with four simultaneous pairs at (18,18) and (18,62). Then strike (3,40) and (69,40) together once with learning active. The bottom row isolates the additional decrease in q (bright at 0.025). Top row is the old decrease (bright at 0.08). Measure the weighted mean column of new writing at x=26…46 and 5…18 rows off the original axis. [Means across seeds](sheet/compose.csv) were 35.97 for blank, 42.50 painted, 39.03 learned and 38.95 when the earlier learned changes beyond column 28 were reset. This last intervention limits the previous mark to the left. The later pair is externally supplied. The first experience biases where the next is stored. The usefulness of that shift for future behaviour is untested.

### Masking without erasure

![Four pairings followed by perpendicular or repeated training](sheet/overwrite.gif)

The signed update only decreases q in the fast case. Four vertical pairings as above at x=40 gave a western probe a mean 384 ms advantage over a northern one at the central 3 × 3 patch. Four further pairings at (18,40) and (62,40) reduced it to 225 ms. Four repeats instead increased it to 707 ms. Reset gave −5 ms. The two independent probes launch from (18,40) and (40,18). The old mark persists in both treatments. [Timing data](sheet/overwrite.csv).

### Painted and learned limits

![One-strike tests of barriers, turns, lanes, rings and a learned strip](sheet/play_q.gif)

The middle column of the top row is a nine-column band at the learned ceiling of 0.38. The learned barrier on the left came from four simultaneous opposing edge launches with the slow rule. Both delayed the wave and passed it. The half-wall in the second row is nine rows thick ending at x=55. At q=0.38 the front goes through. At 0.46 the front goes around and returns west. The right column of the top two rows uses an imposed value outside the learnable range, above peak flame plus the emission margin. No fuel was suppressed.

The last row shows a fast lane and ring (q=0.22, background 0.38) and a learned horizontal strip. Each distorts propagation. All rested single-strike tests went quiet without repeat firing. No sustained spiral or independent secondary pulse appeared. Splitting around a ring alone did not produce circulation. These trials do not exclude other geometries. [Results](sheet/play_q.csv). First row launches on the left edge, second row and lane above the midpoint on that edge. Ring starts on its left rim, strip at the midpoint of the left edge.

### Reproduce the sweep

Run from sheet/ with requirements.txt installed. Commands write intermediate arrays in results/play_q/.

```sh
python3 play_q.py
python3 play_memory.py
python3 play_again.py
python3 play_check.py
python3 play_movie.py
```

All use the original Sheet at ±1% emitted noise and 80% update probability. Times in seconds, positions zero-based. Seeds 11 and 73 use 5 ms, 97 uses 2.5 ms. The learning-on check uses 101 and 137 at 5 ms and 179 at 2.5 ms. Training uses the stated seeds, fully recovering between episodes. Matched read seeds add 11000 for single strikes, 20000 for composition and additional training, 20100 for orientation probes and 30000 for doublets. Movies show the first seed in each group at 0.2 s intervals except composition (0.16 s) and masking (0.08 s). Quiet tails shown as blank. The learning rule adds sign × 0.01 × max(0, incoming − 4.5) on rising through 0.30 with clipping to [0.22,0.38]. All learning here uses negative sign except the slow barrier. The centre interventions change initial q only. Learning remains active for the fresh check.

## 2026-12-28 · What counts as a pulse?

Before running. Reproduce the 4.8 s triple firings with the original 11, 73 and 97 trials and compare 5.6 s. Predict that a counted ignition can consume fuel without ever emitting, so the third hit might be a retry, not a third outgoing front. Count three separate quantities per cell, ignition, reaching the start of the q ramp, and reaching its midpoint. Assign checks to the current ignition. Check the maximum number of radiating episodes far from the source. Save the complete event history of a representative three-hit cell. No changes to the material. In subsequent tests distinguish these signals from visible propagation.

## 2026-12-28 · Can the second mark be read?

Before running. In play_memory the new seam moved from x≈36 to x≈39. Test a read at both columns, y=30 and 50 (10 cells away from the original lane), using 5.6 s doublets. The earlier training points are at (18,18) and (18,62). The intermediate external pair at (3,40) and (69,40) should change response at x=39 versus x=36 depending on earlier history. Compare paired, alternating and absent history. Try both one and three intermediate pairings. No extra training at read sites. Predict partial discrimination as the seam is curved and narrows. Keep learning on throughout, including probes. Use matched noise. Record the second strike's strongest light and emission at four cardinal sites 15 cells away. Probe each on a fresh copy.

## 2026-12-28 · From doublets to a rhythm

Prediction before runs. The 4.8 and 5.6 s doublets passed after training. Repeating eight strikes might not give eight distant emissions because the sheet further out needs recovery time too. Try 3.2, 4.8, 5.6 and 6.4 s trains from the centre, compare paired versus blank with the fast rule on and matched noise. Check for remote failures, extra bursts, persistent emission after external input stops, and new marks. Use the four cardinal cells at radius 25, count distinct excursions into the emission ramp and ignition attempts separately. If a sheet keeps burning after the end, look for a rotating front before calling it a source.

Rhythm check caught a numerical stopping error, 39.2 s rounded up before the eighth 5.6 s strike on a quiet sheet. Recompute that interval with an integer step comparison. No changes inside the cell.

## 2026-12-28 · Is the earlier memory required at either end?

In the chain experiment, three intermediate pairs after paired training produced 6/6 successes at column 39, versus 0/6 after alternating inputs. Column 36 showed the opposite effect with one exception. On fresh seeds retain only the old field within columns 10–26 and rows 37–43, or erase just that rectangle, before the intermediate inputs. The nearest input and probe are respectively 7 and 10 columns from the retained mark, beyond the coupling radius of 6. Predict that a lane-only copy still favours x=39. Use fixed y=30, compare blank and intact. Check timing sensitivity on the intact and blank sheets with gaps of 5.4 and 5.8 s as well as 5.6 s. Also read the old field without intermediate pairings.

Seed 73 at 5.6 s had extra emissions after the last input. Extend the 5.6 s trials to 82 s after the last strike. Look for directional circulation versus isolated afterdischarges. Recording frames is observer-only.

## 2026-12-28 · The after-run

Eight strikes 5.6 s apart produced 21 emission onsets at the centre for seed 73 and activity through the 82 s observation tail. The other matched runs extinguished. Before replays, predict broken fronts and re-entry around a partly recovered region. Test with the same noise with further learning disabled, keeping only the central q, and deleting only that q. Also try stopping after four strikes and deterministic ±0.1 s offsets in the six middle strike times. Replicate on independent initial memories. Score any activity through a fixed 45 s after the last strike. All scores are censored at the cutoff. Compare spatial phase around local loops, not just centre counts.

## 2026-12-28 · Pass a train over a memory without touching it

Before running. Keep q fixed during the test to isolate prior learning. Use an edge as the only input. Explicitly reset any learned q within eight columns of the left edge, beyond light range. Present eight planar strikes from x=0, compare a horizontal fast strip along the path, its exact transpose across the path, and a blank. Try 5.6 and 6.0 s. Expect the ongoing cadence to be dominated by recovery at the edge, with the largest differences in arrival time. Look for failure or re-entry behind the front. Observe at the centre, x=72 and a line beyond the mark. Distinguish the effect of the input apparatus from the learned geometry.

## 2026-12-28 · The branching marks

After the train, several q maps show branches perpendicular to the original horizontal line. Before testing function, predict a faster arrival on the north or south side where more q changed. Replay the six intact histories exactly and verify the terminal field. Separate the pre-train mark, the field 10 seconds after the last strike (to allow a straight front to leave), and the terminal field 45 seconds after the last strike. In fresh, fully fuelled copies with no flame and q frozen, compare one central launch. Define north and south by y ≤ 30 and y ≥ 50. Measure over rows 4–6 and 74–76, columns 25–55. Keep the samples fixed irrespective of the maps. Compare final against the 10 s field, with and without new writes outside the central band. This is a causal intervention on q, not a way for a living sheet to clear its own activity.

## 2026-12-28 · Can an unmodified site launch a return wave?

The passing plane experiment showed an early arrival along the mark. Test whether a pair of boundary events can convert travel time into a new wave by allowing the second site different amounts of local recovery. Predict a window around 12.1 s for a single point at (0,40) followed by a single point at (80,40). Estimate based on roughly 6.9 s untrained travel, about 0.7 s advance along a strip, and 5.6 s recovery. Check 11.4 and 12.9 s, and a single strike. No further search. Compare along, transposed and blank q with learning frozen. Reset nine columns at both ends before testing to exclude old writing within coupling range of either strike. The arrival order and intervals are supplied externally, without a clock inside any cell. Score return by renewed emission at (0,40), and check the whole sheet. Use independent noise in readout.

## 2026-12-28 · Live remote read, no surgery

The two untouched edges relayed a second pulse in all three trials at 12.1 s only along the previously trained direction. Test genuine end-to-end trials with the original learning rule continuously enabled, no resetting q or fuel, no painted profiles, no transpose. Use identical input locations (0,40) and (80,40). Give four vertical pairs, four horizontal pairs, eight alternating singles using the vertical pair sites, or no training. Wait between training episodes for physical recovery. Vary strike order and test 12.1 s plus offsets ±0.15 s. Each read is an independent fork from the original history. Predict a return wave for vertical pairing, with other histories less likely to pass. Use four new training seeds and paired read noise. Count a return only when the original edge cell emits again. No tuning if it fails.

## 2026-12-28 · Can the sheet remember who went first?

Vertical pairing made the return work at 12.1 s in the first two fresh seeds. Try a continuous alternating sequence of opposite edge strikes every 12.1 s, with no reset or observation-dependent input. Both boundaries receive the same cadence. The first strike might suppress every other strike in an untrained sheet, preserving which side started. Omit the very first strike or the fifth, then supply the exact same schedule. Predict opposite directions on identical later inputs. Test the same sequences after vertical training, predicting two-way traffic. Check against a sheet with fixed q to separate dynamic memory from writing. Score a wave by the order of emission at x=20 and x=60, y=40 within each epoch. No internal clock or output relay.

## 2026-12-28 · Switch direction with timing alone

Fixed q and an alternating stream exhibited one-way propagation. Omitting the fifth stimulus switched direction. Try no omissions. On fresh uniform sheets use twelve alternating edge strikes spaced 12.1 s apart. Delay the fourth (right) by 0.9 s, which gives it more time to recover. The fifth should fail and the right should now win. Delay the ninth (left) by 0.9 s and expect reversal back. Also try delaying only the fourth, no delays, and both delays with independent uniform ±0.1 s jitter on all events except the first. These are shifts in individual times, not cumulative. Compare later events at identical times and common noise. No q changes allowed. One trial with a 15 s interruption before event seven (a suppressed left input) to separate driven memory from retained structure. No attempt to find narrow switching thresholds.

## 2026-12-28 · Can the delay between two events select a later route?

Move training to the perimeter. The sheet has no internal connections added. Pair the north and south midpoints four times with north leading by 1.6 s, synchronous, or south leading by 1.6 s. Relative to speed near 12 cells/s, expect the locus of meetings to shift roughly 10 cells at the middle and more at the edges. Probe east–west rows 28, 40 and 52 with the same 12.1 s interval in independent copies. Expect north-first to favour row 52, simultaneous row 40 and south-first row 28. Include blank. Compare after one pair and four pairs. No adjustment of row positions or timing after seeing data. Check whether the endpoint q values themselves changed. The strong criterion is exactly one successful route per history. Weak criterion is the predicted row having the earliest arrival. Each probe retains the same fast learning rule.

## 2026-12-28 · Where is the decision?

At 12.1 s the far edge q was 0.30 regardless of training, but it had recovered more fuel in the vertical-pair trials. A causal check. At 12.1 s exchange just the rightmost target cell's fuel between exact paired and blank copies, then deliver the same strike in both copies. Predict a return in the blank and failure in the paired sheet. Repeat moving only the surrounding eight-neighbourhood fuel available at the boundary, leaving the target unchanged. Expect no reversal. This is diagnostic laboratory surgery, never part of ordinary operation.

## 2026-12-28 · Give the material both options

The delayed-training cases allowed two routes each, and the synchronous case all three. Every four-pair history had the predicted fastest row. Apply two equal queries simultaneously at right-edge positions y=28,52 after a single left-centre strike, or after simultaneous strikes at those rows on the left. Keep the 12.1 s delay. Predict a local launch on the upper side for south-first training, lower for north-first, both for synchronous training, neither in a blank sheet. Score an inward neighbour at x=79 within 1 s of the right strikes, and measure first returning arrival at x=60 on each row. Late spread from the other site could reach a failed right input. No internal winner or global controller.

## 2026-12-28 · Confirming four responses on fresh sheets

Predictions fixed before confirmation. In the first twelve point-start trials (three seeds, four histories), simultaneous right strikes produced the expected four local launch patterns. Try four matched exposures at the same north and south sites in every condition. Separate control delivers all eight alternating with complete recovery, replacing the blank. Predict U for south leading by 1.6 s, D for north leading by 1.6 s, UD for simultaneous, neither for separated inputs. Use independent uniform offsets within ±0.1 s on the signed delay for each close pair and on the 12.1 s read delay, matched across histories. Five fresh seeds, including one at 2.5 ms. Test three successive reads with recovery, keeping all writing between reads. No q, fuel or random-state resets, time advance through quenched intervals via the same refill shortcut used in earlier experiments. Keep the 1 s neighbour definition. Check the first read separately. No corrective search.

## 2026-12-28 · Two paths and just one read pulse

The ordered pairs generated laterally displaced paths. Before testing, try training both orders four times each, alternating which pole leads by 1.6 s. Release just one pulse at the left midpoint. Expect the faster tips to meet again on the midline, possibly writing a new mark. Measure incremental q decrease in previously untouched cells in the strip x=50…75, y=37…43, downstream of the split. Compare blank and both single-order histories with the same number of inputs and reversed alternating order. Also try retaining only paired history outside the middle seven rows. This last control checks whether old midline changes are essential. Watch for failure rather than extending the search.

## 2026-12-28 · Does the new path do anything?

Two learned tracks gave 30–37 central cells changing by more than 0.001 from just one left launch (0–6 for single-order or empty training). Repeat that single launch 8 times with full recovery. Predict a third, central track will appear between them and accelerate later travel, possibly reducing the original lag between centre and flanks. Compare the late probe with a copy restoring only rows 37–43 to their pre-probe values, and with an independent copy retaining only new changes there on a blank sheet. Include empty, upper-only, lower-only, both and reverse training. Look at x=70 on the centre row, and compare rows 28 and 52. Probe from the same left midpoint, q frozen for timing. No fitting.

## 2026-12-28 · Is the third mark a coincidence of two paths?

One pulse left new writing on the middle row between two earlier paths. After eight probes removing those rows made little difference to travel from the original source in the first two seeds. Before further tests, use a factorial control. Take the same two-path field, erase the centre band in all four copies, retain the upper half, lower half, both or neither. Predict that a single left launch writes more in the centre with both than the sum from each alone. Test eight more precisely counted left launches from the original two-order histories and one-order controls (eight total, no extra first pulse). Read the resulting field by striking a fixed point at (60,40) twice with a 5.4 s gap. Compare zero prior left launches and eight. The mark could be too narrow to hit that address reliably. Use a matched copy at the same address. No adjustment of location after seeing results.

## 2026-12-28 · Random rain

No training pairs. Generate 480 independent uniformly distributed spacetime events on the 81-square sheet over 96 seconds, and use nested subsets of the first 12 or 96 events drawn before sorting. Compare uniformly fixed q and the existing fast rule, with identical positions, times and cell noise, then stop and watch for 45 s. Predict more writing with overlap but the possibility of too many strikes keeping cells refractory. Look for activity after the input ends, structure in the mark, and oversaturation. Compare central-probe traversal in rested copies of the final field. No location or angle chosen based on outcomes. This is a sample of three histories per rate, not a phase diagram.

## 2026-12-28 · Is the pattern useful or is there simply more of it?

Random input left ridges in q. Compare each 480-strike memory, a permutation of all its off-centre cells (same q histogram and original central q), and a uniform field with the same off-centre mean. Also transpose the original. Launch once from the centre. Expect shuffling to reduce directional variation on the radius-34 ring, without a confident prediction for mean speed. Compare the observed angle-dependent timing bias under transpose against the transposed bias. Use a matched blank and three permutations per field to separate the effect of geometry from mean and noise.

## 2026-12-28 · Results of the overnight series

[Full illustrated record with methods, GIFs, raw trials and reproduction instructions](sheet/OVERNIGHT.md). No changes to the underlying Sheet or fast learning rule.

- [Four responses](sheet/OVERNIGHT.md#four-responses-to-the-same-test). All twenty fresh histories matched the prediction through three reads. Five independent seed groups. Different input positions and absolute delays remain open tests.
- [Remote readout](sheet/OVERNIGHT.md#why-an-earlier-arrival-can-start-another-wave). Exchanging one target cell's fuel reversed the outcome. Beyond the timing window both histories passed or both failed.
- [Timing switch](sheet/OVERNIGHT.md#timing-as-a-switch). Delaying two events reversed and restored wave direction with q fixed.
- [After activity](sheet/OVERNIGHT.md#when-the-material-keeps-going). One case continued through 82 s of silence. Results varied across seeds. All third ignitions in the earlier two-strike puzzle were non-radiating.
- [Composition](sheet/OVERNIGHT.md#when-one-wave-writes-between-two-memories). Two learned paths allowed one incoming front to write a third mark. The mark had a weak effect on the original probe's timing. Direct doublet readout succeeded in four of six cases.
- [Random rain](sheet/OVERNIGHT.md#random-rain). Unstructured stimulation left ridges whose orientation affected travel.

## 2026-12-28 · Is the timing tied to the size of the sheet?

The four patterns survived jitter in the 81-square setup. Test 61 and 101 without changing the material. Scale positions geometrically, rows at 35% and 65%, edge sites at midpoints. Scale training lag by width in cells divided by 80. For each trained field, try the old 12.1 s read delay and 12.1 + (size − 81) / 12.3 s using the earlier untrained propagation speed. No adjustment after the run. Predict loss of selectivity at fixed timing and better results with compensation. Three fresh seeds per size, no jitter. Equal numbers of input strikes with complete recovery for separate controls. Leave learning on during readout. Mark this explicitly as a timing rule supplied to the apparatus.


## 2026-12-29 · Size result

[Fixed versus scaled timing](sheet/OVERNIGHT.md#changing-the-size). The smaller sheet always responded at both sites and the larger at neither with the original delay. The preselected travel adjustment recovered the four outcomes in 24/24 histories. The reference interval is still external.

## 2026-12-29 · A moving fingertip

[Films, observations, predictions, controls and reproduction](sheet/PROD.md). Tracing a circle happened to leave a quiet necklace of depleted cells. Going back to the logs suggested skipping one tap. The next lap then launched a wave, even with writing disabled. The original silence was fragile to noise and imprecise motion. We left the material alone.

## 2026-12-29 · Four fingers and eight listening points

[Pairings, controls, films and data](sheet/PAIRS.md). Equal exposure in different pairs rotated the direction of earliest response to a central tap. A joint event at B and C accelerated a later wave between A and D, even when neither received an external training tap. The code used the existing rule throughout.

## 2026-12-29 · A missing sequence

[Films, predictions, checks and failures](sheet/REPLAY.md). A single central cue retrieved the order of three equally distant contacts after nine rested lessons on 10/12 independently trained sheets. Timing collapsed into a fraction of a second. Teaching the reverse often promoted the shared middle beat. Separately, broad rotating stimuli left a moving pattern for several circuits, even on a fixed sheet. Keeping just q could not restart this motion.

## 2026-12-29 · Challenge the sequence interpretation

[Counterexamples and matched tests](sheet/COUNTERS.md). At 5 ms resolution, three separate pair measurements per order reproduced all 72 contact times from the original jittered study and all 54 from a fresh fixed-tempo study, including ordering failures. The same noise streams are essential to this exact comparison. Consistency by itself did not give a beat priority. Holding the last beat fixed left it last in 18/18 matched reads. The earlier order and timing records stand. The interpretation is narrower.

## 2026-12-29 · Balanced histories

[Matched schedules, films and controls](sheet/BALANCE.md). The common central tap masked much of the difference between lessons with identical per-site delay distributions. The second tap changed 0/48 remaining contact times. Omitting A during training allowed collisions between the outer waves. On all six fresh jittered sheets, a later A probe revealed the distinction at two chosen pairs of passive points. No sequence completion or autonomous use demonstrated.

## 2026-12-29 · Every pair balanced

[Study 9, four films and controls](sheet/PARITY.md). The two parity classes leave different changes in q even when every pair occupies every pair of slots once. On fresh sheets a reference-map comparison distinguished 16/16 stored fields and 14/16 first-light maps. Comparing average arrival times on the diagonals gave 6/16. The sum of separate virgin-sheet changes differed across classes under matched noise. No autonomous use shown.

## 2026-12-29 · A lifetime of taps

[Study 10, three films and data](sheet/WEATHER.md). Twelve sites, 2,400 attempted taps per sheet over 1,200 s, four loosely timed pairs versus cyclic shifts of the partners. No new dynamics. Across three matched pairs the biggest difference in the stored fields at minute intervals came at minute four. By minute twenty at least 98.9% of cells three or more cells from the boundary had reached minimum q in every sheet. The rim still carried waves. Boundary loss explains why most rim cells never wrote. All six went quiet within 0.39 s of cut-off.

Follow-up on a copy after 180 s. Forty separate central waves with fuel restored between trials reduced mean q 4.4 to 13 times as much as on fresh sheets. Rearranging q within square rings preserved strong writing but reduced first-wave corner timing spread in all three trials. No second stimulus needed for writing. The dependence on simulation step deserves a matched-seed check.

## 2026-12-29 · One collision

[Study 11 and three films](sheet/SEED.md). Two simultaneous taps versus separate taps and fresh controls. The original prediction failed. After 32 isolated waves the extra change in q at the meeting line was greater for crossing or diagonal waves than for waves along it. Little change in the difference six to twelve cells away. A later wave down the line gained 81–183 ms on average after crossing versus 41–71 ms after travelling along it. Two seeds at 10 ms and one repeated at 5 ms, eight diagnostic reads per map. Open question about off-centre collisions and direction reversal.

## 2026-12-29 · Curved traces and pulse pairs

[Study 12](sheet/CURVE.md). A 1.1 s delay bent the mark. Crossings from either side strengthened the curved strip relative to separate taps. A flat probe showed no clear focus. A second tap after 5.6 s always produced local light but sometimes failed remotely. In all 47 of 72 matched comparisons with different remote outcomes, swapping only the initial q of the launch site exchanged both outcomes. The favourable history reversed between seeds. Two seeds and one finer rerun, with eight reads per field.

## 2026-12-29 · Downstream transmission

[Study 13](sheet/PASS.md). A rested threshold band changed arrival time without switching. Hold recovering fuel fixed and change only learned q in rows 15–25. Of 99 matched comparisons across delays, 31 passed only with training and none only without. Experiencing the histories sequentially on new seeds gave 7/12 versus 0/12 at 4.2 s. The exterior was restored. Intact controls failed before entry. No extra cell mechanism.

## 2026-12-29 · A one-cell relay

[Study 14](sheet/QUIET.md). A wave prepares cells to accept taps without emitting light. Tap three rows in its wake and a second wave stops. Spare one cell and the wave reappears downstream in all eight checks. Identical entry, no resets, no q difference at launch. Recovery removes the obstacle. Previous traffic advanced passage in the 10 ms tests but that shift did not survive the 5 ms check at the sampled intervals.

## 2026-12-29 · Silent strips from a travelling wave

[Study 15](sheet/SHADOW.md). Ten opposed pairs followed by three identical central taps spaced 4.8 s apart. The middle wave ignites two strips without emission. Across seven runs, 20 of 321 silent cell observations emit after tap three, rising to 321 on diagnostic copies with fuel restored only there. Prior training rotates the third front. Refuelling sometimes prevents remote arrivals. A 4.5 s gap gave ambiguous launches and overlap.

## 2026-12-29 · Thirty taps

[Study 16](sheet/RHYTHM.md). With 3.2 s inputs an omission permits the next wave. At 4.5 s two equidistant sites show different rates that swap with the orientation of earlier training, including with ±100 ms jitter and the finer step. Seed 2203 at 10 ms, 5.6 s intervals, gave 52 centre returns after the final window and went dark 311.09 s after the last tap. Omit tap 15 and it went dark after 23.42 s. No long response in that seed at 5 ms. The continuing rhythm was slower than the input.

## 2026-12-29 · One extra tap

[Study 17](sheet/TURN.md). The 2203 spiral survived all 72 early taps for 24 s. One centre tap silenced the next centre emission and preserved the following arrival to within 10 ms in 12 matched future-noise checks. A late tap bought one turn in one trajectory but failed to replicate. No restart in 30 attempts after extinction. Different input histories mostly changed survival. No convincing evidence of two stable tempos.

## 2026-12-29 · Tapping just before re-ignition

[Study 18](sheet/PHASE.md) and [predictions](sheet/PHASE_PLAN.md). Seed 2203, 10 ms, one-shot fuel trigger at the centre of the moving spiral. At 40% the centre missed its beat. At 42% it lit early with little effect elsewhere. At 48% it changed hundreds of other arrivals. The fresh-sheet timing test also worked at 5 ms. On the spiral the 48% tap delayed a detector ten cells away in 12 matched future streams. Suppressing premature ignitions on the detector side reduced the delay. Swapping q fields after the first pass preserved most of it. One stored difference nevertheless caused many further q changes. The test originally counted beyond radius six, then excluded the full square support of direct light.

The detector lost 15 of 108 flashes over nine windows. A diagnostic veto of ignitions below 20% fuel at this one cell recovered ten. Ignoring just one tick recovered none in aggregate. A separate disc near the edge stopped the rotation in all eight fresh streams at one particular time. This is still one spiral history.

## 2026-12-30 · Erasing the original mark

[Study 19](sheet/OFFSPRING.md) and [predictions](sheet/OFFSPRING_PLAN.md). One collision and 32 diagonal waves with full natural recovery. Compared continuing learning, frozen collision and virgin learning. After erasing every original site on both learning sheets the central read saved 49.4 ms on average in six 10 ms histories and 8.3 ms in two 5 ms repeats. The light footprints of scattered marks covered nearly the entire sheet. Isolating the central strip exposed a downstream difference that reversed with the input side. The distant timing effect had inconsistent sign. One upstream column showed more writing, but its timing advantage over the opposite column failed in two new histories. No self-copying demonstrated.

## 2026-12-30 · Five generations of writing and erasure

[Study 20](sheet/GENERATIONS.md) and [predictions](sheet/GENERATIONS_PLAN.md). Erase the union of both parent maps after each block, keeping only writes at previously blank sites. With eight waves after G1, mean central savings fell from 49.4 ms to 11.1 ms in G2 and zero in G5. With 32 throughout, four 10 ms histories saved 210.8 ms in G2, including 174.2 ms when only the original footprint was retained. Those sites were blank after G1. One 5 ms repeat saved just 8.3 ms in G2. Sustained exposure drove much of the interior to the q floor at 10 ms. No consistent central advantage by G4. A fixed checkerboard control also showed a transient G2 increase with 32 waves.

## 2026-12-30 · Reversing the learned direction

[Study 21](sheet/REVERSAL.md) and [predictions](sheet/REVERSAL_PLAN.md). A signed update around 4.5 left the old line reinforcing itself. Raising the light criterion with the existing mark (slope 25) gave a stored crossover after three conflicting examples at 10 ms and four or five at 5 ms. Frozen travel times switched after 3–5 and 5–6 lessons respectively. Ten alternating blocks on 3102 gave the latest axis a 200–300 ms lead. A fixed 25% loss per qualifying event plus positive writing also switched, and survived four isolated waves better. The 120 s passive half-life was too slow, but 25% passive loss per 15 s also switched. No change to prior studies or extra cell variables.

## 2026-12-31 · Where does contradictory evidence arrive?

[Study 22](sheet/SELECTIVE.md) · [Plan and controls](sheet/SELECTIVE_PLAN.md)

With the Study 21 map frozen, 365 of 396 observations on the old line had identical incoming light histories up to the update for paired waves and the nearer single. We varied the fraction lost on weak events. Zero loss hindered reversal and 25% rapidly washed out the old mark. We chose 5% on weak events and kept 25% on bright ones. Uniform 5% failed to switch in twelve pairs.

Across six confirmation histories at 10 and 5 ms, twelve pairs switched the faster axis and 24 alternating taps left the original axis faster. At 10 ms the old strip retained 51% after pairs and 49% after twelve singles. Exchanging only the new strip including the intersection flipped all twelve diagnostic comparisons. Repeated reads with learning active still eroded the old line. The experimenter supplied the contacts, timing, diagnostic swaps and comparison of separate probe times. The cells used local light and q alone at the rising flame crossing.

## 2026-12-31 · One tap and four observation points

[Study 23](sheet/COMMON.md) · [Plan and controls](sheet/COMMON_PLAN.md)

One central tap on a recovered Study 22 sheet, with learning on, reached every cell. At radius 14 a single line led by 256 ms on average, with both ends ahead of both alternatives in 18/18. Transposing q reversed the advantage. After perpendicular pairs the new axis led by only 56 ms. No exclusive route emerged.

At 1.20–1.30 s all 18 first-line runs showed just the intended pair of observation cells emitting among the four. The midpoint worked on all 30 fresh centred read streams but only 8/30 after conflicting pairs. On entirely new training runs, the fixed time worked at centre in 8/8 and one cell away in 16/16, falling to 7/16 two cells away. The observation time and sites were external. No new cell mechanism was added.
