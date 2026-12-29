# Can a tap leave a silent obstacle?

## Before running

Try using the wake of a wave. Send a front from row 1. Touch the middle while it is still recovering. I expect enough fuel to accept a tap but too little to emit light. Could this consume enough fuel to stop a second wave launched from row 1 at 6 s? Try no middle taps, one row and a few rows centred at row 20, at 4 and 5 s. Check that the touch is silent, the second wave has identical arrival across row 8 and the entire width of row 34 stays quiet. No state copying, resets, walls or new rules. Check fresh seeds, timing and integration step before drawing conclusions.

## After the pilot

At 4 s a one-row touch went dark but the wave crossed. Three rows stopped it. Try two rows and omit just one cell at (20,20) in three rows. Predict that a single omitted touch may relay a signal across the gap. Check a two-cells-wide opening as well. Test seeds 2001, 2017, 2027 at 10 ms and repeat 2001 at 5 ms. Change the touch time to 5 s or let the test wave wait until 9 or 12 s. Check that the touch alone never emits after the planned launch by omitting the launch.

## Before the learning check

The wake trick works without training. Can earlier horizontal waves still shift passage as in Study 13? Use 24 isolated taps at (3,20), 14 s apart, then the primer 14 s after the last tap. Compare waiting the same duration. Keep the entire sheet, including the launch site, untouched between events. Test the full three rows at 4 s, vary the second front from 6 to 9 s in 0.25 s steps. Predict training brings forward the first passage. Check timing at entry because whole-sheet training may also speed the approaching wave. Use seeds 2051 and 2063 at 10 ms and repeat 2051 at 5 ms.

## Watch the dot

![A missing tap allows one cell to light and regenerate a travelling front](quiet_relay.gif)

Look just below the front in the right panel at 8.85 s. One cell shines. The wave reappears below it and spreads across the sheet. In the middle panel that cell had received one extra tap nearly five seconds earlier. The incoming wave dies.

The orange panels show which cells emit light. The blue panels show remaining fuel. The experimenter strikes row 1 at 0 s, taps the indicated middle cells at 4 s and strikes row 1 again at 6 s. Nothing else is done to the material. The full middle stimulus is three complete rows, 19–21, on an open 41 × 41 sheet. The right panel omits just (20,20). Seed 2001, 10 ms.

A tap starts a small flame in a receptive cell. A cell can burn fuel without reaching the threshold where its neighbours see light. The first wave leaves the middle in precisely that state. Tapping the centre cell again costs it fuel, and leaving it alone lets it recover. In this example at 6 s it has 0.162 fuel if touched and 0.482 if spared. The middle taps leave q unchanged. This is a temporary memory in fuel.

## How wide is wide enough?

![Light crosses one or two silent rows but stops at three](quiet_width.gif)

Same timing and seed. The kernel extends up to six cells and weakens rapidly with distance. A dark cell need not block all communication across it. In this geometry two entire rows can stay dark while cells beyond them light up. Across three rows the front needs help.

| Middle stimulus | Emitting cells in row 20 during test | Tests reaching all 41 cells of row 34 |
| --- | ---: | ---: |
| None | 41 | 8/8 |
| Row 20 | 0 | 8/8 |
| Rows 19–20 | 0 | 8/8 |
| Rows 19–21 | 0 | 0/8 |
| Same, sparing just (20,20) | 1 | 8/8 |
| Same, sparing columns 20 and 21 | 2 | 8/8 |

The eight checks combine taps at 4 or 5 s with three seeds at 10 ms and one repeat at 5 ms. They share inputs and are not eight independent training histories. In the one-cell case rows 19 and 21 stayed entirely dark. All tested fronts reached every cell of rows 8 and 14. First emission times through row 8 matched the no-touch control exactly. The programme also checks that q everywhere and fuel outside the stimulus are identical at test launch. Omitting the second launch produced no later arrival. Waiting until 9 or 12 s after a 4 s touch gave full passage through all three rows in every check.

The earlier [exterior reset](PASS.md) is gone. The experimenter still supplies the timing and spatial pattern of the taps. The sheet did not choose where to put the obstacle. The omission has an effect only in the context of the other inputs.

## Does older experience change this?

![After 24 horizontal waves an intact sheet passes the test earlier in one run](quiet_training.gif)

Seed 2051, 10 ms, test at 6.75 s. Before the movie the right sheet experienced 24 waves from the left with enough time for full recovery. Both sheets then get exactly the same three-row stimulus. The table shows the earliest successful test in a sweep from 6 to 9 s in 0.25 s steps. Times are relative to the first downward wave.

| Seed and step | No previous traffic | Previous traffic |
| --- | ---: | ---: |
| 2051 · 10 ms | 7.00 s | 6.50 s |
| 2063 · 10 ms | 7.25 s | 6.75 s |
| 2051 · 5 ms | 7.25 s | 7.25 s |

Training changed the timing of the incoming front too. The 5 ms rerun showed no change in first successful test at this resolution. This leaves the role of lasting learning in the intact switch unresolved. The single-cell omission worked at both time steps without any training.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in order.

```sh
python3 quiet.py
python3 quiet_runs.py
python3 quiet_learning.py
python3 check_quiet.py
python3 quiet_movies.py
```

[Pulse trials](quiet.csv) · [Earlier experience](quiet_learning.csv) · [Simulation](quiet.py) · [Checks](check_quiet.py)

Use the unchanged [cell](medium.py) and [local writing rule](chain.py), with 80% updates and ±1% emitted light noise. Seeds 2001, 2017, 2027 at 10 ms and 2001 at 5 ms. Each trial starts fresh, without interventions apart from strikes. The learning comparison gives 24 taps at (3,20) separated by 14 s and waits another 14 s after the last. Fuel and flame recover naturally. Each possible continuation starts from the complete same history. A blank comparison skips idle time with matched future noise. No region is replaced or reset.

CSV times are milliseconds. Row counts refer to emission after the test launch. Zero arrival time denotes no emission. The lit sample count is summed over targeted cells between touch and launch. Residual flame counts are taken just after the test strike, which itself starts small flames. Films sample every 100 ms and slow down near the relay. The field is unchanged by all observations.
