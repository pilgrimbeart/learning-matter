# Four fingers, eight listening points

Before running. Give each corner of an imaginary square the same number of taps. Pair the corners by rows, columns or diagonals. I expect the bisectors of the pairs to be visible to a new wave from the middle. I am less sure what will happen if one corner calls on its own. Does its old partner respond sooner than the equally distant alternative?

Use the original sheet and learning rule. Each pair gets two turns, with complete recovery between episodes. Keep only q between episodes, as in an indefinitely rested sheet. Compare a blank, the same taps given separately, and the three pairings. Give each read a fresh copy, identical noise and live writing. Record first light at eight compass points and the four taps. Start with seed 101. Check other noise histories and a shorter integration step before drawing conclusions.

After looking at 101, the cross on the diagonal sheet suggests a trap. The line joining A and D is the meeting line of B and C. Predict that pairing B with C alone speeds A → D more than pairing A with D alone. Keep counts the same by giving the other two inputs separately. Read both diagonals, comparing with the original blank and both-paired histories, on copies with fresh read noise. No conditioning on arrival times.

One loose end. In the equal-count comparison A and D were still tapped separately. Leave them completely untouched by the experimenter during training. Expect the effect to remain after B+C alone. Compare with B then C separately. Also sample the first and second simultaneous exposures to see how quickly anything appears. Read from A as above.

## The sheet remembers which inputs coincided

![Four turns with three different pairings](pair_training.gif)

A and B are the top two points. C and D are the bottom two. Gold shows flame. Blue shows the decrease in q, the emission threshold. Two turns write one example of each pair. The next two repeat them. Contact counts are identical across sheets. No clock, coordinates or recording sites are supplied to the cells.

![Centre read after matched exposure](pairs.gif)

Mean time from a new central strike to first emission, in simulated seconds across three noise histories. Each group averages its two or four recording sites. The diagonal sites are at radius 33.94 cells, the others at 34. Compare each column across histories. The films show seed 101.

| History | North and south | East and west | Four diagonals |
|---|---:|---:|---:|
| Fresh | 3.290 | 3.280 | 3.314 |
| Each tapped separately | 3.281 | 3.265 | 3.299 |
| Rows | 2.995 | 3.238 | 3.251 |
| Columns | 3.241 | 3.005 | 3.249 |
| Diagonals | 3.074 | 3.086 | 2.946 |

The fastest group followed the collision lines in each of the three runs per pairing. The one-corner test was less convincing as evidence for learning a partner. With columns paired, A's partner C beat B by just 0 to 7.5 ms, including one tie. All recording sites eventually emitted in the centre tests. What changed was timing.

## The other pair matters more

![Change which diagonal pair was trained and probe A](other_pair.gif)

Give A and D simultaneous taps and tap B and C separately. Then reverse those roles on a fresh sheet. From A to D, the second history saved 0.325, 0.300 and 0.380 s over the first. From B to C the advantage reversed (0.395, 0.320 and 0.3675 s). The second probe used separate copies of the same three histories. These six comparisons share three noise seeds.

![No direct training taps at A or D](untouched.gif)

Drop all training taps at A and D. The waves from B and C can still reach them. First emission time at D after a new input at A follows.

| Seed | B, C, B, C separately | Together once | Together twice |
|---|---:|---:|---:|
| 101 | 5.600 | 5.485 | 5.240 |
| 127 | 5.630 | 5.530 | 5.300 |
| 163 | 5.650 | 5.4975 | 5.230 |

Two joint presentations beat equal separate exposure by 0.330–0.420 s. Only the outer columns match tap counts. The middle column is a snapshot after the first joint event.

The waves from B and C meet along the perpendicular bisector, which happens to run through A and D. Extra light there lowers q under the existing rule. A later wave travels along that change. The geometry was supplied. The sheet retains a spatial trace of coincidence. The observations give no evidence that the sheet identifies the participants, learns a goal or predicts the next input. The rule only lowers q, so indefinite retention at rest is built in. There is no test here of overwriting or forgetting.

## Reproduce

Run from sheet/ with NumPy, SciPy, Pillow and DejaVu Sans.

```sh
python3 pairs.py
python3 other_pair.py
python3 untouched.py
python3 pair_training.py
python3 pair_movies.py
python3 pair_movies.py cross
python3 pair_movies.py untouched
python3 check_pairs.py
```

[Eight sites and four contacts](pairs.csv) · [Diagonal controls](other_pair.csv) · [Two training contacts](untouched.csv)

81 × 81, seeds 101 and 127 at 5 ms, 163 at 2.5 ms. The latter changes both noise and step. Standard 80% updates and ±1% emitted light noise. Every episode ends at zero flame. Start the next with full fuel, retaining only q. Seed offset 1000 per training turn, 50000 for the initial probes and 90000 for the diagonal controls. A fresh copy of the rested state for each probe prevents probes from training one another. Writing remains enabled. A blank copy is equivalent to resetting all q before the probe. First emission means flame above q − 0.02 after an update. Nothing measured feeds back. The movies slow near first arrivals and omit recovery intervals.
