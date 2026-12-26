# Three possible materials · 2026-12-26

Original proposals. See [the notebook](NOTEBOOK.md) for subsequent trials. The [brief](README.md) asks for direction before accurate timing. Here is how I would try to disprove direction first.

## Apparatus and decision

Make a ring of 96 identical sites spaced 1 mm apart. Put A, B, D, C in that cyclic order, 24 sites apart. Each source and each destination thus has an equally distant alternative. Both senses around the ring obey identical rules. The labels, distances and schedule exist only in the apparatus.

Start each trial blank. Give 64 episodes separated by independent uniform onset intervals of 240 to 320 ms. In each episode draw a time u uniformly from 0 to 160 ms. Give A a pulse at u and B one at u + 12 ms. Draw C and D independently on the same 160 ms interval, adding 12 ms to D. This is a sparse first test with shared episode boundaries. Also test independent continuous trains with no boundaries before generalising. Swap A and B trains for reverse training. For shuffled training cyclically rotate B's list of within-episode times by a uniformly drawn nonzero number of episodes. Retain every pulse and the same marginal timing. Also run the reversed shuffle. Use common draws across conditions.

After 0, 8, 32 and 64 episodes, copy the state for each separate probe. Wait 500 ms after the last pulse ends, repeat at 2 s, and compare with a copy in which only persistent memory survives. Include a silent twin for each probe. Stimulate one site just as in training. Let R(X,Y) be the integral of activity at Y over the first 60 ms from X onset minus its silent twin's integral. Keep the whole time series. For the slower diffusive proposal below use 240 ms and the longer pauses specified there. Use identical windows for every comparison within a material.

For an ordered pair X,Y compute four margins in activity × time.

- Growth of R(X,Y) since blank. Also compare its growth with the shuffled condition.
- R(X,Y) minus R(X,Z), where Z is X's other adjacent contact.
- R(X,Y) minus R(W,Y), where W is Y's other adjacent contact.
- R(X,Y) minus R(Y,X).

Require positive growth, positive raw selectivity and direction, and positive paired-minus-shuffled differences for all four margins at 64 episodes for both training orders, relabelling the earlier site X. Check the sign of the fixed A to B direction contrast actually flips. Report curves, individual trials and simultaneous lower confidence bounds across primary contrasts using paired trial resampling with Bonferroni correction at family error 0.05. Use 32 schedule seeds 0–31 for exploration and 128 untouched seeds 1000–1127 for confirmation, PCG64, separate streams for schedules and perturbations. A failure to resolve a margin is inconclusive. Record raw silent activity and require persistence after removing transients. Probe the analysis with fixed propagation, uniform gain doubling and an additive decaying echo. These should respectively fail growth, selectivity and silent subtraction. An echo interacting with a probe must also fail the memory-only test.

For any success, restore blank memory within two sites of every contact and separately everywhere else, including incident bonds for a bond material. Compare with equal-sized resets elsewhere. Rotate the contacts and reflect the apparatus. Repeat with independent uniform ±5% pulse amplitudes, ±1 ms onset errors and ±5% link transit times or diffusion rates, first separately then together. Sweep the pairing lag from 0 to 36 ms in 3 ms steps. These perturbations test the explanation, not parameters to optimise on confirmation seeds.

## 1. Two travelling pulses that change the place where they meet

Each site has two sides. A pulse injects a rectangular signal of height one lasting 2 ms into each direction of each of two channels. Incoming signals continue straight through, adding on overlap. Each link delays a fast signal by 1/3 ms and a slow one by 1 ms. The travelling waveforms on links are transient state. Each site holds two persistent numbers m, one per outgoing direction, initially zero.

At each instant let s and f be the slow and fast arrivals in one direction, including local injection. Send 0.96 f and send s multiplied by 0.96 + 0.04m in that direction. On each link discard transmitted amplitudes below 0.2. Use arrivals before transmission as activity, summed over channels and directions. For each direction independently,

    dm/dt = (1 − m) s f_opposite / (8 ms).

There is one deliberate complication. Injection itself gives a spurious coincidence at the source. It occurs equally in both directions. Keep it in the first test and measure its contribution by resetting contact memory. The designer supplies straight travel, two speeds, directional storage, a preference for the slow wave's direction, attenuation, extinction and saturation. No site measures a delay or recognises an external stimulus.

The leading edge from A reaches position x in x ms, counting sites towards B. The fast return from B arrives at 12 + (24 − x)/3 ms. They coincide at x = 15. The other combination cannot meet on this arc because fast A passed B at 8 ms. An isolated pulse dies after about 40 links on blank material. A probe should acquire a small forward advantage around sites 14–16 and carry it to B. The first effect should be small because only a few losses change. Moving B's delay by 4 ms should move the patch 3 sites towards B. Erasing those three sites should remove much more forward gain than erasing sites 7–9. Reverse training should mirror the patch. Equal speeds should allow both channel assignments at a meeting and remove directional writing there.

Accidental meetings may gradually fill both directions. If slow pulses ever circulate indefinitely the quiet control fails. Check these by plotting both memories along the ring and recording the last arrival before probing. The delay lines store substantial information even though permanent storage is small.

## 2. A diffusing substance that leaves a preferred flow

Each site holds a nonnegative amount a and a fading copy h, initially zero. A pulse adds one unit uniformly over 2 ms. Each undirected bond holds one signed number p, initially zero, with p_ji = −p_ij. For every neighbour j the outgoing flux from i is

    F_ij = (4/ms) a_i [1 + 0.5 tanh(p_ij)]
    da_i/dt = input_i − a_i/(80 ms) + sum_j (F_ji − F_ij)
    dh_i/dt = (a_i − h_i)/(12 ms)
    dp_ij/dt = (h_i a_j − h_j a_i)/(1 ms).

Amounts are in units of one pulse, p is dimensionless. Measure a. Use pauses of 2 and 8 s. The designer supplies diffusion, loss, local lag, signed comparison, storage and bounded drift. Both ends can compute opposite updates from their own and their neighbour's two fields. There is no preferred orientation.

A rise at i followed by one at j should bias later transport towards j. Overlapping clouds may therefore write a broad forward bias between A and B. A single source also writes outward on both sides. Those changes could dominate, or faster flow could carry activity past B and reduce the integral. Inspect the signed bond profile after subtracting shuffle, the peak and the integral separately. Negating p after training should reverse local drift. Replacing h by a makes writing identically zero. Unlike the first proposal there should be no narrow moving patch. Diffusion over 24 sites takes roughly 72 ms by the mean square displacement, so test a 72 ms lag as a separate prespecified comparison if 12 ms gives weak overlap, extending episode spacing by 60 ms.

## 3. A material that remembers only how easily each site excites

Try removing directional memory altogether. Each site stores activity a, a fading trace h and a persistent sensitivity m, all initially zero. Time is in ms. A pulse supplies I = 1 for 2 ms, otherwise zero. Add overlapping inputs. Let b be the larger activity of the two neighbours. Use

    q = max(0, (0.99 + 0.01 m) b − 0.002)
    da/dt = [max(q, I) − a] / (1 ms)
    dh/dt = (a − h)/(12 ms)
    dm/dt = (1 − m) h max(0, da/dt).

Read a. The derivative in the last line is the site's current computed rate. The designer supplies threshold, attenuation, relaxation, trace and reinforcement during a rise. There are no bond variables or separate directions.

Two successive rises should sensitise sites more than one. The second source might leave an asymmetric sensitivity profile where the first pulse primed it. A fixed subtraction early in a journey is attenuated by later multiplications. A late subtraction hits in full. An easy stretch followed by a lossy one should thus be more favourable than the reverse for a slowly varying signal. A linear reciprocal chain with equal input and readout cannot do this through a static change of diagonal gains alone. Test the proposed nonlinear effect by reflecting the interior sensitivity profile, leaving endpoints fixed, and varying probe strength from half to twice normal. Expect strong dependence on probe strength if this works.

This is the least promising initial setting. Activity may fade before the two pulses overlap, leaving only contact changes. Measure maximum penetration on a blank ring first. A persistent active state would also fail retention. As a diagnostic only, impose an artificial ramp of m from zero to one along the interior arc and probe both ways. If even that ramp cannot distinguish direction, separate the failure to read a pattern from failure to write it. Never count an imposed pattern as learning.

## First choice

Start with the two speeds. It has the clearest prediction before fitting anything. Verify the isolated pulse range, then use one A,B pair without distractors to locate the changed sites and compare with the sum of changes from isolated A and isolated B on separate blank rings. Run the full matched protocol before drawing conclusions. A moving, erasable interior patch would explain both storage and use. Even a success would leave open whether the simpler scalar material can dispense with the two travelling channels.
