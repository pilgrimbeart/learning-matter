# What can four waves remember when every pair looks the same?

**A trace survives exact pairwise balance.** A comparison of the two diagonals in the stored material separated all 16 fresh sheets. The same comparison on wave arrival times failed. [Go to the films](#the-lessons).

## Before running

Use B, C, D and E at north, east, south and west, radius 25, centre A silent. Split all permutations into even and odd. Verify identical ordered slot counts for every pair. Present each once, shuffled, using the existing 0.6 s beat. Carry only q between rested lessons. Train two independently shuffled copies per class, with common step noise across classes in discovery, independent streams thereafter. Tap A once after recovery.

I expect a weak difference if a third front blocks a collision. A quarter turn swaps the two classes, as does a reflection across the vertical. A candidate signature is the difference between the two diagonals. Compare mean first-light time on the entire NE/SW diagonal with NW/SE, excluding the centre. Also measure mean absolute differences across the whole sheet within and between classes, and compare each map with the closer discovery template. No search for points or parameters if this fails. Check against changing the presentation order and a shorter integration step. All observers are external.

## Diagnostic planned before comparing the two classes

Could differences come solely from presenting the same pairs in a different order as q keeps changing? Repeat each of the 24 permutations on a virgin copy with the same noise at each step. Sum the first changes in q by class outside the simulation. An additive function of one or two contact times must cancel in this contrast. A nonzero residual implies some effect of at least three contact times within a lesson, even without cumulative history. It cannot by itself show that the effect is readable after training. Run two seeds. Do not feed these sums back into the sheet.

## Exploratory local check

After seeing the discovery movies, find the biggest absolute difference between the two average first-light maps of seed 1409. This picks (11,55). A quarter turn gives (5,11), equally distant from A. Predict a later arrival at the first point for even lessons and an earlier one for odd. The discovery and 1423 measurements were visible before documenting this choice. Reserve 1427, 1429 and 1433 for checking it. Retain the original whole-diagonal check whether or not this fares better.

## The lessons

![Two shuffled schedules producing marks on rested sheets](parity_training.gif)

Take the clockwise order BCDE as even. Exchange any two letters and the parity flips. This divides the 24 orders into two sets of 12. Pick any pair of contacts and fix their two time slots. Exactly two ways remain to fill the free slots. They differ by one swap, so each set contains exactly one. This holds for every pair. A three-contact observer could infer the remaining letter and slot. The experiment cannot distinguish three-way from four-way effects.

Each film panel shows one shuffle. Every four-tap lesson starts with full fuel, carrying over the learned emission threshold q. No cell receives a label, a time slot or a parity signal. Gold is flame and blue is the reduction in q. Red squares indicate imposed point strikes. There are 12 lessons per sheet and every tap was accepted. [Schedules and measurements](parity.csv)

## Read with one tap

![One cue and four different presentation orders](parity_read.gif)

The first four sheets (1409) were exploratory. A central tap starts a wave on a recovered copy. Blue marks and wave shapes change even when we reshuffle the same set. A visually striking difference between two sheets would have been weak evidence.

For the next 16 sheets we kept two reference maps from 1409, the first even and first odd sheet. For each measure, assign the closer reference by mean absolute difference over all 3,721 cells. The observer sees the whole sheet. The cells cannot make this comparison.

![First light across all fresh sheets. Column headings give the actual lessons. Labels underneath show the closest reference at the end.](parity_atlas.gif)

| External measurement | Correct on fresh sheets |
|---|---:|
| Closest map of q before the tap | 16/16 |
| Closest map of first light after the tap | 14/16 |
| Which diagonal has lower mean q? | 16/16 |
| Which diagonal has later mean first light? | 6/16 |

The two diagonals were proposed before training. We used the direction of the difference from the exploratory batch. The q comparison is a secondary observation. The NE/SW diagonal had lower mean q after even lessons and NW/SE after odd. The arrival-time version of that simple test did poorly. The more elaborate arrival-map comparison called all four sheets in the 2.5 ms batch even. That batch also used different noise and presentation orders, so this alone does not establish a step-size effect.

For the two red-ringed points in the exploratory film, the sign of the time difference agreed with the prediction in 9/12 later cases. The points were selected after seeing the exploratory results, despite our initial preference to avoid a point search. No further point selection was made. [Map distances and site readings](parity_maps.csv)

The average q difference between opposite sets exceeded the average within-set difference in each fresh batch. For first light that happened in three of four batches. In batch 1429 the average difference was 65 ms across classes and 70 ms within. Similarity to the two references is an empirical result for this setup, not a general classifier.

## Can independent pair contributions explain it?

![Each comparison starts again on blank material. At right the signed cumulative difference in changes to q.](parity_single.gif)

A decisive control for one explanation. Present every order to its own fresh copy with the same random draws in each copy. Sum the 12 changes to q for each class outside the simulation. The observer never writes the sum back. Only the final frame has all 12 comparisons.

If a cell's change were the sum of independent terms depending on individual or paired tap times, each term would appear equally often on both sides. The final difference should be zero everywhere. Instead, it exceeded 1e-12 in 955 cells for seed 1501 (shown) and 926 for 1511. The two signed difference maps had a spatial correlation of 0.70. This is a descriptive comparison of spatially coupled cells. [Control measurements](parity_single.csv)

This rules out a purely additive combination of independent pair responses for the single-lesson changes. An ordinary nonlinear interaction, such as a third wave intercepting two others or saturation of a shared response, is enough in principle. The experiment does not show that a cell learns an abstract rule, that the sheet uses the difference autonomously, or that it can finish a sequence.

## Reproduce

Run in sheet/ with the existing dependencies and DejaVu Sans.

```sh
python3 parity.py
python3 parity_single.py
python3 parity_stats.py
python3 parity_movies.py
python3 parity_atlas.py
python3 check_parity.py
```

The existing Sheet, chain.advance and replay_lab.perform are unchanged. Use a 61 × 61 open sheet with 80% stochastic updates and ±1% light noise. Tap at 0, 0.6, 1.2 and 1.8 simulated seconds. Wait for all flames to die, then carry q alone to fully refuelled copies. No central stimulus until testing. First light means the first step at which flame exceeds q − 0.02. Writing stays active during reads. The atlas shows first-light measurements rather than flame. Reference distances use exact arrival times.

Batches 1409, 1423, 1427 and 1429 used 5 ms, 1433 used 2.5 ms. Each has two shuffles per class. In order even1, odd1, even2, odd2, add 100 times the zero-based index to the batch seed to shuffle. The stream column gives the starting random seed. Add 1000 per lesson and 50000 for the read. Discovery matches noise across classes by replicate. Later sheets use separate streams. The fresh-copy control used 5 ms and matched noise within each of its two seeds.
