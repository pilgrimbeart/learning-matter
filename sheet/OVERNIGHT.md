# How an earlier wave decides whether a later one travels

A sheet of identical excitable cells remembered which of two inputs came first. We could read the answer from three other points around its edge. The simplest explanation uses two different memories. A lasting change in wave speed determines when the wave arrives. The fuel remaining in a cell determines whether the next input can start a wave.

## Four responses to the same test

![Five contacts and four training histories](confirm.gif)

The circles at the top and bottom mark the two training sites. Give each four strikes. Change only the timing. After recovery, strike the left midpoint. About 12.1 seconds later, strike the two yellow sites on the right together. The measured output is which right sites launch a wave within one second. The lower panels show actual flame.

| Training | Upper launches | Lower launches | Correct first reads |
|---|---|---|---|
| Fully recovered between individual strikes | No | No | 5/5 |
| South leads by about 1.6 s | Yes | No | 5/5 |
| Almost together | Yes | Yes | 5/5 |
| North leads by about 1.6 s | No | Yes | 5/5 |

All 20 sheets retained the expected response across three successive tests while writing remained enabled. That is 20 histories across five matched seeds, not 60 independent trials. All eight training strikes, the selected sites, the test delay and the readout criterion were supplied. No cell knows the order, a coordinate, an answer or a target. The test itself is an active stimulus. The sheet does not announce a choice unaided.

For an isolated launch we score whether the neighbour one cell inward fires within one second. Across the 60 reads, successful sites reached it in 0.36–0.555 s. A wave from the other site could reach a failed site later, first at 2.66 s or more. With neither launch there was no arrival. The far-edge cells' emission threshold q was 0.30 in every test. They did not have to store the answer locally.

[Confirmation data](confirm.csv) · [Code](confirm.py). Seed 701 is shown. Fresh seeds 701, 719, 733, 743 and 757. The last uses a 2.5 ms step, the others 5 ms. The nominal training delays have independent uniform offsets within ±0.1 s per pair. The read gaps were drawn uniformly from 12.0 to 12.2 s, actual 12.005–12.18. We did not measure capacity or establish that arbitrary delays can be recognised.

## Changing the size

![Fixed and travel-adjusted delay across two sheet sizes](sizes.gif)

With the original test delay the 61 × 61 sheets always answered both, and the 101 × 101 sheets always answered neither. Travel was so short or so long that the two sites had both recovered enough, or neither had. The distinction disappeared.

We then adjusted the test interval by the extra distance divided by the previously measured speed of 12.3 cells/s. The result was 10.475 s and 13.725 s respectively after rounding. All 24 histories then gave their predicted response. The cell dynamics were unchanged. The apparatus still supplied size-dependent timing. No general size independence has been demonstrated.

[Size trials](sizes.csv) with seeds 953, 967 and 983 (2.5 ms), showing 953. Sites remain at 35% and 65% of the right edge. The training lag was scaled in both comparisons by width relative to the original 80-cell traversal, without jitter. The two test delays were applied to independent copies after identical training.

## What was supplied

All studies here use the existing 81 × 81 sheet, with fuel, flame and one tunable scalar q. q starts at 0.30. A cell emits local light as flame crosses a ramp from q − 0.02 to q + 0.02. On rising through flame 0.30 the fast learning rule reduces q by 0.01 times the excess of incident light above 4.5, with a floor at 0.22. It never increases q. No additional transmitted channel, cell state or target signal was introduced. A strike is an external request to ignite a cell with enough fuel. It can fail to start a travelling wave.

The simulation uses a numerical time step, independent 80% cell updates, and ±1% emitted light noise. Times are simulated seconds. We supplied external stimulus times. Between independent training episodes the sheet recovers fully. When all flame is zero the code advances fuel alone until saturated. The cells receive no marker of that boundary. Some diagnostic controls freeze writing, reset part of q, or substitute one fuel value. They are labelled below. Unless stated otherwise, stored-change maps brighten from no change to a decrease of 0.08. All measurement windows belong to the observer.

## Why an earlier arrival can start another wave

![A pulse from the other end reads a learned strip](live_return.gif)

Four simultaneous pairs at (40,18) and (40,62) write a horizontal fast strip. The earlier the first wave reaches the opposite edge, the more time that edge has to recover before the second strike. At the 12.1 s test gap the first wave arrived in 6.14 s on average after vertical pairing and 6.84 s on blank copies. Mean fuel at the opposite edge was 0.706 and 0.607 respectively.

In [four fresh seeds](live_return.csv) all 16 vertical-pair probes produced a return to the original edge. None of the 48 probes with perpendicular training, separated inputs or no training did. Each seed and condition had four tests, with gaps of 11.95, 12.1 and 12.25 s plus a reversed 12.1 s trial. Seed 401 is shown. Learning remained active. This experiment used a different geometry from the four-response test.

![Local fuel intervention](fuel.gif)

Exchange just the target cell's fuel between the trained and blank sheets before the second strike. The result reversed in all four seeds. Exchanging only the five immediate neighbours at the boundary preserved the original result. This intervention identifies a causal role for one cell's fuel without modifying the equations. [Data](fuel.csv).

![Passive readout over an untouched launch region](return_wave.gif)

For this diagnostic, q was reset in the first and last nine columns and frozen, keeping old writing out of coupling range of either input. All three seeds agreed. At 11.4 s none returned a wave. At 12.1 s only the aligned strip did. At 12.9 s all returned one. The effect needs timing in a suitable range. [Data](return_wave.csv).

![A train crosses the strip from outside](travel.gif)

The lead can also be measured without a second input on the right. Send eight left-edge plane waves every six seconds. At x=72 on the middle row all eight arrived in every condition. The aligned strip advanced arrival more than the transposed strip. This changed timing but did not by itself create a new outgoing pulse. [Data](travel.csv).

## How training time chooses the route

![Three independent rows probed after delayed training](routes.gif)

North and south inputs on the perimeter send out expanding fronts. Their meeting locus bends when one starts earlier. For one pair, none of the tested routes sent a wave back. After four pairs the earliest arrival followed the predicted row in all nine trained cases, but more than one row could pass. Each row represents a separate read on a copy. [Data](routes.csv).

![Both right sites receive the same input](options.gif)

Now stimulate both right sites together. A single left input at mid-height gave all four predicted outcomes in the exploratory trials. Launching from two points on the left instead gave two unexpected double launches out of twelve tests. Geometry matters. This exploratory comparison preceded the fresh, equal-exposure test at the top. [Data](options.csv).

## Timing as a switch

![Fixed sheets under regular and delayed edge inputs](switch.gif)

Alternate left and right point strikes, one every 12.1 s. The first pulse reaches the other edge late enough to prevent the next launch. The following strike at the original edge succeeds. All cells have fixed q=0.30. There is no learning here.

Move just the fourth event 0.9 s later. Its site has enough fuel to start a wave back. Now the next left input fails. All subsequent timings return to their original schedule but the direction has reversed. Delay the ninth event by 0.9 s to reverse it again. The gold entries identify the delayed inputs. Arrows are based on the order of local emission at two sites, x=20 and x=60 on the centre row.

All three seeds agreed for twelve events, including independent jitter of up to 0.1 s in the two-switch condition. In the pause control a 15 s interruption before event seven allowed the suppressed side to recover and win. This is a driven state, with no evidence it persists in silence. [Timing trials](switch.csv).

![Effect of omitting a stimulus and of earlier training](alternate.gif)

Omitting the fifth input instead of delaying an event also reverses the direction. The final panel illustrates a failure of the simple alternating model after training. The first two inputs often pass, then one fails. A wave launched from partly recovered material takes longer to arrive, changing the next site's recovery interval. [Omission trials](alternate.csv).

## What the apparent third pulse was

![A centre close-up distinguishes ignition and emission](echoes.gif)

An ignition sets the local flame to 0.12. To emit it must subsequently exceed q − 0.02. After two inputs 4.8 s apart, 65, 68 and 67 cells in the three trials ignited a third time. None of those third ignitions lit up. All were near the source, with third peak flame at most 0.142, below even the lowest possible emission onset of 0.20. Residual incident light could ignite a recovering cell but it lacked fuel to communicate. At 5.6 s no cell ignited a third time. This corrects the interpretation of the prior counts. [Counts](echoes.csv).

## When the material keeps going

![Eight inputs at four different intervals](rhythm.gif)

Train a fast horizontal strip, then drive the middle eight times. A reset control receives exactly the same train. The top and bottom panels have learning enabled. At 3.2 s spacing only the first pulse escaped. At 6.4 s all eight reached the four cardinal probes, each 25 cells away. At 4.8 s the trained centre emitted eight times but each probe received six. The blank produced only one. At 5.6 s a surprise occurred. [Train results](rhythm.csv).

![Flame and changes in the material under identical central stimulation](growth.gif)

The last of eight strikes was at 39.2 s. Seed 73 was still active after another 82 s, with 21 emission onsets at the centre. Seed 97 died after 26.665 s and seed 11 after 12.45 s. The movie includes two additional histories to show the range of outcomes and the evolving q field. Seed 331 produced a pronounced northward branch. Seed 313 stopped. Inputs, the initial paired training geometry and the q rule were the same.

![Controls for activity continuing after the stimulus](after.gif)

Across six histories including two from exploration, 3/6 intact and 4/6 with further learning disabled were active 45 s after the last strike. In the timing perturbation condition 4/6 were active. With no learned field, only the trained centre retained, only the centre reset, or only four inputs, none of six was still active at the cutoff. The one cell that sufficed for a doublet did not suffice here. The result is variable, and continuing activity at a cutoff does not establish indefinite persistence. [Trials](after.csv).

We checked for rotation by calculating the local temporal phase over six-second windows, then summing phase differences around closed loops. In seed 73 with learning disabled after training, two oppositely winding pairs were present at 54 s. In the last three windows a remaining pair near (51,34) and (61,45) had opposite signs. This supports local re-entry rather than an independently oscillating cell. The [winding detector](cores.csv) can miss short-lived or boundary structures.

## The new writing changes future travel

![Fresh pulses on copies of the early and late q fields](branches.gif)

Keep a snapshot 10 s after the last strike and another 45 s after. Give both the same fresh fuel and central strike. These are observer interventions, not a way for a sheet to stop itself. The third copy allows late changes only in the central band of rows 31–49.

For seed 331 the mean north arrival advanced by 573 ms, the south by 66 ms. Removing late changes outside the band lost 281 ms of the northern advance. The effect was much smaller in other trials, including no change in seed 313. The half with more new writing was not always faster. Total writing is an inadequate predictor by itself. [Measurements](branches.csv).

## Does the position of a second memory matter?

![Reading the displaced mark with a doublet](chain.gif)

Earlier paired inputs on the left shifted where a later pair wrote a mark, from about x=36 to x=39. Probe the two columns at y=30 and 50 with 5.6 s doublets. After three intermediate pairings all six shifted-site tests with earlier paired history sent a second glow to all four cardinal probes at radius 15. No shifted-site test succeeded on the empty or separated controls. With one intermediate pairing it worked in only two of six paired-history tests. [Results](chain.csv).

![Keep or remove only a segment of the original path](chain_check.gif)

In three new seeds the isolated old lane in x=10–26 and y=37–43 sufficed for the effect, even though all old writing at the intermediate sources and the later read sites had been removed. Cutting only the lane did not reliably abolish it. The displayed seed 211 is a counterexample to necessity. With the original history but no intermediate pairings none passed at x=39. A wider 5.8 s gap let two of three blank controls through at the shifted location. Timing and the surrounding field both matter. [Controls](chain_check.csv).

## When one wave writes between two memories

![Earlier tracks and incremental writing from just one pulse](fork.gif)

Alternate the sign of a 1.6 s lag across eight pairs of north and south strikes. This writes two curved fast tracks. A single strike at the left midpoint produces two advancing lobes, one on each track. Where they converge they change the speed of cells between the tracks. No third track was painted. The last row shows the final incremental writing, held still for comparison. The last column resets the middle seven rows before the strike.

In a region chosen before the run, x=50–75 and y=37–43, 30–37 cells changed by more than 0.001 in the two-track case. With either single order or no training the range was 0–6. Starting with the opposite order gave 34–40. This is writing by a single spreading front whose shape depends on its history. [Single-pulse data](fork.csv).

![Repeated probes leave a third track](paths.gif)

After eight single launches the new track was conspicuous, yet the original two lobes still led the centre. Restoring just rows 37–43 to their prior q values delayed a fresh probe near (70,40) by only 16–23 ms across the three upper-first cases. With the new middle changes transplanted alone to a blank sheet the effect was 443–587 ms. The two outer routes can dominate the timing even with a substantial new mark between them. [Probe data](paths.csv).

![A doublet probes the new central mark at one fixed position](third.gif)

In a second control, remove all prior centre-band changes in each copy. Preserve just the upper half, just the lower, both or neither. Both halves together generated at least 3.8 times as much new writing in the window as the two halves separately added together, across six cases. The comparison measures local q changes, not emitted energy.

The direct read was less reliable. In a separate test, give the intact field eight single left launches, then stimulate (60,40) twice with a 5.4 s gap. Four of six two-track histories sent a second signal to all four cardinal probes, compared with zero of nine single-order or empty controls. No pre-test copy did so before the eight launches. This is a reason to investigate the geometry, not a dependable logic gate. [Control data](third.csv).

## Random rain

![Unstructured strikes on blank material](rain.gif)

Pick times and locations uniformly over 96 seconds, with no designed pairings. Each column uses the same proposed strikes on a fixed sheet and on a sheet with learning enabled. Whether a cell accepts an input depends on its state. A history of 480 attempted strikes left visible ridges and some saturated cells. None of the 18 simulations remained active more than 6.5 s after the end of the input window. [Raw trials](rain.csv).

![Effect of rearranging the same q values](texture.gif)

We tested whether the pattern affects travel. Keep the centre unchanged. Compare the learned sheet with three permutations of the other cells, the transposed sheet, and a field at the off-centre mean. Launch from the rested centre. Measure the lead over a uniform untrained copy in 16 sectors at radius 34.

| Seed | Original timing spread | Shuffled spread | Correlation after transposition |
|---|---:|---:|---:|
| 901 | 109 ms | 21–23 ms | 0.991 |
| 907 | 194 ms | 24–36 ms | 0.995 |
| 929 | 101 ms | 27–35 ms | 0.987 |

Spread means the standard deviation of sector mean leads. The pattern of early and late arrivals followed the transpose, even with a new spatial relationship to the noise. All three original sheets also gave a larger mean lead than any corresponding shuffle. This shows spatial organisation affects later travel. It does not show that the extra speed helps with a task. [Data](texture.csv).

## Reproduce the experiments

In this directory install the dependencies with `python3 -m pip install -r requirements.txt`. Run `python3 check_overnight.py` to check the supplied results and animations, or `python3 reproduce_overnight.py` to run the studies in dependency order, replace result files, regenerate the GIFs and run the checks. The simulations use one pool of up to five workers at a time. Allow about 1 GB of working space for intermediate arrays. No network service or GPU is needed to run them once the dependencies are installed.

All studies use zero-based (x,y) coordinates with the origin at top left. Time steps are 5 ms unless stated. Stored q is fixed during timing-only probes. A probe glow denotes entry into the emission ramp. An ignition reports the cell starting to burn, regardless of its light. A return in the edge experiments requires the original source to glow again. Local two-option tests use the inward neighbour criterion stated above. These definitions are deliberately different.

## Trial details

- `echoes.py`, `chain.py`, `rhythm.py`, `travel.py` and `return_wave.py` use seeds 11, 73 and 97 (2.5 ms). Movies show 11. The learned strip uses four paired strikes at (40,18) and (40,62). Read noise offsets for echoes, rhythm, travel and return are 30000, 50000, 60000 and 81000. Plane tests reset columns 0–8. The 5.6 s rhythm runs are observed for up to 82 s beyond the last stimulus and the others 18 s. In the first analysis a floating-point stopping comparison could omit the last strike on an inactive sheet. The affected interval was rerun with integer indices.
- `chain.py` and `chain_check.py` use old pairs at (18,18) and (18,62) followed by new pairs at (3,40) and (69,40). The early writing is fully recovered before the second experience. Probe columns 36 and 39 at y=30 and 50. Additional checks at y=30 use 211, 317 and 439 (2.5 ms), showing 211. Writing noise adds 20000 to seed and read noise adds 40000 + x + 100y.
- `after.py`, `cores.py` and `branches.py` use 73, 97 (2.5 ms), 301, 313, 331 and 347. Actual drive times run from 0 to 39.2 s, except the four-input condition ending at 16.8 s. The jitter condition shifts intermediate events by −0.1, +0.1, +0.1, −0.1, +0.1 and −0.1 s. The winding check uses the first harmonic over 30 frames sampled at 200 ms, spatial Gaussian smoothing of one cell, and matching signed phase winding on a pixel loop and a larger 11-cell square. Later timing probes add 70000 to the seed. The q snapshots in the branch experiment were recreated by exact replay and checked against the original terminal arrays.
- `live_return.py` and `fuel.py` use 401, 409, 421 (2.5 ms) and 431. Probe seeds add 91000. `alternate.py` uses the first three with offset 105000. Movies show 401. `switch.py` uses 509, 521 and 541 (2.5 ms), showing 509. Times with jitter add independent uniform offsets within ±0.1 s to events 2–12 with jitter seed offset 17.
- `routes.py` and `options.py` use 601, 613 and 631 (2.5 ms), showing 601. Training sites are (40,0) and (40,80), signed delay positive when north leads. Readout sites lie on the two vertical edges. Separate row tests add 120000 + row to the seed. Simultaneous tests add 140000. `confirm.py` uses a single continuous random stream per history with timing draws from seed + 350000. North and south are alternated after full recovery for the separate control. The returned q values are checked at each right-hand stimulus.
- `fork.py`, `paths.py` and `third.py` use 811, 823 and 839 (2.5 ms), showing 811. Upper training means south leads, and lower means north leads. The two-order case starts with south leading. A left strike is at (0,40). Repeated left launches add 160000 to the seed. Timing probes add 200000. The final doublet uses the chain probe with coordinates (60,40).
- `rain.py` and `texture.py` use 901, 907 and 929 (2.5 ms), showing 901. Random strikes use seed + 130000, identical subsets of 12, 96 or 480 events before time sorting. Read noise adds 140000. Permutations use seed + 250000. The fixed control receives the same inputs in the same order. No special stimulus was added to the learned copies.

The movie scripts render sampled simulation frames. The q maps are stored fields or observer differences. Extra labels and timing measurements do not feed back into the dynamics. For pre-run predictions and intervening decisions see the project notebook.
