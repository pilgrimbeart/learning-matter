# Does the sheet remember who went together?

**A common starting pulse can obscure the relationship we want to remember.** The two histories became easy to distinguish after we left the central tap out of training. We still found no convincing completion of a sequence. [Jump to the fresh test](#four-points-away-from-the-contacts).

## Predictions and choices

Before the first run. Use the same positions and timing as the four-contact replay experiment. Compare ABCD, ACDB, ADBC with ABDC, ADCB, ACBD. Every letter occupies every eligible slot equally often. The same A and same second letter require opposite endings. Check counts before simulating. Three blocks of three lessons with full recovery. Permute lesson order across blocks. Use paired random streams, then check sensitivity to order and noise.

Predict little difference from A alone because the independent A delays are balanced. Try A followed by each possible second letter, counting strict correct suffixes, ties as failures. Also observe the entire sheet, particularly between the arms where collisions could write differences invisible at the original sites. Compare with a repeat of the same lesson set in reverse episode order. A difference in q by itself is insufficient. Repeat with no central training strike as a control for the role of the hub.

Seed 1201, hub. Reordering the same nine lessons changed more than switching sets on average. In that run the second cue left every unplayed contact's recorded time identical to the A-only copy. Check every such comparison. A stronger control for presentation order is to test every lesson on a fresh blank with identical random draws across the six alternatives. Sum the q changes within each set as an observer. If they add up identically there is no interaction visible in this first writing step.

Before the outer-only runs. Omit the A training tap while preserving all times and draws. Keep A as the test stimulus. Predict crossing bands between B and C, and between C and D. Test whether a map of first light after A distinguishes the histories. Use seed 1201 as a reference and compare every other map to the X and Y templates by mean absolute difference over the whole sheet. Check R too. This is an external measurement, not a behaviour of the cells.

Exploration after the first outer-only movie. On seed 1201 the diagonal itself hardly separates X and Y. Two points just to either side at the same radius give opposite effects. Choose two mirrored pairs at (45,10) and (45,50), and (50,15) and (50,45), coordinates x,y from the top left. All four are 25 cells from A. For X predict bottom then top for pair 1 and top then bottom for pair 2. Reverse both predictions for Y. A physical reader could just watch two points. This choice used seed 1201. Try it without adjustment on the remaining sheets and on three independent, balanced, mildly jittered sets. Each block uses one jitter per slot shared across its three episodes to retain exact balance. Use independent ordering and noise across the two sheets. No more search for good points.

## Exactly balanced timing

| Opening | X lesson | Y lesson |
|---|---|---|
| AB | ABCD | ABDC |
| AC | ACDB | ACBD |
| AD | ADBC | ADCB |

A is the centre of a 61 × 61 sheet. B, C and D are 25 cells north, east and south of A. Each lesson starts on a rested sheet and takes 1.8 s, with 0.6 s between taps. Present each row once in each of three blocks. The order of rows is shuffled. X and Y share a permutation per block. R repeats the X lessons in reverse presentation order, leaving the taps within each lesson alone.

Each outer contact receives three taps apiece at 0.6, 1.2 and 1.8 s. The distribution of times since A is identical. The relative delays between outer contacts differ. For example B leads C by one beat in two of the X rows and trails it by two beats in the third. Y reverses that relationship. This tests pairwise relationships beyond three independent A delays. It does not isolate a three-way interaction.

## The second tap failed to select the ending

![Matched openings on X and Y](balance_endings.gif)

In the original setup, the intended ending occurred in 9/24 reads (four seeds × two sets × three openings). Across the twelve paired comparisons, X and Y never both returned the required opposite endings. More decisively, adding the second tap to A changed **none of the 48 first-light times** at the two unplayed contacts compared with the A-only copy, at integration resolution. These are matched comparisons, not independent samples. Controls without A during training gave 11/24 and again 0/48 timing changes. In that control A is a new probe, so the scores are descriptive. [Original records](balance.csv) · [Outer-only training](outer_balance.csv), with the omitted A retained in the lesson labels for matching.

## What blocked the interaction?

![Each of the three turns in isolation](balance_lessons.gif)

Each scene starts on a virgin sheet. In the top row A sends a wave between the other sources. In the bottom row the other taps occur at exactly the same times, but A stays silent. The outer waves can now meet across a much larger region. Gold shows flame. Blue shows changes in q.

As a diagnostic, add up the q changes from the three separate fresh-sheet trials for each set, matching every random draw across all six trials. Independent additive site effects should cancel in the difference. With A, a small residual remains in 45–93 of 3,721 cells across seeds. Without A it covers 869–940 cells (absolute difference above 1e-12). The summed fields are measurements, never fed back. [First lessons](isolated_balance.csv)

![Full recovery and the same new central tap](balance_read.gif)

After nine lessons, test with A alone. Mean absolute differences in the first-light maps across all 3,721 cells between X and Y were 1.8–3.0 ms with A in training, less than reversing the lesson order in X on each seed. Without A the differences were 128–138 ms, versus 10–21 ms for reordering X. This is a whole-sheet summary, not a local computation. The small differences are averages that include zeros.

An external observer comparing each first-light map with the closer seed-1201 example by mean absolute error assigned 4/9 later maps correctly with A in training, 9/9 without. Those nine include three reordered X controls. See balance_check.py for the calculation. The map is a poor basis for claiming the sheet itself recognises the sets.

## Four points away from the contacts

![A fresh pair with different noise, shuffled lessons and jitter](balance_listen.gif)

Two pairs of passive listening points were chosen after looking at the first outer-only run. Neither pair is a source. The prediction held on the other three matched seeds, including their reordered X controls. It also held on all six fresh sheets. Each row below shows which of the two sites emitted first after the same centre tap.

| Training | Pair 1 | Pair 2 |
|---|---|---|
| X | Bottom | Top |
| Y | Top | Bottom |

The twelve absolute gaps on the six fresh sheets were 0.400–0.520 s. Both comparisons use the same wave. We supplied the geometry, chose the points and compared the times. This is readable memory. No further action by the sheet was demonstrated.

[Recording points and times](balance_sites.csv) · [Fresh schedules](local_balance.csv)

## Reproduction

Run in sheet/ with the replay dependencies. The first three films show seed 1201 and the last shows 1301 and 1801. Integration steps are 5 ms except 1231 at 2.5 ms. Other matched seeds are 1213 and 1217. Fresh seed pairs use 1301, 1319 or 1327 for X and add 500 for Y. Each pair shares slot jitter within ±60 ms, redrawn per block. Their episode shuffles and simulation noise are independent. Matching is distributional, not an identical time series at each site.

Medium and chain.advance unchanged. We wait for all flame to die and carry only q to each fully refuelled episode. Each read is on a fresh recovered copy with writing active. Matched copies get identical noise. Measure first emission at flame above q − 0.02. The observer never influences the rules. Array files under results/balance are regenerated locally.

```sh
python3 balance.py
python3 outer_balance.py
python3 isolated_balance.py
python3 local_balance.py
python3 balance_sites.py
python3 balance_movies.py
python3 local_movie.py
python3 balance_check.py
```
