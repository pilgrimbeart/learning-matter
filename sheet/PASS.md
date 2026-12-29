# Can a wave be stopped in transit?

## Before running

Send 32 single waves from the left on a 41 × 41 sheet. Copy only their learned q in rows 15–25 into a rested sheet, leaving the launch region and both flanks of the band free of any other changes. The band spans the width so a wave cannot bypass it. Compare with a fresh sheet. I expect the first downward wave to get through a little sooner. A second one near the recovery limit might get through on only one sheet. Check intervals 5.2, 5.4, 5.6 and 6 s, including failures before entry. Count first and second emissions at every cell. Require identical entry at row 8 and inspect the whole width at row 34, as well as the centre. Use matched noise, a second seed and a finer step.

## Before the recovery test

The first histories changed timing but failed to switch a wave in flight. Try a temporary effect instead. Launch two horizontal waves from opposite sides, let them die, then copy both q and fuel in the same middle band. Compare with copying only fuel or only q and with leaving the entire sheet intact. Expect early blockage, then leaks round the sides, then full transmission. Test delays of 4, 4.5, 5 and 6 s from the original taps to a single downward front. Inspect the whole width. An intact sheet that fails to launch does not count as a downstream switch.

## Before looking inside the recovery transition

The 4 s copy blocked the test wave and the 4.5 s copy passed it in the first film. Keep the same temporary fuel field for both conditions. Will a history of 32 left-hand waves change what passes near the transition? Compare q from those waves with fresh q in the band, sampling 4.0–4.5 s in 50 ms steps. Treat this as a test of sufficiency on composite copies. Predict a small earlier opening. Use new read noise, matched across all intervals.

## Before sequential check

The first composite tests show differences near 4.2 s. Instead of combining independent histories, let the collision occur on the actual previously trained or fresh field, at one fixed 4.2 s delay. Compare on new training seeds 1931 and 1949 at 10 ms and 1931 at 5 ms, four new paired reads each. Expect an advantage from training. As above, restore the exterior to isolate passage and retain an untouched whole-sheet control.

## The wave gets there. Does it get through?

![Matched incoming waves. One dies at the band and the other breaks through on the right](pass_switch.gif)

Watch the right edge of the trained sheet around 3 s. A small part of the front survives and spreads across the far side. In both panels the incoming wave has already travelled seven rows before the first measurement. Its arrival times at all cells through row 8 are identical. Only the stored emission threshold q in the dashed band differs at launch. Fuel is identical, and all cells use the same dynamics.

**The experimenter isolated the band.** On a 41 × 41 open sheet it occupies rows 15 through 25, across the full width. There is no route around the ends, and the light kernel reaches only six rows. We placed a recovering fuel field in that band and kept the surrounding sheet fresh. The band itself is wider than the light radius. The right panel also carries the thresholds from 32 isolated waves from (3,20). No gate or boundary was added to the cell rule.

We sampled eleven delays from 4.0 to 4.5 s, each with three matched noise draws on each of three training runs. All 99 paired waves reached the entry row. At exit row 34, all 41 cells lit or none did.

| Outcome | Pairs |
| --- | ---: |
| Neither passed | 53 |
| Only trained passed | 31 |
| Only fresh thresholds passed | 0 |
| Both passed | 15 |

The film uses seed 1901, 10 ms, delay 4.2 s, replicate 3. The 99 pairs reuse fields and random streams across delays. They describe the sampled transition, not independent estimates of a general success probability. The control has fresh thresholds, not fresh fuel.

## How we got here

![The second wave also crosses when both sheets start fully fuelled](pass_rest.gif)

First we tried a fully fuelled sheet. Seed 1901, 10 ms, replicate 0, gap 5.6 s. The first wave reached the centre of row 34 an average of 34 ms earlier with training across nine matched reads (range 5–80 ms). The second reached row 8 in 0, 2, 9 and 9 of nine trials respectively at the four gaps. Every one reaching that row reached row 34 on both sheets. No switching in transit.

![Recovery after side taps, with an intact sheet on the right](pass_recovery.gif)

Next we tapped (3,20) and (37,20) together. The middle lost fuel as the fronts met. At a chosen delay we retained q and fuel in the band, restoring the exterior. Seed 1901, 10 ms, replicate 0. The movie clock starts with the downward test, after the stated delay. The third panel shows what happens without that intervention.

| State retained | 4 s | 4.5 s | 5 s | 6 s |
| --- | ---: | ---: | ---: | ---: |
| Fresh throughout | 9 | 9 | 9 | 9 |
| Band q only | 9 | 9 | 9 | 9 |
| Band fuel only | 0 | 7 | 9 | 9 |
| Both in band | 0 | 7 | 9 | 9 |
| Whole sheet intact | 0 | 0 | 0 | 0 |

Counts of nine reaching row 34. Only the intact sheets failed before row 8. This led to the finer sweep above, using the same fuel but stronger prior training. **Recovery creates the opportunity to switch. Previous experience changes when the band becomes passable.**

## Does the order of experiences work on fresh seeds?

![Same sequence of experiences, including a failure on the second seed](pass_sequence.gif)

For this check we let the two opposing waves travel through the sheet after the 32 training waves or on a fresh sheet. We kept both q and fuel from the resulting band together. We still restored the exterior before the test. The film shows replicate 0 at 10 ms.

| Seed and step | Untrained passes | Trained passes |
| --- | ---: | ---: |
| 1931 · 10 ms | 0/4 | 4/4 |
| 1949 · 10 ms | 0/4 | 0/4 |
| 1931 · 5 ms | 0/4 | 3/4 |

Every wave entered the isolated test region's approach with matched timing at row 8. Of the 24 intact controls, none reached row 8. Unlike the composite comparison, prior training can affect both fuel and q in this check. A reliable switch on an undisturbed sheet remains an open question. The transistor analogy captures control over transmission. We have no demonstration of gain.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in order.

```sh
python3 passage.py
python3 recovery.py
python3 transition.py
python3 sequence_pass.py
python3 pass_report.py
python3 pass_movies.py
```

[Rested pairs](passage.csv) · [Recovery](recovery.csv) · [Delay sweep](transition.csv) · [Sequential check](sequence_pass.csv)

Use the unchanged [dynamics](medium.py) and [writing rule](chain.py), 80% updates and ±1% light noise. Times in CSV files are milliseconds from the first vertical tap, with zero for no emission. Launch the entire row 1. For the first three experiments use 1901 and 1913 at 10 ms and repeat 1901 at 5 ms. Read replicates are 0–2 except 3–5 in the sweep and 0–3 in the final check. The training seed controls the single waves with fuel restored between trials. Add 10000 plus replicate for rested reads, 20000 for the horizontal collision and 30000 plus replicate for recovery reads. All paired comparisons share noise. Numerical resolution and noise histories change together in the finer runs. The films show flame, including subthreshold flame. Statistics count entry into light emission. No observer feeds back.
