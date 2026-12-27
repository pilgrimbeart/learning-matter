# What does the material learn?

Research plan · 27 December 2026 · Proposed experiments

A pulse at A changes how the ring responds at B after the two have been paired. Changing the delay between them changes **where** the ring stores the association. So far the extra response at B still arrives when the slow wave gets there.

The next milestone is a ring that can follow a changing delay during one lifetime and reproduce it when B's pulse is omitted. Start with the [current learned-centre rule](NOTEBOOK.md#2026-12-27--learned-window-results). Keep it fixed through the first study. The order below puts the timing question ahead of further changes to the amplitude rule.

## 1. Follow one ring through a changing lifetime

**Prediction.** New writing will follow the meeting point of the two waves. Because the rule leaves memory intact in silence, old patches may persist alongside new ones. Returning to a familiar delay may look like faster learning even if the old response simply never disappeared.

Run these phases in sequence on the same ring. Only the experimenter knows where the phases begin. Keep the memory, in-flight waves and all other local state across boundaries.

| Phase | Experience | What to look for |
|---|---|---|
| Acquire | 64 A→B pairs at 12 ms | Establish the initial patch and forward response. |
| Drift | 64 pairs with lag increasing linearly from 12 to 18 ms | Does the patch move, broaden, split or stay put? |
| Hold | 64 pairs at 18 ms | Can a stable new patch coexist with the original? |
| Return | Abruptly resume 12 ms for 64 pairs | How much of the original association survives before the first returning pair? |
| Remove | 64 independent pulses per contact | Does unrelated activity weaken the association? Compare with an equally long silent copy. |
| Relearn | Resume 12 ms for 64 pairs | Compare recovery with first acquisition on blank and equally exposed rings. |

Record the full memory profile in both directions, learned amplitude centres and probe traces at each boundary and after 1, 2, 4, 8, 16 and 32 examples within each phase. Probe separate copies. Replay prefixes when needed so that a probe or quiet wait cannot alter the ongoing lifetime.

**Controls.** Run constant 12 ms, constant 18 ms, reversed order and unpaired schedules with common draws. Permute the drift lags within the ramp to test whether their order matters. At relearning, feed exactly the same pulses to the experienced ring, a blank ring and a ring given unrelated pulses throughout. Also replay after restoring just the original patch to blank and after an equal-sized reset elsewhere.

**Decision.** Plot the full profile alongside the predicted meeting point. Track the peak, centre of positive excess writing over the unpaired twin, width and mass left near each endpoint. Treat a vanishing signal as unresolved. A moving average can conceal two stationary peaks. Compare fresh increments of writing with the accumulated profile and verify which sites matter by erasing each patch separately on copies.

Report the response present before relearning and the number of examples needed to reach 80% of the matched blank ring's final direction margin. A ring already above that level shows retention. Claim faster reacquisition only if it starts below the target, reaches it earlier than both controls and gains more direction over the first eight examples after subtracting its own starting value. Report rings that never reach the target.

## 2. Ask whether B responds at the learned time

**Prediction.** With fixed link delays and gain changes alone, the current ring should still show its extra response at 24–26 ms for contacts 24 links apart. This is the baseline to beat.

1. Train separate blank rings at 9, 12, 15 and 18 ms and repeat the probes from the changing lifetime. Omit B during every A-only probe. Record the entire 60 ms response at B, the reverse response, and an equally distant unpaired destination.
2. Subtract the silent twin and compare with blank and matched unpaired training. Plot the raw traces too. Record onset, peak time, positive excess area and its temporal centre. A missing positive response has no estimated delay.
3. Before adding a local interaction, draw the paths available from A to the patch and from the patch to B. Calculate their earliest arrival times. Reject proposals that cannot reach B in time. Try reading the existing spatial memory with the existing channels first.
4. For a promising mechanism, erase or displace the patch on a copy and predict the change in response time before probing. Test an unseen 16 ms lag and change contact separation while holding the trained lag fixed. Keep lags shorter than the fastest causal path separate as impossibility controls.

**Decision.** Require the original association tests as well as a positive excess response in the expected two-ms pulse window. Compare its area against equal-width windows at the other candidate lags and the ordinary slow arrival. Require the excess peak to fall within 1 ms of the expected pulse centre and to follow the delay both up and back down. Report systematic timing error separately from trial-to-trial variation. A shift in the mixture of two fixed arrivals alone is insufficient. Neither the probe nor the readout may schedule a response using the training lag.

## 3. Remove the hard amplitude window

The present rule stores signed confidence and a learned amplitude centre c. The designer still supplies a ±12% acceptance window. Earlier attempts to estimate width from variation were sensitive to occasional large arrivals.

**Prediction.** A smooth interaction may reduce sensitivity to probe strength but give a neighbouring route more influence. Test both effects together.

Start with a parameter-free similarity between an arrival a and a positive centre c, for example 2ac/(a² + c²) for nonnegative magnitudes, with zero similarity when c is zero. Apply it as a multiplier on the memory-dependent gain, then on erasure, then on both. Use twice the negative signal's magnitude for the erasure comparison, as in the current rule. Keep the fixed window and unrestricted interaction as controls. This removes one hard decision. Extinction, conversion and other supplied thresholds remain in the inventory.

Repeat the [overlapping-path tests](NOTEBOOK.md#2026-12-27--overlapping-memories-results) with the neighbour on both sides, four, six and nine sites away. Include unequal route lengths, varied probe heights, training noise and removal of just the neighbour's pairing. Compare both stored memory and forward and reverse responses. Check the lifetime and timing tests again if the rule changes.

**Decision.** Prefer the simpler rule only if it preserves learning, selective switching and the neighbour's independent contribution on matched trials. Keep the existing 80% retention criterion. Count any fitted exponent, slope or rescaling as a new designer choice. A smooth function can still encode a preferred width.

## 4. Explain the limits mathematically

Begin these calculations before the corresponding runs. Use the final study to test their predictions together.

| Quantity | Starting argument | Test that could disprove it |
|---|---|---|
| Patch location | At separation D links and lag L ms, leading edges meet where x = L + (D − x)/3, so x = (D + 3L)/4 links from A. At D = 24, the ramp moves the prediction from 15 to 19.5. | Vary lag and distance independently. Compare with isolated-pair writing before interpreting accumulated memory. |
| Response time | Sum link delays along each possible path. With the current channels, direct arrivals are D/3 and D ms. | Hold lag fixed and move B. Test whether the extra response follows transit time or experience. |
| Interference | Compare the attenuated erasing amplitude at each patch with its own learned window. Include the gain shared by overlapping probe routes. | Predict which neighbouring patch will be damaged, then measure local arrivals and replace the two patches independently. |
| Capacity | Estimate usable spacing from measured patch width, signal range and shared paths. | Increase ring length at fixed contact density. Reverse and unpair individual routes. Count only associations that survive independent controls. |
| Forgetting | Silence leaves persistent state unchanged. During erasure without writing, confidence is multiplied by exp(−E/8), where E is accepted negative amplitude integrated in ms at that site. | Compare equal elapsed times with different accepted exposure. Replay isolated local arrivals before adding simultaneous reinforcement. |

For every calculation, state the assumptions, units and regime where it fails. Distinguish an isolated leading edge from a finite pulse, a ring with recirculation and a trained ring with altered attenuation.

## First-run protocol

- **Material.** Use the 96-site ring with 1 mm spacing, A, B, D, C at sites 0, 24, 48, 72 and model `adaptive` in [experiment.py](experiment.py). Start blank. Use unit-height 2 ms pulses and three ticks per ms. Round onsets to the nearest tick. Keep the original local equations and record the code revision.
- **Apparatus.** For the first lifetime use the [episodic schedule](INVENTIONS.md#apparatus-and-decision) with 240–320 ms onset intervals and independent 0–160 ms offsets. Apply each phase's lag to B and to the independently drawn D offset. For unpaired controls independently draw B's offset with the same lag and count. During removal use independent offsets with the 12 ms marginal timing. Keep C and D as distractors. Repeat any success with continuous trains to check for episode-boundary effects.
- **Randomness.** Proposed PCG64 seeds 0–31 for exploration and 12000–12127 reserved for the first lifetime confirmation. Use separate streams keyed by seed, phase and purpose for schedules, control permutations and perturbations. Save actual event lists. Reserve disjoint fresh seeds for later studies before running them.
- **Probes.** Use the [original four margins](INVENTIONS.md#apparatus-and-decision), both training orders, quiet waits of 500 ms and 2 s, cleared transients and silent twins. Record any ring still active at the deadline. Keep those failures visible. Check ±1 ms onset and ±5% amplitude noise separately and together. Check time discretisation at finer resolution.
- **Evidence.** Before each run, put the prediction, primary contrasts, controls, parameters, uncertainty calculation and reproduction command in the [notebook](NOTEBOOK.md). Use paired schedule resampling and simultaneous 95% bounds for each declared family. Freeze choices before confirmation. Plot individual trials as well as means, with labels and line styles that work without colour. Investigate surprises before changing the rule.

The first deliverable is a lifetime plot with the pulse schedule, memory profile and probe response on a common training axis. It should show whether the ring retains several associations or updates one, even if timing prediction fails.
