# Lab notebook

## Where it stands

Separating confidence from the learned slow-wave amplitude let the same rule pass at 12 and 16 ms. It keeps a supplied ±12% tolerance. Attempts to learn the width lost nearby direction. Moving the neighbour to the other side and switching to a farther destination still expose limits. See the [latest results](#2026-12-27--learned-window-results) and [open questions](QUESTIONS.md).

## 2026-12-26 — Starting point

We separated association from navigation, action and reward so that we can vary the evidence a material receives and probe what it retains. The four contacts are experimental labels. They imply no particular geometry or internal organisation.

## 2026-12-26 — First run, before simulation

Use [proposal 1 and its apparatus](INVENTIONS.md) unchanged except for numerical discretisation. Round continuous event times to the nearest 1/3 ms tick. Read m at tick start and integrate writing exactly for constant arrivals over that tick. Predict 39 successful transmissions, excess clockwise writing at 14–16 after one pair, and all eight positive margins per order by 64 episodes. Expect the interior reset to destroy direction and the contact reset to preserve it. Check fixed spread, doubled gain and additive and interacting echoes first. Treat the two waits and cleared state as a single family of 48 final means, with 50,000 percentile bootstrap draws (PCG64 seed 900). Use exploration first. Check amplitude and onset noise and lag sensitivity on exploration schedules. Preserve the confirmation set until the implementation passes diagnostics.

Exploration passed (minimum lower bound 0.02253 activity·ms). A training trace overflow crashed the initial batch. Disabled trace writes outside probes and reran from blank. Check rotation by 7 and reflection about site 0 on exploration seed 0. Expect exact memory equivariance. Compare erasing 14–16 with 7–9 measured from the earlier contact in either order. Keep the original confirmation test and parameters.

## 2026-12-26 — Results and reproduction

From the `ring/` directory with Python 3.12.3 on Linux, run

```sh
python3 -m venv .venv
.venv/bin/pip install numpy==2.5.5 ziglang==0.17.1
.venv/bin/python -m ziglang c++ -O3 -shared -fPIC ring.cpp -o ring.so
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiment.py explore stress confirm
```

With no arguments the script runs diagnostic assertions only. The local rule lives in ring.cpp. Python supplies the apparatus, including sorting injections and adding a common 2 ms time offset to allow for jitter. The [original protocol](INVENTIONS.md) gives units, parameters and seeds. In stress runs only training pulses vary. PCG64 seeded with [schedule seed, 1] draws jitter then amplitude errors in A,B,D,C order before swapping A and B. Errors stay with episode slots when shuffling. The lag sweep shifts D along with B.

Fixed propagation failed growth. Uniform doubling failed selectivity. Silent subtraction cancelled a synthetic exponential echo (10 ms decay). Making that echo multiply the A to B trace passed raw margins until clearing. In the actual simulations queues emptied within 59 ms of the final pulse in confirmation. No local variable evolves in silence once queues empty. Thus both waits and clearing give exactly the same state and zero silent traces. We compute them once. Permanent retention in silence follows from the supplied rule.

One pulse travelled 39 links. At 12 ms the pair wrote excess clockwise memory of 0.0310, 0.0899 and 0.0308 at sites 14–16 compared with isolated pulses. No reverse excess appeared. At 16 ms the same values moved three sites. Rotation and reflection checks passed.

Confirmation means in activity·ms across 128 schedules follow. Each row gives the response in the trained direction minus the indicated comparator. The last columns subtract the same margin after shuffling.

| Comparator | A first | B first | A first less shuffle | B first less shuffle |
|---|---:|---:|---:|---:|
| Blank | .1584 | .1566 | .0386 | .0376 |
| Other destination | .0466 | .0435 | .0416 | .0392 |
| Other source | .0427 | .0394 | .0379 | .0370 |
| Reverse | .0993 | .0951 | .0887 | .0883 |

Smallest simultaneous lower bound was .03018. Blank adjacent response was 1.5047. The fixed A to B minus B to A contrast grew from zero to +.0331, +.0781, +.0993 after 8, 32, 64 episodes with A first and to −.0331, −.0773, −.0951 with B first.

| Memory erased after 64 | A first trained direction margin | B first trained direction margin |
|---|---:|---:|
| Within two sites of contacts | .0940 | .0905 |
| Outside those neighbourhoods | .0011 | .0006 |
| Within two sites of arc midpoints | .0673 | .0637 |
| Outside midpoint neighbourhoods | .0270 | .0265 |
| Sites 14–16 from earlier towards later | .0060 | .0026 |
| Sites 7–9 instead | .0998 | .0962 |

A slow probe loses less amplitude crossing the trained patch. The designer supplied directional storage and two speeds. Experience selected the location and direction. Contact changes alone failed to reproduce the effect.

On exploration seeds, amplitude noise, onset jitter and both together passed, with minimum bounds .02286, .04368 and .04393. Jitter increased direction, possibly by spreading writing across more sites before saturation. Only 9, 12, 15, 18 and 21 ms passed in the lag sweep. Below 8 ms both wave assignments can meet, while beyond 24 ms even the slow leading edge has passed the second contact. Stress bounds are descriptive across settings.

Individual trials are regenerated under results/*.npz. Axes start with seed, condition (paired, shuffled, reversed, reversed shuffled), stage (0, 8, 32, 64 then six resets in table order, or only 64 for stress). Memory adds site and direction (clockwise first), tail gives ms after pulse end, traces and silent add source, tick and destination in A,B,D,C contact order. Scores omit condition and append training order and eight margins (table rows raw then shuffle-adjusted). Lower stores flattened final bounds in that order.

## 2026-12-26 — Viewer check, before replay

Predict a browser implementation with the same tick order will match stored seed 1000 memory and probe traces within 1e-10 absolute error at 0, 8, 32 and 64 episodes for both orders and their shuffles. Check the isolated pair at 16 ms after A onset for writing near site 15. Playback speed must affect only rendering.

The offline viewer passed the planned comparison. Run `.venv/bin/pip install playwright`, `.venv/bin/playwright install chromium --only-shell` and `.venv/bin/python check_viewer.py` after generating confirm.npz. The browser test also checks playback, reset memory, probe return, rewind and mobile width. Visual inspection caught a mismatched speed option that stalled slow playback. Corrected it and checked that the clock advances. The embedded schedules use the first two arms of schedule(1000, 12, "") sorted by rounded onset tick, with A and B swapped in the browser for reverse trials. Only rendering skips ticks at high speeds.

## 2026-12-26 — Continuous trains, delay variation and jitter, before trials

Predict positive final margins in both orders without episode boundaries and under fixed link disorder. Expect the largest paired excess on the short arc near 15 sites from the earlier contact, and erasing 14–16 to reduce direction more than 7–9. Use the original four arms, blank, quiet checks, 60 ms probes and 48-way bounds per setting. Primary comparison is continuous at 12 ms with original ticks. Draw 64 independent uniform times per train on 17,920 ms (Poisson conditioned on count), copy A to B plus lag, and replace A's copy with an independent matched-count draw for shuffled B. Use independent C and D, D offset by lag. Swap A and B including perturbations for reverse. Check 6 and 18 ms, onset jitter and combined noise. Expect 6 ms to fail direction.

For transit tests draw one independent uniform multiplier 0.95–1.05 per undirected edge shared by both speeds and all arms including probes. Round each delay to nearest tick. Compare 3, 60 and 120 ticks/ms without disorder and 60 vs 120 with disorder on seeds 0–7. Run 32 exploratory schedules at 60 ticks/ms for disorder alone and with amplitude and onset noise, then fresh seeds 2000–2127 for continuous baseline and both disorder settings. Compare against original episodic schedules with disorder on seeds 0–31. Separate PCG64 streams [seed,2] schedules, [seed,1] pulse noise as before and [seed,3] links. Treat sensitivity comparisons as descriptive.

Jitter prediction on original episodic seeds 0–31 at 8, 32, 64 episodes: lower peak early but wider writing and larger late total from reduced saturation. Inspect mean clockwise memory on sites 10–20, sum, effective width (sum divided by peak) and direction. Compare against jitter shared by A and B to preserve relative timing. Repeat on new seeds 3000–3031.

### Additional controls before analysis of jitter

The independent B replacement keeps count but changes B's inter-pulse intervals. Repeat continuous training with a circular shift of B modulo 17,920 ms, offset uniform on the full interval (PCG64 [seed,4]), using seeds 2000–2127. Expect the same conclusion. For episodic jitter, transplant only the trained-direction memory at distances 10–20 from the no-jitter twin into each jittered ring, or only its shoulders (10–13 and 17–20), or only its centre (14–16). Predict the shoulders carry most of the late advantage. Pair by seed and order, include all 32 fresh jitter seeds. Measure both probe directions on copies.

## 2026-12-26 — Continuous and perturbed results

Rebuild ring.so with the command above because the native interface changed. Run the following after installing the same dependencies.

```sh
OPENBLAS_NUM_THREADS=1 .venv/bin/python followup.py explore confirm jitter circular
.venv/bin/python summarize.py
```

The revised simulator exactly matched saved seed 1000 final memories and traces in all four arms. It still uses the original local rule. Only the apparatus selects link factors and time resolution. Pulse errors are independent uniform ±1 ms onset and ±5% amplitude during training. Probes remain unit pulses. Saved NPZ axes match the first study through the training stages, with stage counts stored in stages. For continuous 8 and 32 counts we take the first n draws per train and sort by time, so these are matched subsets across the full duration, not chronological prefixes. Fine runs retain only the 64-count stage. The reset array holds direction by seed, order and erasure (14–16 then 7–9). Scores and bounds follow the original order.

Confirmation, 128 matched seeds at 12 ms. Direction is trained minus reverse in activity·ms. Erasure columns average the two orders. The last column is the smallest simultaneous lower bound across the original margins within each setting.

| Setting | A first | B first | Erase 14–16 | Erase 7–9 | Min bound |
|---|---:|---:|---:|---:|---:|
| Continuous | .09582 | .09637 | .00313 | .09677 | .08645 |
| Variable links | .09525 | .09563 | .00310 | .09617 | .08581 |
| Variable links and pulse errors | .11682 | .11684 | .02073 | .11723 | .10676 |
| Continuous with circular control | .09582 | .09637 | .00313 | .09677 | .08561 |

The last row reuses the same paired trials. Only the shuffle changes. The maximum training tail across these settings was 63.97 ms, so the two waits and clearing still agree exactly. Mean paired-minus-shuffled memory peaked at distance 15 in both orders throughout. The continuous unperturbed response grew by .17735 and .17829 from blank, with .09435 and .09511 more growth than shuffled. Equally distant unpaired destinations lost by .09595 and .09584, and alternative sources by .09427 and .09762.

Exploratory 6 ms pairing failed (mean directions −.00099 and −.00620). At 18 ms the minimum bound was .05059. Peak writing moved to site 20, consistent with a predicted meeting at 19.5. Erasing 14–16 there left direction essentially unchanged. Episodic training with variable links passed with minimum bound .02213. Over eight matched continuous seeds, mean absolute direction change was .000692 from 3 to 60 ticks/ms and .000041 from 60 to 120. With disorder the latter was .000141. Delay rounding means fast hops have only three possible durations at 60 ticks/ms. This checks sensitivity of the result, without establishing exact continuous-time dynamics.

### Why timing error helps here

Fresh episodic seeds 3000–3031, averaging both orders. Width is the effective number of sites at peak strength over distances 10–20. Memory is dimensionless.

| Episodes | Timing | Peak | Sum | Width | Direction |
|---|---|---:|---:|---:|---:|
| 8 | Fixed | .543 | 1.064 | 1.96 | .03350 |
| 8 | Independent jitter | .407 | 1.038 | 2.58 | .03273 |
| 32 | Fixed | .960 | 2.515 | 2.62 | .07811 |
| 32 | Independent jitter | .891 | 2.762 | 3.10 | .08739 |
| 64 | Fixed | .999 | 3.280 | 3.28 | .09797 |
| 64 | Independent jitter | .988 | 3.785 | 3.83 | .11789 |
| 64 | Shared pair jitter | .999 | 3.274 | 3.28 | .09815 |

Moving both pulses together left the relative lag fixed and barely changed direction. Independent errors moved meetings around. Early writing spread out with little total benefit. Later the fixed centre approached saturation, where the supplied (1 − m) factor limits further writing. Replacing trained-direction memory with the fixed twin's values at 10–20 removed .01919 of the .01992 advantage. Replacing only 10–13 and 17–20 removed .01817, about 91%, and only 14–16 removed .00104. These nonlinear interventions need not add exactly. This explains the benefit for the tested jitter range and training duration.

## 2026-12-26 — Scalar readout prediction

Use proposal 3 unchanged. Integrate synchronously by forward Euler, 10, 20 and 40 steps/ms, starting from blank or an imposed linear m from 0 to 1 at sites 1–23 (and its reflection). Probe with 2 ms rectangles of height 0.5, 1, 2 at A and B. Expect a smaller A to B integral on the rising ramp, and an exact sign flip under reflection. Measure 60 ms integrals with writing, also with writing frozen as a diagnostic. Check range over 500 ms (peak above 1e-10), peak at B, and remaining activity and trace. No ramp result counts as learning.

Scalar diagnostic reached the antipode at every strength. At 40 steps/ms the unit blank B integral was 14.969 and rising ramp direction −1.572 (−1.560 frozen). Reflection flipped the sign. Unexpectedly some activity still reached .350 at 500 ms across the diagnostic batch. Before judging learning, measure residuals and silent-subtracted probes at 500 and 2000 ms and after clearing. A positive readout on an imposed pattern does not imply useful writing. Predict broad saturation and failure of at least one margin after 64 episodes. Use original matched schedule, seed 0 first then 0–31, 10 steps/ms for screening, 20 for convergence on seeds 0–3. Test 32 fresh seeds 4000–4031, with and without ±1 ms and ±5% pulse noise, plus 18 ms lag. Inspect reflection of the trained interior at fixed endpoints on cleared copies.

### Follow-up predictions before running

Scalar seed 0 approached uniform m=1 at 64. Check 1, 2, 4, 8, 16, 32 episodes with identical schedules, 10 steps/ms on 0–31, 4000–4031, and 20 steps/ms on 0–3. Expect the loss of spatial differences to track saturation. Test all original signs on cleared memory; report early curves as exploratory.

For two-speed capacity use 64 events per contact on the continuous protocol with independent pair clocks (uniform draws over 17,920 ms). Three states per pair, forward, reversed by swapping the two trains, and unrelated by replacing the second train with independent uniform draws. Test all nine combinations for A,B and C,D. Expect positive growth, both selectivities and direction, each raw and relative to unpairing just that pair, for each order of the other pair. Define practical independence as retaining 80–120% of single-pair direction on average with simultaneous paired bounds for both limits. Erase the other pair's three predicted sites and check the first. Use PCG64 [seed,5,block] and [seed,6,block] for timing and perturbations. Explore seeds 0–31 then confirm 5000–5127. Repeat with ±1 ms onset and ±5% amplitude errors, and 18 ms lag on 0–31. Use the original quiet, probe and bootstrap protocol, one family per setting including both pairs, orders, margins and independence limits.

For switching, begin with A→B alone and add 64 events/contact from a new block, keeping A and all other independent draws matched across continued B, C, D or no predictor. Compare growth against the unpaired second block, remaining old direction and new minus old destination response. Expect A→C to acquire direction but fail to reliably displace B. D is opposite A at 48 links, outside blank range; test A→D separately including whether a quiet A probe even reaches D. For retention under unrelated traffic follow A→B with independent blocks up to 1, 4, 16 and 64 (64 pulses/contact/block). Expect declining direction as all memory approaches saturation. Stop each trial if queues fail to empty by 500 ms and record the censoring rather than silently clearing. Use the same seeds, timing and noise checks as capacity.

One-episode scalar direction differed between immediate clearing and the 500 ms wait even with negligible activity left at probe time. Hypothesis: the final pulse continues writing while it decays. Compare memory at pulse end and after waiting, and clear the 500 ms copy before probing it. Predict the latter matches the 500 ms silent-subtracted direction to within 1e-6 for unit drive, while the two memory profiles differ early.

## 2026-12-26 — Diffusion prediction before trials

Test proposal 2 as written with synchronous Euler, 16 steps/ms (positive update even at maximal outgoing flux), 32 on seed 0. First verify total mass after a blank pulse against the discrete loss equation, reflection and no writing with h replaced by a. Predict outward writing from isolated pulses, small positive paired-minus-shuffled signed drift on the intervening arc but reduced response at the trained destination due to its own outward flow. Expect growth to miss the original criterion, even if direction passes. Compare the original four matched arms at 12 and 72 ms, adding 60 ms to episode spacing at 72. Use original 240 ms probe, 2 s and 8 s waits and immediate clearing. Record peaks, integrals, signed profile, negated-memory probes. Screen seeds 0–7 at 64 episodes. If a necessary margin is consistently negative, check on fresh seeds 6000–6007 with and without training noise (±1 ms and ±5%); treat any positive result as exploratory pending a full run. Otherwise expand to original sample sizes. Controls for negation and sign use the same probe dynamics and cleared state.

### Before extending the retention check

The screen stopped around block 12. Replay the first failed block on each original exploratory seed with an 8 s observation window. Hypothesis: the slow channel now survives multiple laps. Compare the measured tail to a unit pulse with memory held fixed, estimating range from the product of successive slow gains until below .2. Record the larger directional product per lap. Continue blocks for this diagnostic only with up to 8 s quiet, checking direction and memory at block 16, 32 and 64 if still quiet. Confirm first-failure tails on seeds 5000–5127. Do not equate finite-window failure with perpetual circulation.

The antipode received a surprisingly large response after the D switch, yet B stayed stronger. At lag 12 ms the slow and opposing fast waves should meet at distance 21 on both arcs to D. Predict replacing the two 20–22 patches with the unpaired twin values reduces A→D and also A→B because the B probe route crosses the patch. Compare 7–9 replacements. Test paired switch contrasts with 50,000 bootstrap resamples (seed 900), two-sided simultaneous intervals for C and D growth vs unrelated, new direction, old direction and new minus old destination, over 128 schedules.

### Diffusion intervention prediction

On stored fresh cleared states at 12 and 72 ms, zero all incident bonds within two sites of every contact and separately the complementary bonds. Compare with equal-sized erasures centred at arc midpoints. If outward flow at the destination suppresses response, resetting contact regions should recover more absolute response than resetting midpoints. Also distinguish source-only and destination-only erasures. Expect destination erasure to help more. Use both training orders.

## 2026-12-26 — One local change, before trials

At the first 500 ms failure on 128 schedules the median larger slow gain product per lap was .787 and the median longer unit-pulse frozen range from A was 640.5 links. All first failures cleared within 1.899 s. With further traffic all 32 exploratory rings failed even an 8 s wait by block 14. A fixed attenuation floor might reduce circulation, but leaves persistent memory monotone. Test one separate activity-dependent loss rule without changing the original default.

Use dm/dt = s [(1 − m) f_opposite / (8 ms) − m / (64 ms)]. The new 64 ms scale is supplied, corresponding to about one e-fold loss over 64 passages of a half-height 2 ms slow pulse. Integrate exactly at constant arrivals. No loss in silence. Predict reduced initial direction, sustained quiet through 64 unrelated blocks, declining old direction, and a positive C minus B response after switching. D may still lose to B because of distance. Test against the original on identical capacity schedules. Check the original 8 joint conditions and equivalence bounds, switch contrasts and retention checkpoints with no parameter search. Explore 0–31 including lag and noise variants, then compare on fresh seeds 7000–7127. Use 32 fresh seeds for the extended 64-block test, all 128 through four unrelated blocks. Require quiet and positive direction under both orders for the first block, a positive simultaneous lower bound for C minus B after switching and decreased B direction vs continued training. Check D separately.

### Before the reuse and range tests

All 128 fresh activity-loss trials preferred C to B after switching, but none reached D. Check whether 64 unrelated blocks leave a reusable ring on the same extended 32 seeds (7000–7031) plus 32 untouched seeds (8000–8031). Expect new A→B direction within ±20% of the same block on blank, including under training noise on the untouched schedules. Compare against an unrelated final block. Use the same block generator, block 65, paired percentile bounds with .05/6 lower tails per setting on direction, direction less unrelated, both equivalence limits and both selectivities. Check readout range at D after switching with probe amplitude 1, 1.25, 1.5 and 2, paired against an unrelated second block. Predict an amplitude-dependent threshold. Stronger probes are a readout diagnostic only. Verify viewer switch replay against both native simulations on seed 7000.

## 2026-12-26 — Results for the other two proposals

### Scalar sensitivity

The imposed profile was readable but training failed. On fresh seeds the mean sensitivity after 500 ms rose from .145 at one episode to .575 at four, .864 at eight, .988 at sixteen and .999999989 at 64. Mean direction over orders was −.01242, −.01746, −.00490, −.00096 and effectively zero at those points. No tested checkpoint met all signs. The early direction sometimes changed sign between seed sets. At 64 the trained response grew by about 8.10 activity·ms from a blank 15.24, but unrelated responses grew too. Finer steps, noise and the 18 ms lag did not rescue the result. This rules out the tested setting, not all scalar rules.

Clearing immediately discarded late writing. On fresh trials after one episode, m changed by .064 on average during the wait. Clearing after waiting agreed with the 500 ms direction within 1e-12 then, but the predicted 1e-6 agreement failed at 16 episodes (maximum error .0000264). On those paired trials residual activity was below 4e-16 but the local trace reached .00253. Zeroing activity alone changed no probe integral by more than 2e-14. Zeroing the trace changed one by .000317. Silent subtraction cannot remove this interaction.

### Diffusion

The blank pulse mass matched the discrete loss equation and the no-writing control left every bond at zero. The first bond beside an isolated source acquired outward p=.00525 at 60 ms. At 12 ms lag the fresh mean trained-direction integral after 2 s was .2741 against .5868 blank, despite a .0582 forward advantage and .0198 more response than shuffle. Growth was negative in both orders for every fresh seed, from −.320 to −.307. At 72 ms growth ranged from −.310 to −.289. The 8 s and 2 s means agreed to the reported precision. Noise and the finer step check also failed growth. These are small-sample screens, not confirmation of positive margins.

On cleared fresh 12 ms trials the mean signed paired excess across the A→B arc was .0090. Mean direction reversed from .0594 to −.2653 on negating all bonds. The A-first peak advantage was .000665 pulse units. Resetting the six bonds by the destination recovered a response of .532 from .276, while resetting the six by the source gave .264. Resetting around every contact gave .506, versus .253 for equal-sized midpoint erasures. Keeping only midpoint neighbourhoods gave .643. At 72 ms destination and source resets gave .514 and .280 respectively. These interventions support outward flow at the destination as a reason the absolute response falls. They are diagnostic manipulations, not learned improvements.

## 2026-12-26 — Two associations, switching and retention

Each capacity block uses independent uniform A,B,D,C times in a 17,920 ms interval plus 2 ms padding, adding the lag to B and D. Pairing replaces a target's times with its source times plus lag, before adding noise. Switching to C also gives C the lag in the paired arm. Quiet gaps separate blocks. All measures below are in activity·ms unless indicated.

On seeds 5000–5127 the original material passed all eight combinations of measured pair, its order and the other pair's order. Joint direction means ranged .09316–.09641. The lowest simultaneous bound across the eight raw and adjusted margins was .08325. Both equivalence bounds were positive (minimum .01153), using Bonferroni .05/(8 × 10 × 3) with the three identical quiet comparisons. Erasing the other pair's patch left the measured direction unchanged. This establishes practical independence for these disjoint arcs only. Pulse noise passed on the 32 exploratory schedules. At 18 ms all learning margins passed but the upper equivalence limit was unresolved (bound −.00268).

After switching from B to C, C gained .09332 over the unpaired second block and had .09456 direction. B retained .09725 direction. C beat B in only 57/128 schedules. The mean C minus B was −.00341 (simultaneous interval −.01102 to .00427). Switching to D gave .25304 gain over the unrelated control and .43860 direction but D never beat B. Replacing the two predicted patches at distances 20–22 with their unpaired values reduced A→D by .24162 and A→B by .07694. Replacing distances 7–9 changed both by less than .00003 on average. The far association strengthens part of the old route.

After four unrelated blocks mean direction remained .09174, but mean m rose from .123 to .397. All 128 rings failed the 500 ms quiet check at blocks 11, 12 or 13 (7, 103 and 18 schedules respectively). At first failure the median tail was 727 ms. Longer waits showed finite tails on those trials. The 8 s failures on further exploratory blocks (8 at block 13, 24 at block 14) remain censored. We have no evidence of indefinite circulation from a finite wait.

## 2026-12-26 — Activity-dependent forgetting and reuse

In the variant only, a slow arrival also weakens existing memory. The two effects are integrated together. When no waves pass, m remains fixed. No clock, contact identity or global feedback was added. The new loss coefficient is 1/64 per ms at unit slow amplitude.

| Matched seeds 7000–7127 | Original | With loss |
|---|---:|---:|
| Initial joint direction, range across conditions | .09292–.09847 | .06138–.06364 |
| C minus B after switching | .00249 | .05109 |
| Simultaneous interval | −.00512 to .01040 | .04826 to .05403 |
| Trials preferring C | 68/128 | 128/128 |
| Old B direction after switching | .09366 | .01099 |
| B direction after one unrelated block | .09239 | .01033 |
| B direction after four unrelated blocks | .08528 | −.00070 |
| Quiet after 64 unrelated blocks, extended subset | 0/32 | 32/32 |

Both rules passed joint learning and equivalence here. Mean initial joint direction cost .03334. Switch intervals use two-sided .05/12 family correction across the six contrasts for both rules. Old direction in the variant fell by .05243 versus continued training (interval .04977 to .05508). Unrelated traffic alone produced nearly the same forgetting. This is general turnover, not selective deletion of a contradicted association. In the 32-seed noise and lag checks the variant preferred C every time and passed quiet and joint tests.

The variant gave zero response at D to the standard probe after the D switch. On seeds 8000–8031, raising probe height to 1.25 reached D in 32/32 cases with mean .870 versus .810 after unrelated training. The stronger probe also restored propagation in the control. This does not pass the original unit-probe test.

After 64 unrelated blocks, a new paired block on those 32 fresh schedules produced direction .06204 versus .06150 advantage over unpaired. The lower bounds for the two equivalence margins relative to training on blank were .01032 and .01277. All six reuse bounds were positive, also on the original extended subset and with noise on the fresh schedules. Thus the loss variant remains trainable over the tested duration. There is no claim of indefinite capacity.

### Reproduce this series

Use the Python environment above and run serially from the `ring/` directory. Rebuild all native libraries, including ring.so, because the simulator now accepts a loss coefficient. All main result arrays are regenerated locally under results/.

```sh
export OPENBLAS_NUM_THREADS=1
for model in ring scalar diffusion; do
    .venv/bin/python -m ziglang c++ -shared -fPIC -O3 "$model.cpp" -o "$model.so"
done
.venv/bin/python scalar_diagnostic.py
.venv/bin/python scalar_trials.py
.venv/bin/python scalar_summary.py
.venv/bin/python diffusion_trials.py screen fresh
.venv/bin/python diffusion_reset.py
.venv/bin/python capacity.py explore confirm
.venv/bin/python retention.py
.venv/bin/python turnover.py explore confirm
.venv/bin/python reuse.py
```

Scalar and diffusion arrays retain seed, arm and probe condition (short wait, long wait, immediately cleared, then reflected or negated cleared state). Capacity arrays use seed and two pair modes (unrelated, forward, reverse). Switch target order is unrelated, B, D, C. Traffic stores mean memory, B direction, B minus C response and D response at blocks 0, 1, 4, 16 and 64. Missing checkpoints are NaN. A zero failure index means no failure within the scheduled duration, including short runs. Viewer switch modes use seed 7000 with a 500 ms gap after block one. Browser memory and all four probe traces matched native values within 1e-10 at the switch and finish for both rules.

## 2026-12-26 — Selectivity, simplification and timing predictions

Use capacity.events with lag 12 ms and 64 examples/contact per block. Start with A→B and C→D. Clone for silence, all unrelated, repeat both, unrelated A and B with C→D maintained, or A→C→D with B independent. In the chain keep C and D's exact times from the maintained control and move A to precede C by the lag. Add lag padding to every second block, giving A the same marginal timing as in the control. This explicitly introduces an indirect A→D correlation. Also switch A→C without maintaining C→D and reverse A,B with C→D continuing. Use the original quiet check and 60 ms probes. Expect original retention and little actual erasure, activity loss to forget even without contradiction. Require positive initial directions, positive preference for C after switching, unrelated retention ≥80% of initial direction, old direction after switch <50% of matched unrelated, positive absolute A→B response drop vs matched unrelated, and ≥80% retention of C→D versus continued training. Check absolute forward and reverse integrals to distinguish erasure from reverse learning. Use 50,000 matched bootstrap draws (PCG64 900, one-sided .05 divided by number of criteria within rule), seeds 0–31 then 9000–9127, with exploratory joint ±5% amplitude and ±1 ms onset errors and 18 ms lag.

For simplification test signed memory shared across the two directions (opposing coincidences cancel, use positive part for each direction), identical link times at both speeds, and one slow channel using opposing slow arrivals for writing. Expect signed memory to retain learning, equal speeds to write symmetrically and one channel to lose direction on an isolated pair. For timing compare paired minus unpaired A→B probe traces at 9, 12 and 18 ms lag. Expect gain at the fixed 24 ms slow transit, independent of training lag. Run noise, reverse, shuffle and fresh checks where learning survives.

### Chain control and simplified dynamics before trials

The original fresh C→D direction grew from .10812 in the maintained control to .19635 in the chain. For the 24 ms indirect A→D lag predict writing 30 sites from A on both arcs. This puts a second patch only six sites beyond C on its way to D. Replace the paired memory at distances 5–7 from C with its maintained twin, compare 9–11 and check distances 14–16 without replacement. Use the same intervention on the activity-loss version. Check the original C→D patch separately from the whole path.

Signed dynamics use m in [−1,1], with clockwise writing u=s₊f₋/8 and reverse v=s₋f₊/8, dm/dt = u(1−m) − v(1+m). Read max(±m,0) in each direction. Store the two positive parts in the original array layout for comparison and assert at most one is nonzero. Single-channel control drops fast injection and uses opposite slow in place of fast for writing. Equal-speed control retains both channels with 1 ms links. Use the original eight margin tests per order, 16 × 3 correction, continuous schedule seeds 0–31 including noise, then 9100–9227. Check prediction timing from probe traces in both orders. For the signed rule check the selectivity protocol too.

### Before testing a signal from a meeting

On the original rule the extra chain writing peaked six sites into each second arc as predicted. Restoring just sites 5–7 past C to the maintained control took C→D direction from .19635 to .11158 (.19571 for sites 9–11). Under activity loss the same intervention took .10199 to .06389. Hence also require an effect without D reinforcement: old AB direction after the plain switch below half its all-unrelated twin, lower absolute A→B than that twin, and dormant CD direction ≥80% of its all-unrelated twin. Include retention of the trained CD patch (mean m at distances centre ±1 at least 80% of maintained control). Use 12 simultaneous lower bounds. Repeat with mirrored apparatus on seed 0.

A single signed number retained direction but alone provided no way for a meeting on one side of A to affect writing on the other. Try using the existing fast channel's sign. If a positive fast arrival meets opposing slow activity where that opposing direction already has memory >0.5, transmit a negative unit pulse in place of that fast arrival, attenuated as usual. Suppress conversion when both slow directions are present to avoid injection. Negative fast arrivals erase only co-directed positive memory at rate |f|/8 ms, cannot reinforce, and add algebraically to other fast arrivals. Read absolute fast amplitude. This supplies polarity, regeneration and a threshold but no new storage or delays. Prediction: the signal from the new meeting traverses 30 links to the old one at lag 12 while unrelated meetings seldom regenerate. At lag 18 the distance approaches 40 links and erasure should weaken. Test the original controls, 12 criteria and plain single-pair margins on 0–31 including noise, then untouched seeds 9200–9327. Check direct erasure by blocking conversion only during the switch. No apparatus labels enter the rule.

## 2026-12-26 — Scaling predictions

Hold local dynamics, pulse rate per contact and pair distance fixed. Tile 96, 192 and 384 sites with 48-site segments. Sparse layout has one pair per segment (0→24 relative to segment start). Dense adds 12→36, overlapping the first path by half. All pairs run together at 12 ms lag, all in the same orientation, then with every direction reversed. Compare unrelated trains at the same density. Predict scaling from 2 to 8 sparse associations and reduced selectivity under overlap because routes share writing. A polarity signal may erase a different nearby association even in the sparse layout. Compare signed and polarity dynamics. This tests lower bounds at fixed density, not maximum capacity.

Use independent PCG64 [seed,7,segment,offset] for source and unrelated target times and [seed,8,segment,offset] for pulse perturbations, 64 draws over 17,920 ms. Apply original four margins per pair, including equally distant alternatives 24 links away, and their differences against unrelated controls. Require simultaneous positive lower bounds across 8 margins × both orders × every pair per layout and rule, bootstrap seed 900 as before. Check every ring size on 0–31, then 9400–9527, noise and 18 ms lag on seeds 0–31 at largest size. Separate readout contacts every 12 links for these runs only. Test a rotated and reflected original four-contact case to verify the change to measurement.

### Before the overlap control

Dense signed paths had larger mean direction, so a global shuffle might overstate capacity. On the 384-site dense schedules replace only the first target's train (pair starting at 0) with its unrelated twin, holding all other pairs fixed, then do the same for the second pair starting at 12. Check both orientations and rules, all 128 fresh seeds. Expect a positive own contribution to direction but also residual direction from the overlapping neighbour. Report the latter relative to the all-unrelated control. Also test alternating pair orientations by reversing only the second path in each segment and comparing to matched unrelated schedules. Predict reduced preference if overlapping signals compete. This is a stronger test than all pairs favouring the same direction. Viewer polarity replay should match the native switch on seed 7000 to 1e-10.

### Before the final timing checks

The polarity screen's unrelated CD retention lower bound crossed zero at 18 ms. Repeat with seeds 9600–9727 at 18 ms, 12 ms with noise, and 21 ms where the predicted centres are 43.5 links apart, beyond a single regenerated pulse's range. Expect failure of the 50% erasure test at 21 ms. Inspect peak versus first nonzero gain in all saved timing traces. For the unexpected small reverse bias at equal speed compare single isolated pairs, repeated pairs and their spatially mirrored training. Equal speed need not give exactly equal amplitudes because only slow waves benefit from memory.

### Before the collateral damage check

The polarity switch passed with a distant C→D memory. Test how far that protection generalises. On a 192-site ring train A(0)→B(24), a nearby independent pair 6→30 and a far pair 96→120, all at lag 12. New target C is 168, i.e. 24 links before A. Give C independent pulses throughout the first block. Compare a second block with all contacts independent to one pairing A with C, holding other trains fixed. Predict the erasing signal from site −15 can reach both the old site 15 and the unrelated site 21, but not the far site 111. Measure centre ±1 memory and direction on each path. The nearby path shares part of A→B, so use the separate memory patches to distinguish direct damage from a shared readout. Use PCG64 [seed,9,block] and [seed,10,block], 64 times per contact as above, 0–31 then 9800–9927 and noise and 18 ms lag on 0–31. At 18 ms the centres move apart and the nearby patch should be spared.

## 2026-12-26 — Selective forgetting, simplification, timing and scaling

### Baselines and simplification

On seeds 9000–9127 the original A→B direction after the maintained control and chain switch was .09728 and .09703. The activity-loss variant gave .01202 and .01266. Neither distinguished a changed pairing from incidental traffic. C→D actually looked stronger in the chain because it also contains A→D at twice the lag. Restoring memory near the indirect meeting explained nearly all the increase (see the chain intervention above).

On matched continuous seeds 9100–9227, mean A-first and B-first direction was .09578 and .09515 with original storage, .09085 and .09040 with one signed number per site. The latter passed all primary tests (minimum lower bound .08158), including the exploratory noise and lag checks. This reduces the persistent degrees of freedom from 192 to 96. Each number still represents direction. The code stores two mutually exclusive positive parts to reuse the probe interface. No reduction in transient delay storage is implied.

At equal speed the two directions averaged −.00199 and −.00183. The single-channel result was within 1e-10 of zero. Equal-speed and one-channel isolated and repeated pairs had identical memory in both directions at their meeting and no measurable direction through 64 pairs. The small negative bias appeared in the full equal-speed schedules. Its precise origin remains unresolved. Neither ablation met the directional criterion.

For both original and signed models, in both orders at lags 9, 12 and 18 ms, the only nonzero mean paired-minus-unrelated probe gain above 1e-12 occurred on ticks 72–77 (24 to just before 26 ms). The fast arrival at 8 ms had no learned gain. Changing the lag moved the patch but did not change propagation speed. A peak moving within a two-ms pulse is insufficient evidence of learning a delay.

### Polarity and selective forgetting

Signed memory alone retained the old response under a switch. In the polarity variant the same signed update uses positive fast amplitudes only. A negative fast component first multiplies the matching positive part of memory by exp(−|f| Δt/8), with Δt in ms. Transmission reads the pre-update memory. The usual extinction threshold applies to magnitude. Conversion is local, with no access to the identity of a pulse or the task. This adds a sign, a regeneration rule and a supplied .5 threshold. It does not remove either speed.

Fresh seeds 9200–9327, 12 ms lag. Direction is forward minus reverse. Preference is A→C minus A→B. All entries in activity·ms.

| Second block | AB direction | CD direction | Preference | A→B |
|---|---:|---:|---:|---:|
| Silence | .06730 | .06554 | −.06878 | 1.57521 |
| All unrelated | .06392 | .06057 | −.05982 | 1.58160 |
| Repeat both | .07123 | .06989 | −.07408 | 1.58054 |
| Maintain C→D only | .06394 | .06917 | −.06002 | 1.58147 |
| Switch to A→C and maintain C→D | .00284 | .07191 | .06440 | 1.50769 |
| Switch to A→C alone | −.01493 | .06118 | .06826 | 1.50736 |
| Reverse AB and maintain C→D | −.06614 | .06754 | .01459 | 1.50981 |

All 12 simultaneous lower bounds passed (minimum .00522). Each bound concerns a mean, not every trial. The forward response itself fell. With conversion disabled only in the second training block, the switched A→B response was 1.58336. Thus the loss depended on the returning signal. The ordinary four-arm single-pair test passed too (minimum bound .04945). Reflection preserved the state up to relabelling. The exploratory 32-seed retention check was inconclusive for CD at 12 and 18 ms. With 128 new schedules at 18 ms and at 12 ms with pulse noise all 12 bounds were positive. At 21 ms the returning signal has roughly 43.5 links to traverse, beyond its 39-link isolated range. The chain's old AB direction remained .07741 versus .12740 without the switch. Preference was −.00238. The erasure and preference criteria failed.

### Capacity and interference

Fresh seeds 9400–9527. All tested pairs passed all eight margins in both orders against globally unrelated controls at each size and density. For polarity, the table gives mean direction and the lowest simultaneous margin bound in activity·ms.

| Sites | Sparse pairs | Direction | Bound | Overlapping pairs | Direction | Bound |
|---:|---:|---:|---:|---:|---:|---:|
| 96 | 2 | .06346 | .04621 | 4 | .10669 | .03256 |
| 192 | 4 | .06523 | .04740 | 8 | .10818 | .03401 |
| 384 | 8 | .06541 | .04592 | 16 | .10845 | .03203 |

The 384-site exploratory noise and lag controls passed as well. Signed memory without polarity gave .08997 and .14421 direction at 384 sites. Aligned overlapping paths reinforce the same direction. On the first two overlapping pairs tested individually in both orientations, removing just one pairing reduced its directional response by .04271–.05819 for polarity, but the residual above the globally unrelated control was still .03259–.08706. Alternating orientation within each segment failed at least one directional or selectivity margin under both rules. These tests show growth in the number of aligned associations, not an independent capacity of 16.

In the 192-site collateral test on seeds 9800–9927 the nearby independent patch averaged .4431 with unrelated traffic and .0319 after the switch. Its direction fell from .0965 to −.0128. The far patch stayed at .617 and its direction at .0627. Noise preserved the pattern. At 18 ms the nearby patch was spared (.4147 versus .4145), while direction still fell from .0941 to .0435. A shared path can change the readout even when the patch itself survives. The fast signal is selective in space. It cannot identify which source wrote a memory along its route.

### Reproduce these trials

Use the environment above and rebuild the native library. Run serially. The viewer test also requires the earlier experiment.py confirm output. The new **Switch · selective** mode uses the same seed 7000 as the other two switch replays. The displayed preference changed from −.05495 to +.05686. All three native and browser comparisons passed at both checkpoints.

```sh
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -m ziglang c++ -shared -fPIC -O3 ring.cpp -o ring.so
for study in selectivity chain simplify polarity timing collateral; do
    .venv/bin/python "$study.py"
done
.venv/bin/python scaling.py screen confirm
.venv/bin/python overlap.py
.venv/bin/python check_viewer.py
```

Files under results/ use the study labels printed by the scripts. Selectivity arrays are seed by arm in table order, with criteria in selectivity.py. The initial controls use the first eight criteria and polarity uses all twelve. Simplification scores group the four raw and four adjusted margins for each training order. Scaling scores are indexed by seed, then forward pairs followed by reversed pairs, then eight margins. Overlap rows cover the first two pairs in each order. Columns are destination selectivity, source selectivity and direction in groups for own contribution, residual, alternating raw and alternating adjusted. Collateral rows are initial, unrelated and switched by old, nearby and far path, then patch mean and direction. Bootstrap families are per tested setting. No correction across exploratory settings is claimed.

## 2026-12-27 — Listening to the two patches, before trials

Reuse collateral.py training on the 192-site ring. Observe the four raw arrivals before transmission and both memory parts at the two centres, one tick per 1/3 ms. Under an isolated A→C switch at positive lag L the meeting is x=6+0.75L links before A. At distance y beyond A, expect the negative fast wave at x+(x+y)/3 ms, amplitude .96^(x+y), and the previous forward slow onset y ms after A. At 12 ms lag this gives 10 ms and 6 ms gaps at sites 15 and 21, amplitudes .294 and .230. Predict little simultaneous slow activity and different negative amplitudes, but overlap across lags. Compare all negative ticks in the matched unrelated and switched second blocks, retaining silent ticks implicitly. Use seeds 0–31, independent ±5% amplitude and ±1 ms onset noise, lags 9, 12, 15, 18 ms, separations 4, 6, 9 and −6 links. Verify observation leaves the original state unchanged. Keep position, contact identity and training lag outside the rule.

### Amplitude tests, before simulation

The switch-only negative tick medians were .294 and .230 at lag 12, .346 and .271 at lag 9. Just 2.6% of negative ticks coincided with a slow arrival at the old centre at 12 ms. First try restricting erasure to magnitudes .26–.33 (approximately ±3 links around the observed .294). This band is fitted to the 12 ms geometry. Predict success there but failure at other lags.

To test generalisation without a clock, use the local slow amplitude s at conversion to set outgoing magnitude before attenuation to min(2, .225/s²), and erase only for magnitudes from the existing .2 cutoff through .255. Reason: with unit input and no gain changes, s=.96^x for a meeting x links from the source. After 2x hops the signal should be .225 regardless of x. The band is about six links wide. The cap bounds regeneration for weak arrivals. Expect attenuation changes and pulse noise to spoil this approximation. This is a separate supplied rule with no new site state. Keep positive fast signalling unchanged.

Primary tests for both variants on identical collateral schedules: initial old and nearby direction positive, switch reduces old patch and old direction by at least 50% vs unrelated, nearby and far patches retain ≥80% vs unrelated, nearby direction remains positive, A prefers its new destination over B and new direction is positive. Additionally test the stricter ≥80% nearby direction retention separately, since its path crosses both patches. Use one-sided paired 50,000-draw bootstrap (PCG64 900, .05/10 per setting). Check the original polarity control, matched 0–31 including the listening settings, then fresh seeds 10000–10127. Test a 384-site ring, unseen lag 16, ±1 ms onset and ±5% amplitude errors, and opposite side spacing −6. Preserve each rule throughout initial training and probing. Exclude no trials.

### Before the shared-route diagnostic

Band-limited erasure spared site 21 at lag 12 but the nearby direction still weakened. On the screen, weak reverse writing also accumulated away from the established patches. Before changing the rule replace just the old three sites in the switched state with their unpaired values and separately restore the neighbouring three. Predict restoring the old sites will rescue the neighbour's direction because both probes traverse them. Decompose the probe into forward and reverse responses. Use the same interventions on polarity, band and scaled screens.

### Before testing amplitude-dependent transmission

On the band screen restoring the old patch raised nearby forward response from 1.56872 to 1.60916 while restoring its own patch changed it by −.00014. Test the simplest read gate: apply stored gain only for slow arrivals between .485 and .615 (about 12–17 links). Combine with band or scaled erasure; use the same gate in training and probing. Expect the 12 ms case to pass the stricter retention test but other lags to fail. The gate is fitted to the observed geometry. Use seeds 0–31 including all screen conditions, then fresh 10200–10327 for the five confirmation settings. Also check the adjacent pair by itself and original A→B learning against shuffled trains. The read gate must not create selectivity by preventing ordinary propagation.

### Before testing generalisation without the fixed read window

The 12 ms fixed window spared directional response but at 18 ms initial old direction was already negative. A unit slow wave at 19.5 links is about .45 in blank material, outside the window. Try encoding expected amplitude in the existing signed memory: replace the ±1 targets in the signed coincidence update by ±min(s,1), using the slow amplitude of each respective direction. Allow gain and conversion when the local slow amplitude is within ±12% of the stored magnitude for that direction. This replaces the fixed read window and conversion threshold. Use scaled erasure unchanged. Predict broader lag tolerance but possible loss of recall when unrelated coincidences move m. Test the same exploratory settings and seeds 10400–10527 at the five confirmation settings. For each read rule run simplify.batch on matched seeds and check the isolated nearby pair in the same 192-site geometry against nearby unpairing alone. Also test readout robustness directly at probe height 0.95 and 1.05. Use no new state. Compare on matched seeds 10400–10527 for nominal 12 ms to avoid seed confounding.

### Before the independent contribution check

Both fixed read variants passed at 12 ms, including noise and the larger ring, but failed at 16 ms. To exclude help from shared paths, replace just the nearby destination train in the first block with an independent matched-count train, leaving every other event unchanged and applying the identical second block. Require positive nearby direction attributable to the pairing before and after the switch, ≥80% of the matched unrelated-block contribution preserved and a positive absolute old forward drop on switching. Check the original polarity rule and the fixed band with read gate on 128 new schedules (10600–10727) using [seed,11] for independent target times and the original pulse errors. Also compare with continued reinforcement of just the nearby association in both second blocks. Predict nearby retention at 12 ms with the band and failure with unrestricted erasure. Check both cases with noise. Use .05 divided by the six contrasts, paired resampling as above.

## 2026-12-27 — Overlapping memories results

### What the sites could sense

At lag 12 ms the clockwise erasing wave reached sites 15 and 21 with median magnitudes .294 and .230. The preceding clockwise slow onset was a median 10.67 and 6.67 ms earlier, counting every negative tick, including the duration of the pulse. Only 2.6% and 1.1% of negative ticks had simultaneous clockwise slow activity. The amplitude difference survived the noise screen. Across lags the ranges overlapped. At 9 ms the corresponding medians were .346 and .271. At 18 ms the farther site received no negative ticks. These are tick-weighted descriptions of local arrivals, not independent samples. Observation was passive. The simulator still receives no labels, trial statistics or lag information at a site.

### Erasure and readout are separate

The fixed erasing band spared the neighbouring patch, yet its response weakened because both probe routes traversed the old patch. The paired replacement test above showed the contribution directly. Limiting the use of stored gain as well as limiting erasure solved both problems at the fitted spacing and lag. The designer supplies the four amplitude cutoffs, including the fitted response window. The same signed memory and travelling signals suffice. No clock or additional fading trace was introduced.

Three-way comparison on identical seeds 10400–10527. A and the nearby source are six links apart on a 192-site ring. Each response is the trained direction minus its reverse in activity·ms. Control means unrelated traffic in the second block, not the initial response.

| Rule | Old direction control → switch | Neighbour direction control → switch | Neighbour patch control → switch |
|---|---:|---:|---:|
| Unrestricted polarity | .10414 → −.01985 | .10120 → −.01120 | .458 → .035 |
| Fixed erasure and read windows | .01536 → −.02023 | .03364 → .03274 | .449 → .449 |
| Scaled erasure and fixed read window | .01537 → −.01888 | .03366 → .03351 | .449 → .449 |

Both read windows reduced initial direction. For the fixed bands the neighbour started at .04988, fell to .03364 under unrelated traffic and reached .03274 under the switch. Thus about 97% refers to the matched control, only 66% of the starting response. Negative old direction means a reverse preference remains. It does not imply a return to blank.

On the first 128 fresh fixed-window schedules (10200–10327) both variants passed all ten simultaneous lower bounds at 12 ms with normal pulses, with training noise, with the neighbour six sites on the opposite side and on a 384-site ring. With fixed bands the minimum bound was .00456 in the nominal test. Both failed at the unseen 16 ms lag. Scaled erasure reduced old patch memory from .413 to .035 there but the old direction was already negative before switching. At four-site separation both missed the 80% neighbouring direction criterion in exploration. The 9 ms fixed eraser hit the wrong patch. The alternative storing a learned amplitude in the same signed number retained little useful direction after unrelated activity and failed the direction removal criterion. This does not establish that an extra state is necessary.

On the four-arm continuous check the fixed rule had a minimum bound .05354. Training just the neighbour gave .05956 mean direction against −.00118 unpaired. At probe heights .95, 1 and 1.05, nearby switched direction was .03387, .03274 and .03606 respectively. These probe changes are diagnostic only. All rules retain the original blank propagation because the gate alters only the memory-dependent part of the gain.

### Independent attribution

On 128 further matched schedules (10600–10727) removing just the nearby pairing isolated its contribution. With fixed bands it contributed .04609 before the second block, .02872 after unrelated activity and .02936 after the switch. The lower bound for switch contribution minus 80% of the control contribution was .00581. When the nearby pairing continued, nearby direction was .04235 versus .04073 after switching. The lower bound for the old absolute forward drop was .03484 with the nearby pair idle and .03289 with reinforcement. All six bounds passed, including on noisy schedules. Unrestricted polarity failed both retention bounds. Family corrections apply per setting. The thresholds were derived from the exploratory geometry, not selected on the confirmation trials.

### Reproduce the local measurements

From the `ring/` directory with the same environment, rebuild the library for the observer interface. Run each job serially.

```sh
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -m ziglang c++ -shared -fPIC -O3 ring.cpp -o ring.so
.venv/bin/python listen.py
for phase in screen confirm; do
    .venv/bin/python local_erasure.py "$phase" polarity band scaled band_read scaled_read matched
done
.venv/bin/python shared_route.py
.venv/bin/python read_control.py
.venv/bin/python independent.py
.venv/bin/python patch_view.py
```

Open results/patches.html in a browser. Its graph uses the original polarity measurements and its table changes with the selected rule. It shows the 32 exploratory schedules. The numerical summaries above use the fresh schedules. The existing viewer.html still replays the earlier rules.

Listening rows contain seed, switch flag, watched site index, tick, slow then fast arrivals (clockwise then reverse), pre-update memory parts and time since last clockwise slow onset in ms. Omitted ticks had no arrivals. Erasure files use state order initial, unrelated and switched. Probe axes use sources 0, offset and half the ring, their destinations 24 links ahead, then the new target 24 links behind A. Independent controls use paired and neighbour-shuffled initial training, then initial, unrelated, switched, reinforced and switched-with-reinforcement rows, each storing neighbour direction and old forward response. Numerical spot checks after code cleanup matched saved trials within 1e-12 absolute tolerance. The browser check covered eight schedules and five rule choices at 375 px width.

## 2026-12-27 — Learning the amplitude windows, before trials

First diagnose the earlier matched rule. Predict its single signed value moves away from the correct slow amplitude after unrelated pulses because contradictory coincidences reduce the same number used for amplitude recall. Compare central values and fraction matching a unit slow probe before and after the unrelated block on saved 10400–10527 trials, at sites 15 and 21. Check which direction of writing contributes by replaying the recorded local inputs, suppressing opposite writing only in the offline replay.

## 2026-12-27 — Separate amplitude from confidence, before runs

Offline replay exactly recovered the signed update within 1e-12. Against the nominal blank amplitude .96^15, 85.2% of centres matched initially at both sites. After unrelated activity only 5.5% and 7.8% matched. Suppressing only opposing writing on those recorded inputs yielded 86.7% and 85.9%. This isolates the arithmetic of the local update, without changing arriving waves.

Keep the signed coincidence confidence w. Add one persistent centre c per site, initially zero. On a rise in |w| update c by weighting the co-directed slow arrival by the newly acquired confidence divided by final confidence. On a sign flip use only the new direction. Weakening alone leaves c unchanged. Accept slow arrivals within ±12% of c for gain. When confident (|w| > .5) convert as before but regenerate at min(2, .5/c). Erase only when the arriving negative magnitude matches .5 times local c with the same relative tolerance. For blank attenuation a meeting at x estimates .96^x and the signal after x+y links has magnitude .5 × .96^y. Both window centres now come from experience. The tolerance, confidence threshold, inverse relation and cap are supplied. Predict better transfer than fixed bands at 16 ms. Probe by disrupting c while preserving w. Test whether a learned width is also necessary.

Use local_erasure.py's ten criteria unchanged, 64 pulses per contact, 192 sites unless specified, matched unrelated and switched twins. Screen 0–31 including lag, noise and spacing settings in listen.py. Use 11000–11127 fresh for 12 ms, 16 ms, training noise, −6 spacing, 384 sites, ±5% probe height and unequal routes (24, 30 and 24 links, switch to a target 30 links away). Compare band_read and matched controls on common draws. Check four-arm primary margins and the independent neighbour contribution. Record all failures. Use original paired bootstrap per setting. Distinguish readout gain from memory itself.

### Interventions and learning window width, before trials

The centre rule passed at 12 and 16 ms but lost nearby retention at −6. Predict that a nearer patch is hit because lower-than-ideal regenerated amplitudes intersect its window. Observe local arrivals at sites 9, 15, 21 under the switch, count negative ticks in the local window at the neighbouring centre for both layouts. Separately scale c by 1.5 only at the original 3-site patch on saved fresh states, keeping confidence fixed. Compare to the same intervention six links before it, and expect a larger loss of forward gain at the patch. Check the same intervention with a whole-ring reflection.

Width experiment: add one confidence-weighted variance per site, using the same fractional update as c. Test |arrival − c| ≤ 2 standard deviations, using the corresponding halved band for erasure. No minimum width except roundoff. This supplies a dimensionless multiplier but no fixed amplitude bounds. Predict narrow windows in low-noise trials, occasional broad windows from accidental arrivals, and poorer probe-height tolerance. Use screening seeds 0–31 and fresh seeds 11200–11327, with the same controls. No parameter tuning.

### Before the absolute-deviation check

The two-standard-deviation rule failed nearby direction retention. On the 12 ms screen at the old patch, the learned relative half-width ranged from .053 to .509 between the 10th and 90th percentiles. On the −6 layout the median at the nearby patch rose to .348 after unrelated traffic. Test whether large deviations dominate by replaying the variance contributions of arrivals differing by over 25% from the current centre (diagnostic threshold only). Expect a majority of variance from these arrivals. Also confirm a zero-variance memory still reads an identical input. If outliers dominate, try replacing squared error by absolute error, retaining the twofold multiplier, without an amplitude floor. Test all screen conditions and fresh seeds 11400–11527. No new state beyond the centre and dispersion.

## 2026-12-27 — Learned window results

### What was supplied and what changed

The most reliable rule in this series uses two independent persistent values per site. The original signed confidence is still represented by two mutually exclusive positive parts. A third array column holds the learned centre. If the winning direction has confidence a before writing and b afterwards, with b > a, update the centre toward that direction's current slow arrival by fraction (b − a)/b. Neither forgetting alone nor silence changes it. Read and erasure use the local centre from before that tick's writing. There is no shared calibration, contact identity or lag input. A site with centre c reads between .88c and 1.12c and erases between .44c and .56c. We supplied these ratios. The existing transmission cutoff still applies.

Across 128 schedules the old patch centre averaged .566 at site 15 for a 12 ms lag and .502 at site 18 for 16 ms. The corresponding mean read windows were .498–.634 and .442–.563. These are separate trials trained from blank with identical parameters. They do not demonstrate tracking a changing lag within one lifetime.

### Matched results

Use the original overlapping geometry, 64 pulses per contact per block, lag 12 ms except where stated, and cases defined before simulation. Each row is a mean over seeds 11000–11127. Direction is forward minus reverse integral in activity·ms. Control is the unrelated second block. The last column gives the number of positive simultaneous lower bounds out of the ten criteria in local_erasure.py.

| Learned centre | Old control | Old switched | Nearby control | Nearby switched | Passed |
|---|---:|---:|---:|---:|---:|
| 12 ms | .0174 | −.0152 | .0243 | .0272 | 10 |
| 16 ms | .0210 | −.0132 | .0179 | .0208 | 10 |
| Training noise | .044 | −.003 | .051 | .052 | 10 |
| 384 sites | .0174 | −.0152 | .0243 | .0272 | 10 |
| Probe height .95 | .003 | −.025 | .042 | .038 | 10 |
| Probe height 1.05 | .037 | −.001 | .006 | .011 | 10 |
| Neighbour six sites before A | .0152 | −.0198 | .0165 | .0124 | 8 |
| Longer neighbour and switch paths | .0345 | −.0062 | .0226 | .0238 | 9 |

The 16 ms minimum bound was .0032. Fixed bands on those draws failed initial old direction, patch removal and new direction. The single-value matched rule failed nearby direction retention. The learned centre also passed the ordinary four-arm single-pair test at 12 ms (minimum bound .0450). Removing only the nearby pairing isolated a .02916 contribution after unrelated traffic and .03158 after switching. All six attribution bounds passed, including absolute old forward loss. The responses vary with probe height despite passing the signs. The exploratory 15 and 18 ms settings did not resolve all signs, nor did a four-site separation. A negative old direction means the reverse response now wins.

### Intervention and limits

Multiplying learned centres at the old patch by 1.5 without altering confidence reduced 12 ms A→B from 1.56208 to 1.50594. The same change six links earlier gave 1.56207. At 16 ms the corresponding values were 1.56424, 1.50692 and 1.56405. Reflected probes agreed within 1e-12. This directly tests use of the learned value.

Moving just the neighbour from +6 to −6 puts its patch earlier in the erasing signal's path. At the nearby centre, zero negative ticks per trial fell in the window at +6 versus 56.75 on average at −6. Nearby memory fell from .376 to .284 there. The experiment identifies erroneous acceptance but does not isolate a unique cause of the incoming magnitude. This relocation differs from reflecting the whole apparatus. In the unequal test the new 30-link route gained direction but remained .291 activity·ms below the 24-link old destination. The raw preference criterion therefore failed.

### Width experiments

The extra stored statistic used the same weight f as the centre update. With prediction error e measured before updating the centre, variance became (1−f)(variance + f e²). The absolute-error variant used (1−f)(spread + f |e|). Each used twice its scale (standard deviation or absolute spread) as the read half-width, halved for erasure. Both accept exact equality at zero spread. The absolute update is a heuristic, not an exact running mean absolute deviation. The 25% diagnostic threshold never enters the rule.

On the variance screen, arrivals differing by over 25% from the previous centre contributed 93.6% of summed final variance at sites 15 and 21. The variance rule failed both nearby patch and direction retention at 12 ms on seeds 11200–11327. The absolute-error rule spared the patch but missed the simultaneous direction retention bound on 11400–11527. Both missed nearby direction retention at 16 ms. These two studies used separate fresh draws. They give no evidence that one width estimator dominates on matched schedules. A robust learned width remains open.

### Reproduction

Use the environment above and rebuild the shared library for the new state layout. The first replay requires the matched results from the previous series. Run jobs serially.

```sh
export OPENBLAS_NUM_THREADS=1
.venv/bin/python -m ziglang c++ -shared -fPIC -O3 ring.cpp -o ring.so
.venv/bin/python local_erasure.py confirm matched
.venv/bin/python amplitude_replay.py
.venv/bin/python local_erasure.py screen adaptive spread absolute
.venv/bin/python adaptive.py adaptive band_read matched spread absolute
.venv/bin/python centre_test.py
.venv/bin/python variance_check.py
.venv/bin/python window_view.py
.venv/bin/python check_windows.py
```

Open results/windows.html to compare the three matched rules. Its windows are averaged at the old patch centre after the first block. The browser test checks all eight settings on a narrow screen. Each erase archive follows the prior axis convention with learned centre and optional dispersion appended to the state. The same fields follow the original six columns of each recorded local tick. The baseline comparisons use paired percentile bootstrap resampling as before, 50,000 draws and seed 900. Bounds are simultaneous within a setting, not across the whole investigation.

## 2026-12-27 — Next studies

The [research plan](PLAN.md) proposes a changing-delay lifetime, a test of predicted response time, a smooth alternative to the hard amplitude window and mathematical predictions for the material's limits. Start with the unchanged learned-centre rule. These are proposed studies. No lifetime trials have been run.
