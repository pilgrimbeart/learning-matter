# A fingertip on the sheet

Before watching, try tracing a circle slowly, quickly, then somewhere between. Try retracing a line and crossing our own trail in a figure of eight. Lift the finger after 36 seconds. My loose expectation is that the wake closes up and fades. No target shape or output. Start from fresh sheets with the same noise and compare with the finger absent after release. Keep all material rules unchanged.

The fast fingertip appears to go quiet while it is still moving. Does it keep exhausting the track? Expect fuel to stay low when prodded, with waves returning if we skip two laps or move to fresh ground. Compare continuous motion, a pause from 16 to 24 s and a wider circle from 24 s, including fixed q. Watch actual emission, fuel at the finger and the surrounding sheet. Check fresh seeds and a shorter step.

One suspicion before seeing any more runs. Every fourth second the fast finger touches exactly the same 40 cells. A real hand would wobble. Try the same circle with 4.05 s per lap (interleaved contacts) and with a one-cell wobble. I expect at least some of the quiet to disappear. Also let the radius breathe for the fun of watching. No search for the best speed.

One tap caught my eye in the first ten seconds of the logs. The fast circle accepted the tap at 3.5 s in the quiet run. In two noisy runs it refused it. If that cell then has a little more fuel one lap later, *missing* a tap might start a wave. Replay 41 at 5 ms without the 3.5 s tap. Compare removing the next one and doing nothing. In 53 at 5 ms that tap was already refused, so omitting it should make no difference. Same random stream in each comparison.

## What we saw

![Five gestures on a fresh sheet](gestures.gif)

A single point is tapped every 100 ms for 36 simulated seconds. We show four seconds after release. Each panel starts on a fresh 81 × 81 sheet with identical noise (41, step 5 ms). Each circle has radius 23 cells. The line and figure eight each take 8 s. The gold is flame, which can be too weak to emit any light. The white ring follows the stimulus whether or not the cell accepts it.

The four-second circle leaves a necklace of tiny flickers while the slower circles keep throwing off large waves. At four seconds per lap the finger returns to the same 40 points. From 8 to 36 s it made 280 further taps. All 280 ignited cells, yet no cell on the sheet emitted light in that interval.

![Lift the finger or change radius](pause.gif)

In this run, skip two laps from 16 to 24 s, or move to 1.5 times the radius at 24 s. Either brings back waves. The blue shows fuel. Most of the sheet has recovered while the repeatedly tapped cells remain depleted. The same three outcomes occur with q frozen at 0.30. This is a temporary effect of activity. Nothing needs to learn the circle.

![Identical gestures under different random updates](noise.gif)

The silence is fragile. Three seeds (41, 53, 67) at each of two integration steps (5 and 2.5 ms) gave six runs. Between 8 and 36 s one stayed entirely dark, one had at most one cell emitting at once and four exceeded 1,000 simultaneous emitters. Changing the step also changes the noise history per simulated second. The three panels show the original exploratory runs. There is no estimate of the probability of silence here.

![Changing the trajectory](drift.gif)

The 4.05 s orbit interleaves its taps between previous points. The wobble independently moves each coordinate by −1, 0 or 1 cell. The breathing circle sweeps radii 11 to 35 over 16 seconds. In the first film even the tiny change in lap time brought back waves. Exact retracing is a very special way to prod a sheet.

Both omissions launched waves in the quiet case. Before concluding, repeat with q fixed. If fuel recovery is sufficient, I expect the same split between all taps and either omission.

## The missed tap

![One omission and its effect on the next lap](omission.gif)

Look for the cross, then watch the same spot one lap later. No wave announces the omission. The next ordinary tap finds more fuel. At 7.5 s the cell has 0.6912 fuel instead of 0.4725. A wave grows where the unbroken sequence went quiet. Omitting the next tap instead works too (0.7443 against 0.4653 at 7.6 s). These are separate replays of seed 41. The film pauses briefly at the omissions and returns. Time labels mark the end of each 0.1 s interval.

Peak simultaneous emitters from 8 to 36 s, seed 41, 5 ms step

| Material | Every tap | Skip 3.5 s | Skip 3.6 s |
|---|---:|---:|---:|
| Writing enabled | 0 | 1515 | 1937 |
| q fixed | 0 | 1485 | 1911 |

In seed 53 the sheet already refused the 3.5 s tap. Removing it reproduced the entire original logged fuel and emission sequence. A refused tap can matter as much as a missing one. There is no evidence for a general detector of omissions, or for anticipation. The stimulus supplies the return visit.

## Reproduce

From sheet/ with the usual dependencies and Pillow, run in order

```sh
python3 finger.py
python3 laps.py
python3 repeat_hand.py
python3 wobble.py
python3 omission.py
python3 finger_movie.py
python3 omit_movie.py
python3 check_finger.py
```

All times in simulated seconds. We used the original Sheet and chain.advance unchanged. Each step samples the same independent stochastic updates and light noise as before. No observer feeds back. The finger chooses a single cell each time using rounded coordinates. Peak emitters count cells with flame above q − 0.02 after each step, taking the maximum over each logged interval. Positive flame alone need not emit. The noise and drift movies show the first 20 s. The omission film shows the first 19 s. The CSVs cover 40 s.

[Circle and recovery](laps.csv) · [Crossed steps and seeds](repeat_hand.csv) · [Imprecise motion](wobble.csv) · [Omissions](omission.csv). The last two runs in repeat_hand reproduce two laps.csv runs and are counted once.
