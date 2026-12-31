# Does one tap choose a direction?

![A central tap on a trained sheet, its transposed memory and a reset copy](common.gif)

Watch the four white squares when the film pauses at 1.25 seconds. The top row shows the persistent change in emission threshold, 0.30 − q. Below it a wave spreads from one tap. The left sheet lights the north and south squares first. Transposing q alone makes the west and east squares light first. With q reset the front is almost circular.

**The memory gives a head start. Every route still fires.** All 1,681 cells emitted in every one of the 162 primary runs. The fronts died out before eight seconds. No cell compared the four outputs, imposed a deadline or stopped a late wave.

## What changes when two memories compete?

![The same tap after initial training, conflicting pairs or alternating taps](common_challenge.gif)

We used the [Study 22](SELECTIVE.md) histories. Each sheet learned a first line from twelve pairs. Some then received twelve opposing pairs on the perpendicular axis or the same 24 individual taps separated in time. After recovery we tapped just the centre with learning still active. The four observation cells are 14 lattice steps from the centre.

| History | Predicted faster axis | Mean lead | Mean arrival wins | Both ends beat both alternatives |
| --- | --- | ---: | ---: | ---: |
| First line | Original | 256 ms | 18/18 | 18/18 |
| Transpose q | Perpendicular | 247 ms | 18/18 | 18/18 |
| Conflicting pairs | Perpendicular | 56 ms | 17/18 | 14/18 |
| Alternating singles | Original | 47 ms | 18/18 | 11/18 |
| Reset q | Original by convention | 5 ms | 9/18 | 3/18 |

The lead is the opposite axis's mean first emission time minus the predicted axis's mean. A positive mean can hide a late endpoint. For example, after conflicting pairs the lead ranged from −5 to 120 ms. These are matched simulations with repeated reads on copies, not 18 independent training histories. [Arrival data](common.csv) include radii 8 and 18.

## Can one fixed instant reveal the line?

For the first line we looked for times when both trained endpoints were emitting and both other endpoints were dark. On a 10 ms grid the intersection across all 18 centred runs was **1.20 to 1.30 s**. We fixed the midpoint before trying new read noise. This uses the instantaneous emission condition, not a record of earlier arrivals.

At 1.25 s the pattern appeared in 30/30 centred and 60/60 one-cell shifts on new probe streams. Resetting q gave 0/30 for the original axis. After conflicting pairs only 8/30 showed the new axis alone at that same instant. A deadline chosen for one strong line works poorly after reversal. [Window data](common_window.csv).

![One trained horizontal line read at three offsets](common_shift.gif)

We then trained eight fresh sheets with the time and detector positions fixed. The trained axis alone was lit in 8/8 centred tests, 16/16 one-cell shifts and **7/16 two-cell shifts**. Of the latter, moving across the line succeeded 1/8 times and moving along it succeeded 6/8 times. In the right panel the front has yet to reach the two intended squares at the pause. It reaches both later. [Fresh data](common_fresh.csv).

A downstream process would need to exploit that brief interval locally. The current demonstration uses a clock and observation points supplied by the experimenter. It has no internal decision mechanism.

## Reproduce

See the [predictions and follow-up decisions](COMMON_PLAN.md). From this directory with the sheet requirements installed, run the following. Skip the first command if the Study 22 confirmation maps exist.

```sh
set -e
python3 selective_confirm.py
python3 common.py
python3 common_window.py
python3 common_fresh.py
python3 common_report.py
python3 common_movie.py
```

* The open 41 × 41 sheet starts each read with full fuel, no flame and only q retained. The [local update](common.py) uses the Study 22 gentle rule, update probability 0.8 and ±1% emitted light noise. Every read starts from a separate copy. Offset tests move the tap right or down. The transposed control exchanges rows and columns of q without transposing the read noise.
* Training seeds 3202–3205 use 10 ms steps, with 3202–3203 repeated at 5 ms. Even seeds learn vertical first, odd horizontal. Read seeds are 1000 times the training seed plus 701–703 for arrivals and window selection, then 801–805 for validation. Fresh training uses 3301–3304 at both steps with offset 901 for reads.
* The first two films use 3202 and read stream 3202701. The offset film uses 3301 and 3301901. All use 10 ms steps, showing every 50 ms through 3 s. White saturates at 0.06 stored change. Gold shows the local emission ramp before multiplicative noise, from zero at q − 0.02 to full at q + 0.02. The white outlines surround the four observed cells.
