# How early is too early?

A tap can bring light forward, cancel it, or even make it late. The most useful predictor here was how much fuel the cell had recovered. The biggest surprise was that **an early flash at one cell delayed the wave ten cells away**.

[Predictions and sequence of tests](PHASE_PLAN.md) · [Earlier spiral](TURN.md) · [Reproduction](#reproduce)

## A tap timed by the cell itself

![Same sheet and noise, with one centre tap triggered at three different fuel levels](phase_local.gif)

We watched the centre after a wave passed. As soon as its flame was out and fuel had recovered to a chosen level, the apparatus struck it once. Nothing in that trigger needed to know the spiral period, the position of its tip or when the next wave would arrive. We supplied the detector, set point and one-shot action.

| Fuel trigger | Centre response in 12 matched trials | Effect elsewhere |
| --- | --- | --- |
| 40% | No light on this pass | No other onset moved by 100 ms or more |
| 42% | Light 1.44–1.71 s early | Same small effect elsewhere |
| 48% | Light 1.15–1.45 s early | 154–209 other cells lit at least 100 ms early, 88–187 at least 100 ms late |

At 48%, another 46–207 sites that lit in the control had no onset within the measurement window. We counted first light onsets after 3.50 s through 8.50 s. At 40 and 42% no other sites gained or lost an onset. The **following** centre pulse came within 30 ms of the control at those two settings, and within 120 ms at 48%. The earlier of the two visible responses had the smaller spatial effect.

[Local trials](phase_local.csv) · Seeds 2601–2612, movie 2601. Run `python3 phase_local.py` and `python3 phase_movies.py`.

## Why ten milliseconds can matter

![Time of the same single tap moves across a sharp light threshold](phase_flash.gif)

In the original spiral the centre ignites at 5.82 s and starts shining at 5.99 s. Once ignited it ignores new taps. On the last two steps before ignition a tap was accepted but did not change the first light time.

| Tap time | First light on this pass | What happened |
| --- | --- | --- |
| 2.00 s | 6.27 s | The tap burnt silently. The passing wave reignited the cell with less fuel. |
| 4.04 s | None | Peak flame 0.19956, below the 0.20 light threshold |
| 4.05 s | 4.57 s | Peak flame 0.20022, just enough for a flash |
| 4.50 s | 4.82 s | Peak brightness 64% of full light |
| 5.75 s | 5.94 s | Five steps gained |
| 5.82 s | 5.99 s | Tap refused |

The 4.05 s flash reached just 0.54% brightness. Its integrated output before noise equalled 0.26 ms of full light. Both 4.04 and 4.05 s changed only one other cell's first emission time in the interval after 3.90 s through 8.50 s. At 4.50 s, 642 other cells changed time or gained or lost a pulse. The movie makes even faint light visible.

The clock boundary shifts with noise. In seven of eight fresh streams **both** 4.00 and 4.05 s gave early light. In the eighth both failed. The first burn is simpler to predict. Once a cell ignites, incoming light cannot boost its flame. On each accepted update the flame and fuel follow the same deterministic steps. Random updates change how fast these steps happen. At the learned floor q = 0.22, the starting fuel required for light is about 0.409805 at 10 ms. Solving the one-cell recurrence by bisection correctly classified all 124 accepted centre strikes in the timing scans. This checks the implementation against its equations. It does not predict whether a flash can recruit neighbours.

[Timing scan](phase.csv) · [Noise](phase_noise.csv) · [Brightness](phase_flash.csv) · Original stream and 2401–2408. Run `python3 phase.py`, `python3 phase_flash.py` and `python3 phase_movies.py`.

## Does it work without the spiral?

![Fresh sheets receiving two waves from the left with different extra centre taps](phase_transfer.gif)

Yes for the local effect. On a fresh sheet we struck (0,20) twice, seven seconds apart. We timed an extra centre tap from the second ignition in a matched control. At q = 0.30 the critical fuel rises to 0.62281 at 10 ms and 0.62351 at 5 ms.

| Lead before centre ignition | Centre lights | Advance ten cells downstream |
| --- | --- | --- |
| 3.0 or 2.5 s | 0/8 at each lead | Unchanged or 10 ms later |
| 2.0 s | 6/8 | Unchanged or 10 ms later |
| 1.0 s | 8/8 | 340–510 ms |
| 0.5 s | 8/8 | 90–170 ms |
| 0.1 s | 8/8 | Zero |

The largest downstream advance among these choices came with a one-second lead. The same detector can respond quite differently in the spiral below. There is no universal timing optimum.

[Transfer](phase_transfer.csv) · [Earlier leads](phase_early.csv) · Seeds 2501–2504 at both step sizes, movie 2501 at 5 ms. Run `python3 phase_transfer.py` and `python3 phase_movies.py`.

## When the early flash delays the wave

![A patch of dark ignitions forms ahead of the learned centre and the detector lights later](phase_delay.gif)

At the 48% trigger, copy the spiral. Restore just the centre's emission threshold to its fresh value in one copy. Keep the learned value in the other. Tap both. Repeat without the tap. The square at (30,20) is ten cells away, outside the centre's light kernel.

* Without the tap the detector lit at exactly the same instant in each of 12 pairs.
* With the tap the learned centre lit early and the restored centre stayed dark. The detector on the learned sheet was **160–560 ms late** in every pair.
* In the movie the detector lights at 7.25 s with the restored centre and 7.63 s with the learned centre. The dots show cells ignited since the tap that have yet to shine. Some never do.

For a diagnostic replay we selected sites ignited only on the learned branch by 5.70 s that were still dark then. We blocked incoming ignition at those sites through 5.70 s. Blocking the subset on the detector side (x > 20) advanced its arrival by 80–430 ms in all twelve cases. Blocking the other side had zero effect in every case. The two subsets differ in size. Blocking only sites that stayed dark through 8.50 s also helped, sometimes by very little. Slow cells that eventually light matter too. The diagnostic uses hindsight and changes the allowed ignitions. It is evidence for the role of premature ignition in the intervening region, not a local control strategy.

[Four branches](phase_memory.csv) · [Line of cells](phase_path.csv) · [Spatial controls](phase_sides.csv) · Seeds 2701–2712, movie 2701. Run `python3 phase_memory.py`, `python3 phase_path.py`, `python3 phase_sides.py` and `python3 phase_delay.py`.

## What keeps the delay alive?

![Matched thresholds exchanged at 8.5 seconds and the two waves continue on their paths](phase_swap.gif)

The original one-cell distinction changed what was written elsewhere. By 20 s the tapped pair differed by at least 0.001 in q at 27–57 sites outside the centre's entire 13 × 13 coupling square. The untapped pairs differed at 0–5 such sites. We originally counted sites beyond six cells radially, then excluded the corners of the square as well.

At 8.50 s we exchanged the complete threshold maps between the two tapped sheets, leaving the fuel, flame and random draws untouched. The detector on the originally learned branch was still late on passes two and three in all twelve pairs. No individual arrival moved by more than 50 ms following the exchange. The already moving wave and the state of recovery carry most of this delay. Whether the new marks can be read separately after rest remains open.

[Writing](phase_write.csv) · [Exchange](phase_swap.csv) · Seeds 2701–2712, movie 2701. Run `python3 phase_write.py`, `python3 phase_swap.py` and `python3 phase_swap_movie.py`.

## A pulse can go missing many turns later

![Detector flashes vanish for two turns while the spiral continues](phase_long.gif)

All 48 sheets were active after 60 s. In nine successive six-second windows starting at 4.5 s, the detector lit on this many of the 12 learned sheets per window.

| Window | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Learned centre, tapped | 12 | 12 | 12 | 12 | 12 | 10 | 10 | 7 | 6 |
| Centre restored, tapped | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 | 12 |

Both [untapped controls](phase_untapped.csv) gave all 108 expected flashes apiece. From 4.50 to just before 58.50 s the tapped learned branches had **more ignitions and fewer flashes** at the detector. Of 128 ignitions, 35 failed to emit. All 108 ignitions in the restored branches emitted. The fuel criterion predicted every one. This comparison omits the partial final window. The movie runs to the end of the observation.

[Five detectors](phase_long.csv) · [Fuel at ignition](phase_burn.csv) · Seeds 2701–2712, movie 2701. Run `python3 phase_long.py`, `python3 phase_untapped.py` and `python3 phase_long_movie.py`.

## Why less stimulation can give more light

![A one-second interruption of low-fuel ignition restores two pulses at the remote detector](phase_veto.gif)

In seed 2701 the detector lit at 42.55 s. At 43.82 s it ignited again with just 12.06% fuel. That was enough to burn, far below the 62.28% needed to shine. By the next wave it had only recovered to 46.8%. It burnt silently again. **The tail of one wave can rob the next wave of its fuel.**

We replayed the same learned branches with a diagnostic veto at this detector alone. Nine of twelve ever attempted an ignition below 20% fuel. For the other three the interventions would be identical to baseline, so we reused their records. In the nine complete windows across twelve runs we counted the following flashes.

| Which low-fuel ignitions were refused? | Flashes |
| --- | ---: |
| None | 93 |
| First tick only | 93 |
| For one second from the first attempt | 98 |
| Whenever fuel was below 20% | 103 |

A single tick often just let the next update try again. In the movie the one-second intervention refused 30 attempts. Two later flashes returned, at 48.14 and 53.91 s. Five flashes were still missing across the continuously protected trials. Low-fuel reignition explains much of the loss under these conditions.

[Veto trials](phase_veto.csv) · Seeds 2701–2712, movie 2701. Run `python3 phase_veto.py` and `python3 phase_veto_movie.py`.

## Can we stop the whole spiral?

![A disc touching the left edge stops the spiral sooner than an otherwise identical disc missing one cell](phase_edge.gif)

We varied area using the existing strike, with no change to its amplitude. A disc centred at (6,23) near the orbit was struck at twelve half-second offsets starting at zero. The observation ended at 20 s on the same clock for all arms.

| Radius in cells | 0 | 3 | 5 | 6 | 8 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| Extinctions out of 12 | 0 | 0 | 3 | 6 | 8 | 9 |

At zero offset 84 cells accepted the radius-six strike. None of those cells shone in the first second. The spiral died after 11.07 s. Omit just (0,23) and it lasted 17.70 s. In eight new matched noise streams the full disc stopped all eight by 11.74 s, the disc missing one site stopped three by 20 s, and omitting the first two columns stopped none by then. All untouched controls survived. Contact with the edge helps here, though radius five shows that contact is not essential. Survival to 20 s says nothing about indefinite survival.

[Area scan](phase_patch.csv) · [Edge tests](phase_edge.csv) · Original stream and 2401–2408. Run `python3 phase_patch.py`, `python3 phase_edge.py` and `python3 phase_movies.py`.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run `python3 train_beats.py` and `python3 turn.py` if the Study 17 checkpoint is absent. Then run the commands below in order. The movies use the same simulations or cached frames. Movie times refer to the sheet clock, irrespective of playback speed.

```sh
set -e
for study in phase phase_flash phase_local phase_transfer phase_patch phase_edge \
             phase_memory phase_path phase_sides phase_write phase_swap \
             phase_long phase_untapped phase_veto phase_check phase_movies \
             phase_delay phase_swap_movie phase_long_movie phase_veto_movie
do
    python3 "$study.py"
done
```

The spiral clock starts 65.6 s after the last driving tap of seed 2203. A CSV seed of 0 keeps its original stream. Other seeds replace future draws at that checkpoint. The sheets have 41 × 41 cells, open edges, 80% updates, ±1% light noise and 10 ms ticks. Coordinates are zero-based (x,y). Tap times refer to completed ticks. Natural ignition is recorded on the step that ignites the cell. Light means flame above q − 0.02. Times in CSVs are ticks except the fresh-sheet transfer tables, which use milliseconds, and the explicitly labelled equivalent full brightness duration. Zero as an arrival means no new onset in the observation window. For branches taken partway through a pulse, the onset history before the branch is excluded. Negative radius or tap time denotes a control. The first-burn criterion concerns ignition, not a later re-ignition.

**Scope.** The many spiral forks share one history. This particular spiral did not form when Study 16 was rerun at 5 ms. Only the fresh-sheet crossing test here was independently repeated at both step sizes. Restoring a threshold, exchanging fields, blocking or vetoing selected ignitions and choosing a stimulus from a future control are experimental interventions. The unmodified sheet has none of those facilities.
