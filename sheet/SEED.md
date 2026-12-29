# Can one collision grow?

## Before the first run

Start two waves together on opposite sides of a 41 × 41 sheet. I expect a vertical mark. Send 32 isolated waves from above, from the left or diagonally from the upper left on independent copies. I expect waves along the line to reinforce it more than those crossing it. Compare two taps delivered separately and a fresh sheet. Record q near the line, in nearby and distant strips and arrival at the opposite point. Look for spreading, loss of contrast and changes of travel time. Use matching random draws during reads. Check a fresh seed and halve the time step on the original seed. Restore fuel between trials, carry only q. No cell changes.

## Follow-up prediction after the first maps

The first seed suggests that crossing the trace writes more strongly, yet travelling along it gives a larger timing difference. Will crossing the trace make it easier to read *along* it later? Predict a larger arrival advantage after 32 crossing waves than immediately after the collision. Test the same top-to-bottom wave eight times on independent copies of each map, including the two separate taps, and compare with 32 along or diagonal waves. Use new noise matched across histories. This is exploratory.

## Watch the sheet

![Nine sheets, first wave, change after each trial and final wave](seed_waves.gif)

Seed 1701, 10 ms. The two starting taps are at (8,20) and (32,20), so their waves meet near x = 20. The second row gets the same two taps with full recovery between them. Those two fronts can each traverse the whole sheet, so this matches taps, not local exposure. The bottom row starts fresh. Every column uses fresh copies of the three histories.

The repeated taps come from (20,3), (3,20) or (8,8). These are point sources, so the labels describe the direction towards the centre of a circular front. The listening point is opposite the source through the centre. The diagonal path is 33.94 cells long, the other two are 34. Each wave dies out before the next tap. The experimenter restores fuel. Only the emission threshold q survives.

The film shows the first wave, a time lapse of the stored field, then wave 32. The background during each wave is the field at launch. Brightness saturates at a fall of 0.034 in q to show faint changes. All measurements use unrounded fields.

## Where does the extra writing happen?

![Average change in each column over 32 single waves compared with separate taps](seed_profile.gif)

Average the fall in q down each column over rows 6 to 34, then average the three runs equally. The solid line tracks the collision. Dots show taps given separately. Watch the central peak grow out of the background.

For a numerical comparison, take the fall in q in the central three columns and subtract that on the separate-tap sheet. Positive numbers mean the collision left more writing there. Values below are in thousandths of q.

| Seed and step | Before | 32 along | 32 across | 32 diagonal |
| --- | ---: | ---: | ---: | ---: |
| 1701 · 10 ms | 2.71 | 4.45 | 7.72 | 6.45 |
| 1723 · 10 ms | 3.68 | 4.72 | 11.63 | 12.72 |
| 1701 · 5 ms | 4.11 | 4.70 | 8.12 | 6.30 |

Crossing and diagonal waves strengthened the trace more than waves travelling along it in all three runs. No clear winner between crossing and diagonal. The effect remained local. Six to twelve columns away the differences after 32 waves ranged from −0.86 to +0.11 in the same units. There is little evidence here for an expanding patch. The 5 ms rerun changed the size of the effects, especially the amount of background writing.

## Can another wave use it?

![Top to bottom read on identical copies of the maps after different wave histories](seed_listen.gif)

Every column now gets the same tap at the top. The clock stops separately for each square when its cell first emits. The film shows the first read for seed 1701 at 10 ms. The clocks use the simulation step, the film samples every 50 ms.

Mean milliseconds saved relative to the corresponding separate-tap sheet, on eight matched reads of each stored map.

| Seed and step | Before | 32 along | 32 across | 32 diagonal |
| --- | ---: | ---: | ---: | ---: |
| 1701 · 10 ms | 12.5 | 41.3 | 98.8 | 87.5 |
| 1723 · 10 ms | 35.0 | 71.3 | 182.5 | 193.8 |
| 1701 · 5 ms | 33.8 | 54.4 | 81.3 | 61.3 |

The first pair of clocks in the film tie. After crossing, all 24 paired reads arrived earlier on the sheet with the collision. Those are repeated noise samples on three pairs of maps, including a rerun of one seed at a finer step. They do not represent 24 independent training histories.

One collision can leave a trace that later traffic strengthens in place. The direction that best strengthens it can differ from the direction in which a wave benefits. This comparison varies source location as well as approach angle. It does not isolate a cellular mechanism or show autonomous replay. Reversing the approach and moving the collision off-centre would test how much the geometry matters.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in order.

```sh
python3 seed.py
python3 seed_read.py
python3 seed_report.py
python3 seed_movie.py
python3 seed_profile.py
python3 seed_listen.py
```

[Training and single waves](seed.py) · [Measurements](seed.csv) · [Independent reads](seed_read.py) · [Read times](seed_read.csv) · [Checks and analysis](seed_report.py)

The unchanged [cell](medium.py) and [writing rule](chain.py) use 80% updates, ±1% light noise and open edges. Initial q is 0.30 with floor 0.22. Read the [previous study](WEATHER.md) for the rule. Use the table seeds for the two original taps, seed + 10000 + wave number for each repeated wave and seed + 20000 + replicate (0 to 7) for final reads. Time steps share a seed, not identical physical noise histories. Matched comparisons within each step use identical random draws on each read. Local arrays regenerate in `results/seed/`.
