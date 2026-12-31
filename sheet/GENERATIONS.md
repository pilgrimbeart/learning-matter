# Can a memory survive its parents?

## What counts as a generation?

Start with two open sheets of 41 × 41 cells. Give one a collision, leaving a line and scattered changes in the emission threshold q. Leave the other blank. Both start each subsequent wave with full fuel and no flame.

1. Mark the addresses of all changed cells in **either** parent sheet, before any further writing.
2. Send waves from (8,8) through both sheets. Keep the learning rule running. Use identical random draws on both.
3. After recovery return q to 0.30 at every marked address on **both** sheets. This also deletes any reinforcement at those addresses.
4. Take copies for frozen probes. Only the two remaining q maps continue to the next round.

No cell can carry its own q into the next generation. An address erased in one round may be written again later. The rule asks whether the effect can pass through other sites. The experimenter supplies the taps and erasures. The sheet has no generational clock, eraser or access to the comparison.

[Predictions made before the runs](GENERATIONS_PLAN.md) · [Previous experiment](OFFSPRING.md) · [Reproduction](#reproduce)

## What the sheet looks like after each erasure

![The two stored fields and their difference before and after each generation is erased](generations.gif)

Watch the right panel when the parent is erased. The two sheets still accumulate plenty of marks. The question is which of them depend on the original collision. Seed 2801, step 10 ms, 32 waves for G1 and eight per generation thereafter. After G1, 862 sites differed by at least 0.001. After G5, 31 did. The first two panels show 0.30 minus q. The third shows the absolute difference in q. Run `python3 generations_movies.py` after generating the data below.

## Can a wave tell?

![Test waves pass through fully recovered sheets after one, two and five erasures](generations_probe.gif)

Each probe is a single point at (20,3). The square measures first emission at (20,37). Learning is disabled during the probe. Seed 2801 at 10 ms, first of three read streams, same history as above. A positive saving means the collision history gives an earlier flash. We also checked first emission times across all 1,681 sites.

| Generation | Mean sites differing by ≥ 0.001 | Detector saving | Mean absolute arrival change across sheet |
| --- | ---: | ---: | ---: |
| G0, original collision | 100 | 37.8 ms | 11.7 ms |
| G1, original sites erased | 826 | 49.4 ms | 16.5 ms |
| G2 | 87 | 11.1 ms | 3.2 ms |
| G3 | 123 | 1.7 ms | 1.5 ms |
| G4 | 58 | 0.6 ms | 0.6 ms |
| G5 | 37 | 0.0 ms | 0.5 ms |

Six histories at 10 ms, three probes each. Averages can be smaller than a simulation tick. G2 led in all six matched histories. Across unmatched histories the collision sheet was faster in 16 of 30 comparisons, tied once and slower 13 times. By G3 the split was 15–15. These comparisons reuse the same six histories. They do not constitute independent trials. At G5 the averages tied in all six matched histories.

At 5 ms, the two shorter-block repeats gave an average advantage of 8.3 ms at G1, −0.8 ms at G2 and zero thereafter. G5 had one site above the 0.001 criterion in one history and none in the other. The criterion describes size. It does not imply exact equality.

[Stored differences](generations.csv) · [Probes](generations_read.csv) · [Independent comparisons](generations_rank.csv)

## What changes with sustained exposure?

![The same initial collision under shorter and longer writing blocks and a separate checkerboard control](generations_compare.gif)

The left and middle sheets start with seed 2801 at 10 ms. The right uses seed 2901 and a fixed checkerboard. These are differences in q after each erasure. Each image has the same scale, including the faint final frames.

With **32 waves every generation**, G2 was markedly different. Four 10 ms histories, including two added after seeing the first two, gave the following averages.

| Generation | Sites differing by ≥ 0.001 | Detector saving | Mean absolute arrival change across sheet |
| --- | ---: | ---: | ---: |
| G0 | 94 | 35.8 ms | 12.8 ms |
| G1 | 817 | 60.0 ms | 16.0 ms |
| G2 | 145 | **210.8 ms** | 88.3 ms |
| G3 | 565 | 17.5 ms | 46.8 ms |
| G4 | 82 | 0.0 ms | 4.0 ms |
| G5 | 264 | −4.2 ms | 9.9 ms |

G2 saved 350, 350, 46.7 and 96.7 ms. The first two histories overstate the typical effect in this small sample. G3 had more differing cells and a smaller timing signal. At G4 all four paired averages tied. At G5 one was slower and three tied. Even without a reliable effect at the detector, the histories still influence arrival times in other places.

The erasure protocol alternates dense and sparse maps. In seed 2801 the first generation occupied 1,198 cells across the pair. G2 could therefore write surviving marks in at most 483 cells. Its 284 occupied sites left 1,397 sites available to G3. The changing counts alone cannot demonstrate growth or an intrinsic oscillation.

## Where do later differences survive?

![The lightest sites are saturated. The last panel shows the difference between the two sheets](generations_space.gif)

Seed 2801 at 10 ms with 32 waves each time. White shows the lower limit of q. The gold panel uses a different scale to show differences between the two sheets. A cell at the floor on both sheets cannot contribute a difference. The square is a measurement overlay. Run `python3 generations_space.py`. [Spatial counts](generations_space.csv).

At G5 the outer five rows or columns occupy 43% of the sheet but contain 897 of the 1,056 sites differing by at least 0.001 across the four 10 ms histories (85%). In each interior, 697–768 of 961 sites had reached the floor in **both** sheets. At 5 ms, no sites were at the floor in G5 and only 70 of 198 differences were near the edge. This spatial result depends on the simulation step.

## How robust is the second-generation gain?

Two checks put limits on the result.

* **Finer time step.** With the same seed 2801 and 32 waves throughout, G1 saved 3.3 ms and G2 saved 8.3 ms at 5 ms resolution. At 10 ms those savings were 46.7 and 350 ms. Halving the step also changes the rate of independent random draws. This is a sensitivity check, not a convergence demonstration.
* **Fixed space.** We allowed alternate halves of a checkerboard to carry q, irrespective of which sites were previously marked. This removes the need for a mask that depends on the pair's history. With 32 waves, the one 10 ms run saved 16.7 ms in G1 and 163.3 ms in G2, then zero in G3–G5. With eight waves throughout, both 10 ms runs and the 5 ms run tied at G2. The shortage of available sites alone cannot explain the gain.

## Did the memory return to its original sites?

![Read the complete G2 map, its original footprint, everything outside the footprint and a random erasure](generations_return.gif)

At the end of G1 every site marked by the initial collision had exactly virgin q on both sheets. Nothing was left there to read. After G2, 466 of 475 original sites across the four 10 ms histories had been written again on at least one sheet. The last column shows their original footprint for reference. Both branches are masked identically, with fresh fuel and learning disabled. Seed 2801, 10 ms. Run `python3 generations_return.py`.

| G2 probe on diagnostic copies | Mean saving, four 10 ms histories |
| --- | ---: |
| Keep everything | 210.8 ms |
| Keep only sites marked in G0 | 174.2 ms |
| Keep only sites outside G0 | 37.5 ms |
| Erase an equal number of other occupied sites at random | 179.2 ms |

The random cut uses one sample per history, seed 90000 plus history. The cuts are nonlinear interventions, so the savings need not add up. In all four histories the original footprint alone beat the remainder alone. The detector is aligned with the original line. Its special sensitivity to the footprint need not hold elsewhere. At 5 ms the footprint alone saved just 3.3 ms.

**Interpretation.** The original collision can influence other sites, and then those sites can influence what gets written back at the original addresses. There was no second collision stimulus. The imposed erasures make these sites available again on both sheets. This demonstrates an indirect effect on later writing, without establishing autonomous reproduction of the original pattern. The strongest signal depends on time step and duration, and the central timing advantage eventually disappears.
## Reproduce

Run from `sheet/` with [requirements.txt](requirements.txt) installed. The first three scripts build Study 19 caches. Skip those three if the cached maps and probes are already present.

```sh
set -e
for study in offspring offspring_isolate offspring_read \
             generations generations_read generations_fixed generations_long \
             generations_report generations_rank generations_space \
             generations_movies generations_return generations_check
do
    python3 "$study.py"
done
```

* The [plan](GENERATIONS_PLAN.md) records predictions, later checks and changes in scope. The main runs reuse [Study 19](OFFSPRING.md) exactly through G1, including its matched frozen reads. They are extensions of those histories.
* Short blocks after G1 use seeds 2801–2806 at 10 ms and 2801–2802 at 5 ms. Long blocks use 2801–2804 at 10 ms and 2801 at 5 ms. The fixed checkerboard starts from a collision restricted to the even half. It uses 2901 and 2902 at 10 ms and 2901 at 5 ms for eight waves each generation, plus 2901 at 10 ms for 32 waves each generation. It changes the initial mark as well as the available space.
* [Sheet.step](medium.py) and [advance](chain.py) are unchanged. Each site updates with probability 0.8 per tick, emitted light has ±1% noise, and q can decrease from 0.30 to 0.22. Open edges. The collision starts at (8,20) and (32,20). Repeated taps are at (8,8), spaced by 15 seconds. [pulse](offspring.py) aggregates fuel refills after all flame dies. Every wave starts with full fuel.
* After G1, and throughout the checkerboard runs, wave j of generation g uses seed 1000 × history + 1000000 + 50g + j, starting at j = 1. Read seeds are 1000 × history + 500 to 502, matched across maps. Probe copies have no learning. Each history contributes equally. Fractions of a tick arise from averaging.
* The broad tests use 8 or 32 waves, not an exhaustive duration search. The whole-sheet timing metric averages absolute differences before averaging histories. The signed endpoint metric is control minus collision arrival time. The count threshold of 0.001 is for reporting only. Erasure uses any change from virgin q.

[Summary](generations_summary.csv) · [Checkerboard](generations_fixed.csv) · [Checkerboard probes](generations_fixed_read.csv) · [G2 site tests](generations_return.csv)
