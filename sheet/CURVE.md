# Does a memory keep its bend?

## Before running

Delay the right tap by 1.1 s. The left wave should push the meeting line rightward, especially far from the two sources. Expect repeated crossings to reinforce the bend. Compare both directions and the same two taps given far apart. Compare writing along the estimated meeting line with a straight vertical strip through its waist. Look at where the strongest writing actually lands. Test a later wave from top to bottom and a flat left-to-right front on rested copies. A faster arrival is plausible. A focus would require a front bending inward, not just a uniform advance. Check a fresh seed and a finer step.

## Pulse-pair prediction before trying it

The transistor analogy suggests a stricter test. At the waist (27,20), launch two taps 5.6 s apart, the recovery interval from Study 2. Does the second reach (27,37) more often after the crossings? Predict yes. Count all attempts and separate source emission from remote arrival. Use both directions and both histories, with and without crossings, eight matched noise draws per sheet. No reset between the two pulses.

## Localisation check

Early pair trials reverse between seeds. Does success follow q at the launch cell? On copies of the collision and separate maps exchange only the starting value at (27,20) before either pulse and replay with identical noise. Predict the result usually follows the donated value. This intervention is external to the material.

## The switch is at the launch site

![Two taps on each sheet before and after swapping the launch cell's threshold](curve_gate.gif)

Watch the second tap. In the first row the collision sheet launches a travelling wave and the separate sheet fails. In the second row the outcome reverses. Now look at the right half. The only change before the two taps was to exchange one cell’s q between copies. The outcomes trade places too.

Here are second arrivals out of eight, collision / separate. The film shows replicate zero in the last column for the two 10 ms rows.

| Seed and step | Before crossings | 32 from left | 32 from right |
| --- | ---: | ---: | ---: |
| 1801 · 10 ms | 8 / 1 | 8 / 5 | 8 / 2 |
| 1817 · 10 ms | 1 / 8 | 8 / 8 | 1 / 8 |
| 1801 · 5 ms | 6 / 1 | 7 / 1 | 7 / 1 |

Every second tap produced light at its source, even when it failed to reach the detector 17 cells away. Of 72 matched comparisons, 47 disagreed about whether the second pulse arrived. In **all 47**, exchanging the one value reversed both outcomes. The other 25 pairs kept their outcomes. Even the second emission time at the source matched its donor exactly. These are repeated reads on a small set of fields under matched noise. Only the initial q was exchanged. Writing remained active during both pulses.

This extends the [one-cell result](../NOTEBOOK.md#a-learned-change-in-one-cell-can-admit-a-second-pulse) to an irregular curved trace. The analogy with a transistor works for control over transmission. Here the control is a stored threshold at the point where a wave starts. We have no demonstration of gain or of a wave being switched halfway along its path. The table also rules out a simple claim that extra traffic always opens the gate.

## Does the mark straighten?

![The delayed collision followed by the extra writing over separate taps](curve_memory.gif)

The first scene is seed 1801 at 10 ms. The second shows the mean difference across all three runs. Grey means equal writing, white more after collision and black more after separate taps. Display contrast clips at roughly ±0.011 in q. No curve was supplied to the cells.

After seeing the first map I chose an approximate hyperbola for measurement. Its centre column at row y is the nearest integer to 20 + 6.5 √(1 + (y − 20)² / 57.75), motivated by the difference in distances to the two sources. Compare three columns around it with three around x = 27 over rows 4–36. These strips overlap near the waist. The figures are mean extra falls in q, in thousandths, relative to separate taps. Each entry gives curved / straight.

| Seed and step | Initially | 32 from left | 32 from right |
| --- | ---: | ---: | ---: |
| 1801 · 10 ms | 1.57 / 1.03 | 4.52 / 3.93 | 3.69 / 1.82 |
| 1817 · 10 ms | 1.16 / 0.65 | 3.26 / 1.24 | 2.40 / 1.12 |
| 1801 · 5 ms | 1.25 / 0.96 | 2.40 / 1.90 | 2.10 / 1.82 |

The curved strip retains the stronger signal in all six final comparisons. The waist is clearest. The ends are patchy and the strongest column there varies from 24 to 36. We have evidence for a reinforced bend, with considerable uncertainty about its exact outline.

## Does the curve act as a lens?

![Downward point wave and flat front after crossings from the left](curve_read.gif)

The top row times first emission at the square. The bottom row compares three patches behind the curve. Seed 1801, 10 ms, first read. All isolated waves reached every cell. Each value below averages six matched reads, in milliseconds saved at (31,37) after tapping (31,3).

| Seed and step | Initially | 32 from left | 32 from right |
| --- | ---: | ---: | ---: |
| 1801 · 10 ms | 3.3 | 40.0 | 46.7 |
| 1817 · 10 ms | −8.3 | 18.3 | 15.0 |
| 1801 · 5 ms | 9.2 | 15.0 | 30.8 |

A vertical wave generally arrived earlier after crossings. For the flat front launched at x = 2, the middle of the far side usually got ahead of the flanks, the opposite of the inward bow we looked for. The mean peak incoming light per cell in the centre patch differed by less than 0.002 between histories. No convincing focus in this geometry. The available space beyond the bend is short. Centre and flank patches span x = 35–38 and y = 18–22, 6–10 and 30–34 respectively.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in order.

```sh
python3 curve.py
python3 curve_read.py
python3 curve_pair.py
python3 curve_report.py
python3 curve_movie.py
python3 curve_gate.py
```

[Training](curve.py) uses the [same dynamics](SEED.md) on the 41 × 41 open sheet. Tap (10,20), then (30,20) after 1.1 s or after full recovery. Each crossing starts at (3,20) or (37,20) on a rested copy with only q carried forward. The observer restores fuel before each independent read. Seeds for crossings, isolated reads and paired reads use the table seed plus 10000, 20000 or 30000 respectively, plus the zero-based trial number. Corresponding trials share update and light noise. The 5 ms run reuses a seed at a different resolution. No count here represents independent training across all reads.

[Shape measurements](curve_shape.csv) · [Single waves](curve_read.csv) · [Pulse pairs](curve_pair.csv) · [Swaps](curve_swap.csv). Source 0 denotes no crossings. Pair times are milliseconds from the first tap, with zero denoting no second emission at that site. The pair film samples at 50 ms, skipping alternate frames early and a short quiet interval before the second tap.
