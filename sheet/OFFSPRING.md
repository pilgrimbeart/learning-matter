# Can one memory write another?

**Yes, in a limited sense.** A collision changed where later waves wrote, even in cells that the collision left untouched. Erasing every original mark left a measurable timing advantage. We found a narrow, consistent change beside the original line and a much broader, irregular effect downstream. We did not find a second copy of the line.

[Predictions and apparatus](OFFSPRING_PLAN.md) · [Earlier reinforcement test](SEED.md) · [Reproduce](#reproduce)

## Watch the persistent variable

![Flame, fuel, stored change and the difference between learning sheets](offspring.gif)

Start two waves together at (8,20) and (32,20). They meet near the middle. Now wait for complete recovery and send 32 isolated waves obliquely from (8,8). We use the same noise on the three sheets for every subsequent wave.

* **A** keeps learning after the collision.
* **B** keeps the original threshold map frozen after the collision.
* **C** starts blank and learns from the same 32 waves.

The third column shows 0.30 − q. A brighter site emits at a lower flame level. The last panel shows the absolute difference between A and C. The film follows the collision and waves 1 and 32. The intervening frames show the recovered sheets after each wave. All fuel is restored by the sheet itself. We checked every cell before every strike.

Seed 2801 at 10 ms. Run `python3 offspring.py` and `python3 offspring_movies.py`. [Raw measurements](offspring.csv).

## Erase every original mark

![An intact probe, complete original-site erasure, strip erasure and distant sites in isolation](offspring_read.gif)

The original collision leaves scattered changes as well as a line. B tells us exactly which cells changed. At 10 ms the initial mark covered 108–142 of 1,681 cells. After 32 waves, 769–877 **other** cells differed between A and C by at least 0.001 in q. At 5 ms the count fell to 298–346. Neither a changed cell count nor a speckled picture establishes a functional structure.

So we restored q to 0.30 at **every** originally marked cell, making the same erasure on C. We froze learning and sent one wave from (20,3) to (20,37). The table gives mean milliseconds saved at the detector. Each sheet gets three new paired noise streams.

| Comparison | Six histories at 10 ms | Two at 5 ms |
| --- | ---: | ---: |
| B versus blank, original collision alone | 37.8 | 45.8 |
| A versus C, after 32 waves | 132.2 | 75.8 |
| A versus C, after erasing all original sites | **49.4** | **8.3** |

After erasure all six 10 ms histories gave an earlier arrival on average, ranging from 6.7 to 76.7 ms. The two finer runs gave 3.3 and 13.3 ms. Some individual probes failed. **The advantage is sensitive to time step.** The controls differ, so subtracting the rows cannot partition the effect into additive contributions. With identical draws the 19 s gap reproduced all stored maps from the 15 s run exactly.

The strictest test retained only sites outside the direct light range of every original mark. This left just 0–19 eligible cells at 10 ms. Only one of those sites across six histories differed by at least 0.001. The scattered original marks make this a poor test of distance. We therefore isolated the line itself.

Seed 2801 at 10 ms, first read. Run `python3 offspring_isolate.py`, `python3 offspring_read.py` and `python3 offspring_probe_movie.py`. [Read data](offspring_read.csv).

## Which side remembers?

![Mirroring only the point of illumination reverses the side on which distant changes appear](offspring_reverse.gif)

On a diagnostic copy, keep only the q values in columns 19–21 of the initial collision. Everything else starts blank. Apply the same 32 waves and compare against C. The line can illuminate up to six columns away. Count cells where the two maps differ by at least 0.001 in two equal regions of 492 cells each, columns 0–11 and 29–40. Neither region can receive light directly from the line.

| Repeated input | Left region | Right region |
| --- | ---: | ---: |
| (8,8), six histories at 10 ms | 0–3 | 282–310 |
| (32,8), two histories at 10 ms | 293–305 | 0 |
| (8,8), two histories at 5 ms | 0 | 135–140 |
| (32,8), one history at 5 ms | 112 | 0 |

Moving just the tap reverses the effect. The line and random draws stayed in place. Seed 2801 at 10 ms. Run `python3 offspring_reverse.py`. [Reversal](offspring_reverse.csv).

![The downstream changes repeat in location but independent noise is larger](offspring_wake.gif)

These are absolute differences. The collision can make an individual cell write **less** as well as more. Ordinary differences between two unseeded sheets with independent training noise are larger and cover both sides. A difference map is available to the experimenter only. It does not show that a single sheet can infer which direction the wave came from.

When we kept only the two distant regions and reset the rest to blank, a vertical probe at x = 32 arrived between 26.7 ms later and 33.3 ms earlier across the six 10 ms histories, averaging the three probes per history. Timing changes survived, but their sign was inconsistent. The same probe at x = 20 showed no difference at its endpoint. The distant regions alone do not account for the original central advantage.

Run `python3 offspring_wake.py`. [Isolated line and noise controls](offspring_isolate.csv).

## The consistent change was just upstream

![Average extra writing by column with the three original columns excluded](offspring_profile.gif)

The solid curve shows the **signed** extra fall in q. The strong peak in column 18 lies immediately before the line as the wave approaches from the left. The more striking downstream pattern mostly cancels out when averaged this way. Run `python3 offspring_profile.py` for the six 10 ms histories. [Profiles](offspring_profile.csv).

![One column transferred to two otherwise blank sheets, showing a failed probe](offspring_column.gif)

We transferred column 18 alone to a blank sheet, compared it with column 18 of C on another blank sheet, and sent a wave along each column. We repeated this with column 22 on the opposite side. The movie shows a failure in seed 2801, where the first probe arrived 10 ms later.

The six original 10 ms histories gave a 32.2 ms average saving along column 18. We chose the location after seeing those maps. In two **new** histories the savings were only 3.3 and 6.7 ms. Column 22 did better in both (20.0 and 13.3 ms). At 5 ms, column 18 saved 0 and 1.7 ms. The upstream peak in mean writing recurred, but its special timing advantage did not hold up. Run `python3 offspring_column.py`. [Column transfers](offspring_column.csv).

## What this establishes

A stored q pattern can change what later waves write outside it. A later wave can read some of that change even after complete erasure of the parent sites. The spatial extent depends strongly on the direction of illumination. We have no demonstration of a copy, a repeatable distant timing signal, or a chain of independently functioning descendants. The paired controls also expose a weakness of measuring development by the number of affected cells. Ordinary noise can produce an even larger count.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in order.

```sh
set -e
for study in offspring offspring_isolate offspring_read offspring_reverse \
             offspring_column offspring_movies offspring_probe_movie \
             offspring_profile offspring_wake offspring_report
do
    python3 "$study.py"
done
```

All inputs, step sizes and random streams are specified in the [run plan](OFFSPRING_PLAN.md). Main training seeds 2801–2806, finer repeats 2801–2802, longer gap 2801, held-out column tests 2807–2808. The 5 ms runs reuse seed numbers with a different discretisation. All animations are from the simulated fields or their measured profiles. Quantitative results use unrounded maps. The brightness scales clip for visibility.
