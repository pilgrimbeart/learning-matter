# What happens when we stop playing?

> Follow-up correction — [separate pairs predicted all 72 recorded contact times](COUNTERS.md). The measured order is real, but these tests do not require a learned chain of events. A fixed late beat consistently came last.

**A single wave can read a learned order. A rotating front can keep a sequence going. We have yet to see a rested sheet start a train of correctly timed waves from one cue.**

[Jump to the films](#a-single-tap-reads-six-different-orders)

## Field notes and predictions

Before the first run. Give a fresh sheet three rested performances of a pattern, let it recover, then play only the start. Score the first light at the original positions, with timestamps. Also look for new wave origins and light after the initial sweep. A correct order is weak evidence if a blank sheet gives the same answer.

* Try A in the middle and B C D around it, then reverse the last three. Prediction — a sweep to all three, possibly backwards if late inputs leave nearby collision marks.
* Try four beats around a square and a crossing of the square. Cue with the first two. I expect the geometry to dominate.
* Try driving the square continuously and lifting the finger. A turning front might persist. Compare with q fixed. Distinguish carrying on from restarting.

No changes to the cell. Keep a record even when taps get refused.

The blank already played ADCB. In the first hub replay the trained first letter after A gained more time than the last one. Is there a consistent trace of rank even when absolute order fails? Try all six permutations of BCD at the hub with fresh seeds 223, 229, 233 (last at half step). Compare each first-emission time with the same location on a blank using the same read noise. Count strict order matches without correction.

Wild variation. Sweep four radial strokes around a dial instead of tapping points. Each stroke simultaneously strikes a line segment, centre hole left untouched. With a 1.6 s beat the imposed rotation is near the period of the previous free spiral. It might carry on once released, even with writing disabled. Try both senses. Then give fully rested copies the same first stroke. A learned turning preference would have to survive that restart. If still burning at the cutoff, copying q into a blank sheet is an artificial interruption.

Across the six orders on three sheets, earlier taps usually gained more time. Does this survive independent read noise? Try all six again, this time after one, three and nine lessons, on fresh seeds 307 and 311. Give each order its own noise stream. Within each history keep read noise identical across checkpoints so that we can see any change. Measure order directly without baseline subtraction. Ties fail. A rested replay should also preserve intervals, so log the spread. Stop at nine even if it gets worse.

One more way of playing. Enlarge each stroke to a whole sector of a 101 × 101 disc. Turn like a lighthouse, three times and release. A broad region should make it harder for a wave to overtake the hand. Try three tempos and both directions, starting with q fixed. If a rotation persists check writing enabled, a second seed and a finer step. Give any learned mark a single stroke on a fresh sheet. Record when the hand stops and when the light stops separately.

One lesson on three symbols now looks more interesting than the square. For a held-out test give each of six histories exactly the same random draws per training episode (seed 503) and per read (four new read seeds). Match teaching times with small jitter of ±0.04 s on the three taps after A. Keep the 0.6 s beat, nine lessons, original sites and strict scoring. Include a separate blank and a lesson where B C D arrive simultaneously at 1.2 s. A real time sequence would need more than sorted arrivals. Count complete restarts with each missing event within 0.15 s of its scheduled emission time relative to A, and check for additional emissions. No further tuning.

All 24 held-out reads were ordered, but there were only six fields sharing one schedule. Check with twelve independent training histories, new jitter per history, independent reads, no tuning. And then teach each of those same sheets its tune in reverse. Will the two traces blend? Prediction — some of the first differences will shrink because q can only move down. The first strike A always stays first.

The strong marks sit across the three radii at different distances. On the held-out fields, remove the annulus from radii 13 to 24 that includes these marks, or keep just that annulus. Predict the latter preserves order and the former damages it. Separate scratch copies only. A diagnostic does not change the original rule.

## A single tap reads six different orders

![All six readings in slow motion](one_tap.gif)

A is at the centre. B, C and D are 25 cells away, north, east and south. Teach A followed by those three points in any order, 0.6 simulated seconds apart. Repeat nine times on the same material, allowing full recovery between performances. Give only A on the test. B, C and D are passive observers. They have no way to signal their identity. A score requires all three first emissions in strict taught order, with ties counted as failures.

The film slows from 2.2 to 2.6 s to show every integration step. All six sheets received the same training noise and timing jitter (503) and the very same read noise (1103). Only the permutations changed. The result held on three further reads (1109, 1117, 1123). All 24 reads were correct. This is six stored fields with four reads each. The same blank or same simultaneous BCD chord compared against the six orders gave 3/24 strict matches each, including one tied read per control. Each control has only four distinct reads.

The missing three beats occupied 0.05–0.17 s, median 0.12 s. Teaching spanned 1.2 s between the second and fourth strikes. Zero reads reproduced all three relative times within ±0.15 s of their nominal delays from A. Each site lit once. The film shows one expanding wave. A recorder can rank its arrivals. We have not shown that the sheet acts on this order itself. [Fields and reads](blind_order.csv) · [Jittered training times](tap_times.csv)

## How we got here

![A deceptive continuation](false_replay.gif)

With the four points on a square, seed 211, A then B produced D then C even on the blank. The same happened after both lessons. D was already burning when offered the final tap of ABCD. Seeing the expected answer once would have been misleading. [Exploration](replay_lab.csv)

![Independent trials before and after practice](six_orders.gif)

In the central layout we tried every order after three lessons, using matched training and read streams across orders. The correct next point came first in 14/18 cases. The entire order was correct in 9/18. Compared with a blank, the average advances by training rank were 68, 34 and 6 milliseconds respectively. Seeds 223 and 229 used 5 ms, 233 used 2.5 ms. [Three lessons](ranks.csv)

With independent random streams across orders and two more groups (307 shown, 311), the same twelve histories scored 4, 5, 8 and 10 strict successes after 0, 1, 3 and 9 lessons respectively. Each read used a separate copy. These are repeated measurements on the same histories. The matched jitter test at the top came next. [Practice](practice.csv)

## Where is the order?

![Keep or remove the collision marks](band_test.gif)

The centre wave meets each incoming wave at a different radius. Early taps leave a change closer to A. Late taps leave it nearer the destination. The perpendicular line is still there, but now the read wave crosses it. Both the position and the extent of the change in q vary with timing.

After looking at the marks we kept only the changes at radii 13–24 in six diagnostic copies. Five of six orders survived. Removing the same band left all six saying ACBD (one correct) with the same read noise. Even the three recording cells at radius 25 were unchanged in the first control. This localises the effect on these examples. It does not isolate mark depth from position. [Scratch copies](annulus.csv)

## What if the next lesson contradicts the first?

![The old middle beat often arrives first](reverse_lesson.gif)

Twelve fresh sheets received independently jittered lessons and independent noise histories. Each sheet used the same read stream at the three checkpoints. Strict scores were 2/12 before and 10/12 after nine lessons. No read matched the beat timing. Then reverse the three taps following A for nine more lessons. Only 1/12 gave the reversed order, none gave the original. In 10/12 the middle of the three came first, plus one tie for first. That middle tap kept its nominal delay in both lessons. Reinforcement in the same place is a possible explanation. This observation was made after seeing the results and needs a fresh test. The rule only reduces q. [Reversal](backwards.csv) · Group 601 shown, 607 also tested.

## Can activity carry the beat?

![Point taps fade](point_turn.gif)

Five circuits of point taps at three tempos ended with no flame within 4.34 s of the last tap, both with and without writing. Seed 211. The film shows writing enabled. [Point tests](replay_lab.csv)

![Narrow strokes](wheel_stroke.gif)

Four thin spokes on an 81 × 81 sheet, three rotations, 1.6 s per stroke, seed 251. Both directions faded within four seconds of release. [Spokes](dial.csv)

![Broader strokes and three tempos](wheel_tempo.gif)

Broaden the stroke to a quarter disc on a 101 × 101 square, with no barrier. Each stroke attempts to ignite every ready cell in its sector at once. Three rotations again. With q fixed at 0.30 the 1.2 and 1.6 s beats died within 2.63 s. At 2.1 s both directions stayed active through the entire 32 s after the last input. [Tempo trials](lighthouse.csv)

![Free continuation, writing disabled](wheel_free.gif)

After the last stroke at 23.1 s, ignore 0.9 s to exclude its immediate response. Record all subsequent transitions into light at four points 32 cells from the centre. Clockwise gave ABCD three times before slipping to ACBDA. Anticlockwise gave ADCB four times then AD. A fixed sheet can do this. Continuing activity is a memory of the drive. The intervals drift, and the curls are visible in the film. There is no claim of indefinite persistence.

![Free continuation with writing](wheel_live.gif)

The same two strings occurred with writing enabled and disabled at both step sizes (401 at 10 ms and 419 at 5 ms). That is one matched pair of seeds and steps, not independent samples for each stroke. [Checks and restarts](free_turn.csv)

![One stroke on copies with only q retained](wheel_restart.gif)

We artificially interrupted the live motion at the cutoff by transferring just q to a fresh sheet. A single north stroke gave B D C in both directions on both seeds and no lasting turn. The film shows 419. The continuing spiral and the stored arrival order are distinct effects.

## Reproduction

Run from sheet/ in order, with the usual dependencies and DejaVu Sans. Each simulation writes a CSV and raw movies under results/replay as applicable. Movies show gold flame, blue reduction in q, and red external inputs. Time in simulated seconds. Sampling is 100 or 200 ms except for the slow section of the first film. Empty recovery intervals are omitted.

```sh
python3 replay_lab.py
python3 ranks.py
python3 practice.py
python3 blind_order.py
python3 backwards.py
python3 annulus.py
python3 dial.py
python3 lighthouse.py
python3 free_turn.py
python3 replay_movies.py
python3 fast_movie.py
python3 extra_replay.py reverse band
python3 point_movie.py
python3 wheel_movie.py stroke tempo free live restart
python3 replay_check.py
```

The existing Sheet and chain.advance are unchanged. Unless stated otherwise, 61 × 61, 5 ms steps, stochastic 80% updates, ±1% emitted light noise. Rested lessons run until flame is zero, then start with full fuel, carrying over only q. Writing stays active on read copies unless explicitly disabled. No global measurement feeds back. First light is the first step with flame above q − 0.02. CSV times are absolute within each run. The accepted column records whether at least one cell accepted each stimulus. For blind_order.csv the nominal beat column refers to the target, with exact teaching times in tap_times.csv and the chord at 1.2 s. The random seeds in the practice and reversal tables identify groups, with offsets in their scripts.
