# Does the sheet need to experience a sequence?

Before running, two challenges to the interpretation of the replay films.

1. Can we predict the response using three separate two-tap lessons? Use nine isolated A → X presentations at each of the nine site and delay combinations. For each of six whole lessons predict B, C and D separately from the corresponding isolated sheet. Match initial state and random streams exactly. This is an observer calculation, never a new material rule. I expect similar arrival times if it is local latency memory. Use the same streams for all orders and a fresh seed. Separately, leave A out of teaching. No A wave means no A collision marks. Try the same A cue afterwards.
2. Is an unchanged beat always promoted? Give nine lessons then nine more, holding the first, middle or last of the three post-cue beats in its old slot while swapping the other two. If constancy wins it should win even in the last slot. If early delays dominate, the last slot may lose. Same timing and noise within each matched comparison. Keep all six initial orders and report ties.

The separate predictions matched exactly under matched random streams. Two further checks. First apply the same analysis to the earlier jittered set of 24 successful reads using its exact timings and original streams. Second, train a *single* sheet with shuffled A-plus-one pairs, nine of each, never a four-event sequence. Try ABCD and ADCB. A gets three times as many taps as in the original protocol so treat this as a sufficiency demonstration only. Prediction — some order remains even without any full lesson.

A test suggested by Willwacher's 1982 paper on restarting from another pattern. On the original six held-out fields from blind_order.py, tap C alone. The most informative comparison here is ACBD against ACDB. B and D are equidistant from C. Does B versus D switch order after this new start? A is closer, so inspect it separately as an unwanted return. I expect poor transfer. No retuning.

## Three isolated pairs explain the timing

![The whole sequence and its three separate predictions](pair_prediction.gif)

Each sheet sees nine repetitions. In the first panel those are ABCD, at 0, 0.6, 1.2 and 1.8 s. The remaining panels each see only one pair, preserving the delay from A. At test time every panel gets A alone. Read the red-ringed site in each isolated pair panel. No model is fitted. The phase relationships are supplied by the experimenter.

We tried all six orders with three matched read streams (80817 shown, 80818 and 80819). For each order take B's time from the isolated AB lesson with the appropriate delay. Do the same for C and D. All 54 predicted timestamps equalled the corresponding ones after full lessons at 5 ms resolution. The prediction matched the errors too. Only 13 of the 18 full reads gave the intended strict order. This is a deterministic check under matched noise. There are nine isolated fields and six whole fields, with each isolated measurement reused. These are not 54 independent trials. [Records](counterplay.csv)

## Take A out of training

![The unchanged central cue probes two opposite lessons](absent_cue.gif)

In panels two and four the finger skips A every time during training, preserving the other absolute times and noise. The first teaching tap therefore falls after 0.6 s of silence. Across the six orders and three read streams the central probe returned the taught suffix in 0/18 reads and its exact reverse in 14/18. Reversing the observed order does not establish a mechanism for playing a sequence backwards. Removing the central wave changes the entire collision pattern. [Records](counterplay.csv)

## Does a constant event always gain priority?

![Hold a different time slot fixed in each panel](steady_slot.gif)

After nine lessons hold one beat in place and swap the other two for nine more lessons. Each slot got all six initial orders and three matched reads (80839 shown, 80840 and 80841). Unlike the first reversal study, there is no timing jitter. Each column below has 18 readings from six histories. The same noise was reused across orders and there are ties.

| Position after A that stayed fixed | Strictly first | Tied for first | Strictly last |
|---|---:|---:|---:|
| Early | 8 | 1 | 0 |
| Middle | 11 | 1 | 1 |
| Late | 0 | 0 | 18 |

The early and middle counts might vary with other random streams. But the late example suffices to rule out a general rule that the consistent event wins. Which delays are repeated matters. [Records](fixed_slot.csv)

## Replay the original timings

Use the nine jittered schedules in [tap_times.csv](tap_times.csv) and exactly the original training and read streams. Isolated pairs predicted all 72 site times from the 24 successful reads of [blind_order.csv](blind_order.csv). This is a retrospective check, not a second independent training population. Each pair-only trial receives A and one of the three contacts at its original time. A lookup assembles three measured times for comparison. No sorting or fitting is required to predict the timestamps.

![A single sheet trained on shuffled pairs](shuffled_pairs.gif)

As a separate sufficiency test, use just one sheet per order, and randomly interleave 27 pair trials (seed 907, nine per site). In the left panel, A is followed on any one trial by B at 0.6 s, C at 1.2 s or D at 1.8 s. The right exchanges the delays of B and D. Full recovery between trials. Each sheet returned the predicted order in three reads (80907 shown, then 80908 and 80909). Neither had ever received a full sequence. These two examples have three times as many A taps as a full lesson. The exact matched predictions above and the sufficiency test answer different questions. [Records](split_lessons.csv)

## Restart from C

![Probing a stored lesson from the second contact](from_c.gif)

On the original ACBD and ACDB fields, B and D, equally distant from C, switched order with training on all four matched reads each. But the shorter path to A always lit first after C. The actual responses were CABD and CADB. There was no selective continuation from C to just the remaining contacts. The blank showed both orders and a tie across reads. These are stored sheets from [the original experiment](REPLAY.md), seed 503, read seeds 1103 (shown), 1109, 1117, 1123. [Records](middle_start.csv)

## What survives

The sheet stores information about delay in the geometry of the changed emission threshold. In these tests the ordered readout can be explained entirely by separate changes to each travel time from A. Nothing here proves that the sheet lacks other interactions. A harder test would keep each individual delay distribution fixed while changing which events co-occur.

## Reproduce

From sheet/ use the same dependencies as [REPLAY.md](REPLAY.md). Run blind_order.py first to recreate the original saved fields. The original tap times and read logs are also versioned. The experiments use the unchanged 61 × 61 hub sheet with 5 ms integration steps. Coordinates, noise and the full-recovery convention are as in replay_lab.py. The experimenter reads the first transition to positive emitted light. The screen shows sampled flame, which can remain below emission threshold. Letters on screen are annotated from the log. Consult the CSV for ties. All times are simulated seconds.

```sh
python3 blind_order.py
python3 counterplay.py
python3 fixed_slot.py
python3 split_lessons.py
python3 middle_start.py
python3 counter_movies.py pairs slots split middle
python3 check_counter.py
```

Training seeds 817, 839 and 907 respectively for the new fixed-tempo, fixed-position and shuffled runs, plus 1000 per episode. The jitter reconstruction uses the original seed 503. Each test starts from a fully rested copy with writing enabled. No read can affect another.

## Historical bearings

- Bird and Di Paolo recount [Beer and Pask growing an electrochemical ear](https://ezequieldipaolo.net/wp-content/uploads/2011/10/husbands_08_ch08_185-212.pdf). Adaptive physical structure was the point of contact.
- [Longuet-Higgins (1968)](https://doi.org/10.1038/217104a0) considered temporal recall by analogy with holography.
- [Willwacher (1982)](https://doi.org/10.1007/BF00336974) described a simulated network that could start recall from an arbitrary stored pattern with an external activity control. This prompted the C probe.
- [Xu, Jiang, Poo and Dan (2012)](https://doi.org/10.1038/nn.3036) studied the order of firing in rat visual cortex after a moving spot and a brief cue. The analogy concerns the experimental question. Our sheet cannot establish their biological mechanism.
