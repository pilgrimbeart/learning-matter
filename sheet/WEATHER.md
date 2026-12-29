# A lifetime of taps

## Before the first film

Give twelve scattered contacts 200 taps each over 1,200 simulated seconds. Four pairs have loose timing relationships, four contacts are independent. Compare with shifting the four followers in time, retaining each train of intervals on a circle. Same noise, same sites. No recovery breaks, hand-painted regions or changes to the cell. At the end stop touching the sheet. I expect the field to get faster in patches and the last fronts to die out. Watch before deciding what patterns are worth measuring. Compare seeds, including a smaller integration step.

## After seeing the first map, before testing single waves

The patches seem to grow together. Can ordinary fronts enlarge them on their own? Keep the field after 180 s of mixed activity, restore fuel and clear flame. Send 40 isolated waves from the centre, restoring fuel and clearing flame between waves. Compare a blank sheet and the same learned values randomly rearranged within each square ring of equal distance to the edge. I expect more writing in the experienced field than the blank one, particularly around existing patches. Shuffling tests whether the arrangement matters. Retain q between waves and use matched random draws. Also measure when each corner first emits.

## The experiment

Each of the 3,721 cells on a 61 × 61 open sheet starts with full fuel, no flame and q = 0.30. Lower q lets a cell shine earlier. As in [the previous study](PARITY.md), when a flame rises through 0.30 the cell subtracts 0.01 times the incident light above 4.5 from q, stopping at 0.22. A cell can only move in one direction. The question is how much of the sheet actually gets there, and when.

The experimenter picks [twelve fixed positions](weather.py). Each gets 200 attempts at uniformly random times on a 10 ms grid. For the first four pairs, 160 of the second contact’s times are tied to the first, with nominal delays of 0, 0.5, 1 or 1.5 s respectively and uniform jitter of ±0.12 s. Wrap times around the 1,200 s interval. In the control, shift each partner’s entire train by 137, 311, 457 or 521 s respectively. This preserves its cyclic intervals. Four other sites run independently in both conditions. All sites talk through the usual light field. Cells receive no labels or timing information.

A tap can start a flame only if the cell is idle with at least 0.12 fuel. An accepted tap need not launch a wave. Each pair of simulations shares the same random updates (80% per step) and light noise (±1%). After 1,200 s we wait up to 60 s for every flame to vanish. With zero flame, fuel can recover but nothing here can ignite spontaneously.

### What the waves do

![First and final 14 seconds of flame with attempted taps circled](weather_fire.gif)

Seed 1601. Both panels skip from 14 to 1,186 s. The rings mark attempts, including those that fail. The two sheets accepted 1,456 and 1,455 of 2,400 taps respectively.

### What survives them

![Persistent changes over twenty simulated minutes with the twelve sites marked](weather_life.gif)

Same runs, now hiding the flame and sampling every six seconds. Look at the fine lines early on and the expanding bright patches which swallow them. At 300 s, 48.5% and 47.4% of cells have used up their whole range. Similar totals can conceal very different maps.

For both 10 ms seeds the largest mean cell-by-cell absolute q difference between conditions among the minute snapshots occurred at 240 s (0.0165 and 0.0164). But comparing *different seeds under the same condition* at that instant gives 0.0175 for the mixed inputs and 0.0184 for the shifted inputs. Individual histories matter here. A visible difference alone gives little evidence of a readable code for pairing.

The 5 ms pair also peaked at 240 s (0.0175). By 1,200 s the three differences had fallen to 0.000108, 0.000056 and 0.000919 respectively. Below, each pair of numbers gives mixed / shifted. The interior excludes the outer three rows on each side.

| Seed and step | At minimum q out of 3,721 | Interior still above minimum out of 3,025 | Unchanged rim out of 240 | Mean emission onsets per rim cell |
| --- | --- | --- | --- | --- |
| 1601 · 10 ms | 3,458 / 3,462 | 0 / 0 | 220 / 228 | 165.7 / 164.3 |
| 1607 · 10 ms | 3,458 / 3,460 | 0 / 0 | 224 / 225 | 166.1 / 163.7 |
| 1613 · 5 ms | 3,290 / 3,288 | 22 / 31 | 234 / 236 | 164.2 / 165.1 |

The finer runs saturated less. Seed and step changed together, so we cannot assign the difference to either alone. Every run was completely dark by 0.39 s after the scheduled cut-off. Some were already quiet at cut-off. We found no continuing activity. These observations leave open what a sparser environment or different geometry would do.

### Why the rim stays dark

The ignition threshold for incoming light is only 0.2. Writing takes more than 4.5. An edge cell loses nearly half of its neighbours beyond the boundary. Even if every remaining neighbour shines at full strength, a straight edge receives at most **4.498** without noise. With every noise draw maximally favourable the bound is 4.543. At a corner even that upper bound is only 2.666.

These values come directly from the normalised one-dimensional Gaussian weights in [medium.py](medium.py). If the centre weight is w, the straight edge retains (1 + w)/2 of the kernel, a corner retains its square and both must subtract w² for self-light. Multiply by gain 16 and maximum emission 0.5. The open boundary supplies this protection. The sheet did not learn to protect its edge.

## Can a single wave write?

![First central wave, time-lapse of the field through forty trials and final wave](weather_probe.gif)

Seed 1601. We took the middle sheet from the mixed run at 180 s. On the right, each square ring around the centre contains exactly the same q values as its counterpart in the middle, randomly permuted. The left sheet starts fresh. All receive the same 40 central taps, one per fully rested trial. No second wave is launched into the first.

The first wave alone changed 174 cells on the fresh sheet, 677 on the experienced one and 810 on the shuffled copy. Look at the central panel as the snapshots advance. The bright areas expand, even though we have stopped presenting the original inputs. On the right the same thing happens without the distinctive pattern of lines.

The table gives the **additional fall in mean q** over 40 waves, excluding all earlier writing. The entire available range on a fresh sheet is 0.08.

| Seed | Fresh | Experienced | Shuffled |
| --- | --- | --- | --- |
| 1601 | 0.01184 | 0.05231 | 0.05323 |
| 1607 | 0.01155 | 0.05035 | 0.05042 |
| 1613 | 0.00253 | 0.03295 | 0.03555 |

Even though it started with less room to change, the experienced sheet wrote 4.4 to 13 times as much as the fresh one. Shuffling retained this susceptibility. It preserves the distribution within each ring, so a role for radial structure remains possible. The magnitude varies substantially across runs.

**The arrangement mattered for timing.** On the first wave, the interval between the first and last corner to shine was 410, 410 and 360 ms on the experienced sheets. Shuffling reduced those intervals to 60, 150 and 40 ms. By wave 40 the intact sheets’ intervals had shrunk to 100, 160 and 125 ms. In the film the first wave reaches the south-east corner first on the intact sheet and the north-east first after shuffling.

An exploratory check on growth looked at untouched interior cells within two cells of q ≤ 0.26. On the first wave 4/28, 9/39 and 8/23 changed, compared with 31/287, 40/279 and 41/541 farther away. The near samples are small and spatially clustered. A single wave can write far from existing patches too.

A coincidence of two launched waves is sufficient in some circumstances, but it is **not required** for writing. Ordinary propagation can change q, and lowering q lets cells emit earlier. A read can therefore alter what the next read will find. The question for the next experiment is how little prior experience can set this process going.

## Reproduction

From `sheet/` with [requirements.txt](requirements.txt) installed, run the following in order.

```sh
python3 weather.py
python3 weather_probe.py
python3 weather_report.py
python3 weather_movies.py
```

[Continuous runs](weather.py) use seeds 1601 and 1607 at 10 ms and 1613 at 5 ms. Tap schedules use seed + 22000. [Isolated waves](weather_probe.py) use seed + 31000 and shuffles use seed + 40000. Each wave gets six seconds. The script checks that the flame has died away and all corners have emitted. Only q carries over. [Analysis](weather_report.py) checks cyclic intervals and monotonicity. [Films](weather_movies.py) use seed 1601. Large arrays are regenerated locally under `results/weather/`.

[Summary](weather_summary.csv) · [Isolated waves and corner times in seconds](weather_probe.csv) · One-second records for [1601 mixed](weather_mixed_1601.csv), [1601 shifted](weather_shift_1601.csv), [1607 mixed](weather_mixed_1607.csv), [1607 shifted](weather_shift_1607.csv), [1613 mixed](weather_mixed_1613.csv) and [1613 shifted](weather_shift_1613.csv). Onsets count transitions into emission, including repeat visits to the same cell.
