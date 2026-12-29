# What does a missing beat do?

## Before running

Keep the training from Study 15. Give the centre 30 taps at fixed intervals of 3.2, 4.5, 4.8 or 5.6 s. Replay with tap 15 missing and identical noise. Look for repeating counts of newly emitting cells, a directional preference or alternation, and a shift in the pattern after an omission. I expect the short interval to suppress some responses and the long one to allow more regular transmission. Count onsets so a lingering flame is not counted twice. Check for activity after stopping, including a finer integration step. No new cell rules or resets.

## After the first films and counts

At 4.5 s the centre and a site six cells above it often emit on every beat, while a site six cells to the right often skips alternate beats. Is this a real difference in the intervals at these two sites? Rotate the earlier training points by 90°, keep the listening sites fixed and compare with no training. Expect the faster rhythm to rotate too. Record exact emission onsets. Test fresh seeds 2213 and 2221 at 10 ms and repeat 2213 at 5 ms, then jitter intervals by up to 100 ms. Use the same jitter in each orientation.

## Unexpected activity after stopping

The 5.6 s uninterrupted run for 2203 still has flame 15 s after its final window. Extend observation to 120 s after the windows, film the tail, and check whether fresh fronts recur. Keep all other parameters fixed. Distinguish a long transient from activity surviving the observation interval.

## After seeing the tail

Seed 2203 continues to emit after 120 s of observation. Repeat at 5 ms, compare a fresh sheet, and continue the original exact trajectory until extinction or 600 s. Check whether the rhythm tracks the 5.6 s drive or has a different free period. These are exploratory checks of a selected run.

## The missing beat makes the next one visible

![The first tap and the tap after a pause both send waves through the sheet](rhythm_pause.gif)

The centre gets a tap every 3.2 s. The first tap lights all 1,681 cells in turn. Every subsequent tap is accepted but fails to light the centre. Leave out tap 15 and the next tap sends another wave through all 1,681 cells. The extra recovery time is enough for that one wave. All three runs showed this behaviour. This is a response to the next tap after a longer interval. There was no emission at the instant of the missing tap. The film shows seed 2101 at 10 ms and skips beats 3–13.

## Two rhythms at the same distance

![A cell above the source lights every beat while one to the right often lights on alternate beats](rhythm_divide.gif)

Now the taps are 4.5 s apart. Look at the circle six cells above the tap and the square six cells to the right. On this run they light on 30 and 14 beats respectively. Between beats 7 and 25 the square alternates between silence and emission. It occasionally skips an extra beat. The animated field combines five snapshots over each half second. Detector counts use every integration step.

| Run | Interval | Centre | Above | Right |
| --- | ---: | ---: | ---: | ---: |
| 2101, 10 ms | 4.5 s | 30 | 30 | 14 |
| 2203, 10 ms | 4.5 s | 28 | 28 | 17 |
| 2101, 5 ms | 4.5 s | 29 | 29 | 16 |
| 2101, 10 ms | 4.8 s | 30 | 30 | 16 |
| 2203, 10 ms | 4.8 s | 30 | 30 | 18 |
| 2101, 5 ms | 4.8 s | 30 | 30 | 15 |

These are emission onsets during 30 complete intervals. They include any travelling activity that arrives during an interval, regardless of which tap caused it. The two sites were chosen after looking at the initial run. To check the result, we kept the listening sites fixed and changed which pair of sites had been tapped during training.

![Emission times at two fixed sites as earlier training rotates](rhythm_clocks.gif)

Seed 2213, 10 ms. The two central tests receive the same input rhythm after different training histories. In the top panel the site above the centre emits 29 times and the site to the right 16 times. Rotate the training sites and the counts become 17 and 29. Without training, both emit only once.

We timed actual light onsets separately from the input windows. Across six trained runs at each timing condition, the site perpendicular to the earlier training pair always emitted more often.

| Input | Perpendicular count | Parallel count | Perpendicular median interval | Parallel median interval |
| --- | ---: | ---: | ---: | ---: |
| 4.5 s | 28–29 | 14–17 | 4.50–4.53 s | 8.115–9.27 s |
| 4.5 s ± 0.1 s | 27–30 | 14–18 | 4.50–4.565 s | 7.37–8.70 s |

Ranges of within-run results. A slower output close to half the rate is reproducible. It slips and sometimes fires on successive beats. It would be premature to call this an exact frequency divider. The two directions need not be independent oscillators. Earlier [silent strips](SHADOW.md) suggest a way in which a wave could reach one site but miss the other.

## When the taps stop

![Continuing activity after a full train and a train with one missing tap](rhythm_after.gif)

Seed 2203, 10 ms, 5.6 s between taps. The film starts with tap 30. It jumps from about 35 s to 110 s after that tap. The counter ignores the last input window and counts new centre emissions after that. No more stimuli occur.

With all 30 taps, curling fronts continue to pass the centre. During the first 120 s after the last input window, the centre emits another 21 times. With tap 15 omitted only three returns occur during the same observation period. The last 15 taps are identical. An omission can still matter long after regular input resumes.

The [earlier spiral experiment](WAVES.md) already showed that an off-centre strike could start rotation. Here every tap after training is in the same place. We cannot infer that the sheet learnt the 5.6 s interval simply because it kept moving.

Extending the same run reproduced every saved 100 ms frame in the two original 10 ms recordings. The full train eventually went quiet **311.09 s after the last tap**, compared with **23.42 s** for the omission. The 52 returns after the final window have a mean interval of 5.859 s (range 5.67–6.12 s). That is slower than the driving rhythm. Both eventually stopped. The fresh sheet was already dark by the end of the final window.

The long response was exceptional. At 5 ms, seed 2203 went quiet 6.72 s after tap 30 with all taps and about 7.09 s with the omission. Neither produced a centre return after the final window. The other seed at 10 ms also lacked the long response. Changing the step also changes the realised noise history. The data support a long transient in one run, not reliable rhythm recall or a permanent oscillator.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in order.

```sh
python3 train_beats.py
python3 rhythm_check.py
python3 rhythm_rotate.py
python3 rhythm_events.py
python3 rhythm_tail.py
python3 rhythm_movies.py
```

[Window counts](train_beats.csv) · [Detector events](rhythm_rotate.csv) · [Extended observations](rhythm_tail.csv)

The [same cell](medium.py) and [learning rule](chain.py) run on a 41 × 41 open sheet. Before testing, tap (10,20) and (30,20) simultaneously ten times at 14 s intervals. Wait another 14 s. Compare continuations of that full state under matched 80% updates and ±1% emitted light noise. Touch only (20,20) during testing. The initial runs use the seeds and steps in the first table. Beat 15 is either delivered or skipped with the same clock continuing. Each window runs from a scheduled tap until just before the next. The core is the disc of radius 12. It contains 441 cells. Counts are onsets, so a wave may contribute to more than one window as it travels.

For the rotation check use seeds 2213 and 2221 at 10 ms and repeat 2213 at 5 ms. EW means the original training pair, NS means (20,10) and (20,30). The fresh sheet has no training. All three share read noise with seed + 10000 and jitter with seed + 20000, uniform at 10 ms increments. Detectors are at (20,14) and (26,20). All CSV times are milliseconds. Tail measurements begin one full interval after tap 30. Add 5.6 s for time relative to the final stimulus. The extended run allows up to 600 s for the selected long case and 120 s otherwise.
