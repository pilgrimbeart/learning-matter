# What can one more tap do?

## Before intervening

Reproduce the 2203 trajectory from Study 16. At 60 s after its last 5.6 s window, look for a rotating tip. Fork the complete state, including the random stream, and add at most one point strike at different places and times spanning one turn. Expect a tap near the tip to matter more than one near the boundary. Look for stopping, changes of rhythm, reversal and splitting. Compare with leaving it alone. Measure persistence after the input, rather than counting a passing wave as a new oscillator. Recheck interesting cases with fresh future noise. Try a point tap after natural extinction too. All measurements are external.

## Locations chosen from the unperturbed movie

A positive winding circles near (9,22), with occasional short-lived negative windings near the edge. Test the orbit centre, two points on its path, the nearby boundary, the sheet centre and the far side every half second from 60.0 to 65.5 s. Inspect 24 seconds per intervention. Same absolute endpoint for matched pairs within each offset.

## Extinction and restart prediction

Follow the untouched simulation through its previously measured end. Try the same six sites 0, 2, 4, 6 and 14 seconds after the last flame vanishes. Some energy gradients may remain immediately afterwards. Predict that a fully recovered sheet gives only one expanding wave. On the still-moving sheet also try changing only the future random draws. Compare the lifetime with that of the apparent oscillator.

## The last turns

No early tap stopped the wave within 24 s. In the unperturbed ending the rotating tip approaches the left edge. Try (1,20), (4,23), (8,20) at 0.5 s intervals from 230 to 235.5 s after the last input window, and compare the time to extinction against leaving it alone (245.49 s). Observe until 260 s. Predict larger changes in lifetime here than in the stable early turns. Recheck the biggest change with different future noise. Check the centre's skipped beat early on too.

## Do different histories leave different ongoing rhythms?

Compare stopping the same 5.6 s train after 14, 18, 22, 26 or 30 taps with omitting tap 15 when present. Observe for 45 s after the last input window. Expect more variation in survival than in the period of any continuing rotation. Keep the 2203 history and 10 ms step fixed. This is a within-run comparison.

## One beat disappears locally

![The wave washes over a dark centre cell on the right, and the next pass lights it again](turn_miss.gif)

Watch the white square at +3.5 s. On the right one cell stays dark while the front passes over it. The next front lights the cell on both sheets at +9.31 s. The two sheets differ by one extra centre tap at the start of the film. The ring marks the tap. Both continue to rotate.

In the original run the centre would have emitted at +3.49 s. An earlier stimulus can consume fuel silently while a cell recovers, as in [Study 14](QUIET.md). Of the 1,681 cells, at most two differed in emission status at any one of the 240 sampled frames. The missing local pulse is easy to overlook in the movie. The two detector bars underneath show it directly.

We replayed this intervention on the same state with 12 new random streams. In every pair the control centre emitted twice in 12 s and the tapped centre only once. The second arrival matched to within one simulation step (10 ms). That tests sensitivity to future noise. It does not show generality across independently formed spirals.

## What the other taps did

Six sites times twelve offsets gave 72 attempts. Cells accepted 42. A strike requires zero flame and at least 0.12 fuel. In 32 cases the subsequent emission movie differed from the matched control. All 72 were still active after 24 s. At the centre, offsets 2.5 through 4.0 s in 0.5 s steps suppressed the next local return. At 4.5 s the centre lit at +0.32 s instead of +1.49 s, then returned at +7.26 s versus +7.31 s. The clock here starts at each intervention.

No enduring reversal, split or new tempo stood out. As a check on rotation we measured the winding of the smoothed fuel and flame field around (0.48,0.14) on every square of four cells. Gaussian smoothing σ = 1.2 cells is for measurement only. A positive winding was present in every 100 ms sample of the last ten seconds of every early run. Additional windings appeared transiently, including near the edge without a tap. At most 43 of those 100 samples in any early run showed multiple windings. Counting such points cannot by itself identify independent oscillators.

## Can one tap buy another turn?

![One extra centre return after a late tap on the left of the sheet](turn_extra.gif)

The original wave dies 311.09 s after the final driving tap. We tried 36 interventions in the last turns. One tap at (8,20), 299.60 s after the final driving tap, moved extinction from +11.49 to +17.48 s relative to that intervention. One more wave passed the centre. The other 35 attempts left the extinction time unchanged.

The effect **did not survive the noise check**. In twelve new pairs starting just before the intervention, both members of each pair died at the same time. One pair lasted an extra turn even without the intervention. The movie illustrates how sensitive a particular trajectory can be.

## Can one tap restart it?

![The same tap immediately after extinction and two or fourteen seconds later](turn_restart.gif)

We tested the same six sites 0, 2, 4, 6 and 14 s after natural extinction. In 27 of 30 runs a pulse passed the centre once. None passed it twice and every sheet was quiet within 6.07 s. The film shows (9,22), near the earlier orbit centre. Launching another expanding wave was easy. Recovering the rotating pattern was not.

## What if we stop driving sooner?

![The first twenty seconds of four continuations after removing the drive](turn_endings.gif)

Using the same training, we let the input end on different beats. The table counts new centre emissions in 45 s starting one interval after the last driving tap. Only the complete 30-tap history was still active at the end of observation.

| Last beat | All taps | Tap 15 omitted |
| --- | ---: | ---: |
| 14 | 1 | — |
| 18 | 0 | 0 |
| 22 | 2 | 0 |
| 26 | 0 | 0 |
| 30 | 8 | 3 |

The last two 30-beat histories had similar early return intervals, roughly 5.8 s. Their lifetimes differed greatly. There is no evidence here of selecting between two stable frequencies.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run the following. First run `python3 train_beats.py` if Study 16's cached movies are absent.

```sh
python3 turn.py
python3 turn_scan.py
python3 turn_restart.py
python3 turn_late.py
python3 turn_noise.py
python3 turn_history.py
python3 turn_report.py
python3 turn_movies.py
```

[Early scan](turn_scan.csv) · [Late scan](turn_late.csv) · [Restarts](turn_restart.csv) · [Paired noise checks](turn_noise.csv) · [Stopping histories](turn_history.csv)

Reproduce [Study 16](RHYTHM.md), seed 2203, 10 ms, 30 centre taps 5.6 s apart, unchanged open sheet, 80% updates and ±1% emitted light noise. All first 720 saved frames after the final input window match. Study 16's exceptional case did not recur at 5 ms, so these results concern this particular 10 ms trajectory. Branching copies all state. No cells are reset. The noise checks replace only future draws with seeds 2301–2312, shared within each pair.

CSV time units are **10 ms steps**. Offset zero is 65.6 s after the last tap for the early scan and 235.6 s for the late scan. The missed beat movie starts at 68.1 s. The six early sites are (9,22), (11,18), (7,26), (1,22), (20,20) and (35,20). Negative coordinates mean no intervention. End is relative to the late scan origin. Restart delays start at extinction. Active indicates that some flame remains at the observation limit. Plus, minus and multiple count samples with the corresponding windings over the final ten seconds or the available shorter record. Movies show emitted light only. The observers never affect the dynamics.
