# Can light leave a silent shadow?

## Before running

Use point taps only. Send a wave across a fresh sheet and tap a recovering cell near the threshold for relaunch. Look for a flash that starts flames in neighbouring cells without those cells ever emitting. Compare a point test wave with and without that flash. A silent obstacle should change arrivals at untouched cells despite a matched launch. A delay or detour is plausible. Total blocking is a stronger test. Distinguish direct depletion, light-triggered silent cells and ordinary recovery behind an emitting front. Keep the original rule, continuous time evolution and matched noise.

## After screening fresh sheets

The weak flash failed to excite neighbours before full relaunch in the first screen. Use repeated opposing point waves to lower q near the centre. Then prime from the centre and try an early second tap there. I expect some cells on the old collision line to shine when the surrounding material can still only burn silently.

## Two dark wings

The early wave on a trained diameter has two dark flanks. A possible way to make an isolated silent mark is to train the centre from several directions so the line becomes a spot. Try rotating the pair and a converging ring of point sources. Look for an excitation that recruits neighbours but goes no further. If found, send another wave at it from the side.

## Repeat the point tap

The two dark flanks are more extensive than the isolated flashes. Repeat the centre tap at 4.5 s intervals on the original trained line. Look for shapes that persist, open or alternate. Compare skipping the second centre tap and measure the third. Separate non-emitting cells triggered by light from unreached cells, and inspect what the next wave does at them.

## Before the causal comparison

The 4.5 s film suggests that the third wave travels vertically between two silent strips. Stop after three taps. Observe a 25 × 25 central square where the second wave has finished. Compare intact runs with omitting tap two. On a diagnostic copy only, restore the fuel of non-emitting, light-ignited cells there from the matched omission history immediately before tap three. Expect lateral travel to return if the depleted strips cause the confinement. Measure emission at (10,20), (30,20), (20,10) and (20,30). Compare 4.5 and 4.8 s intervals and a finer step. Check fresh seeds.

## Check for returning activity

At 4.8 s the second wave can still be moving near the edges. Omit tap three to check that it does not come back into the observation square. Also run the same three taps without the earlier collisions. I expect no returning activity and little useful propagation from the second tap in the untrained condition.

## Geometry check

Rotate the original pair by 45 degrees and by 90 degrees. Keep all three central taps fixed. Predict the silent cells lie to either side of the new perpendicular bisector. Compare mean squared distances along and across the original input axis before and after rotation. Use fresh seeds and a finer step. Check the direction of the first 2.5 s of propagation after tap three as well.

## A wave makes its own walls

![Three taps at one point, with silent burns from the second wave annotated on the right](shadow_wings.gif)

Watch the third wave start between the two dotted strips and spread around their ends. The left panel is emitted light alone. The right shows the same run with a retrospective overlay. Dots appear as cells ignite from neighbouring light during the second wave. We only mark cells in the central 25 × 25 square that never emitted during that interval and had stopped burning by the third tap. The dots persist as a record. They are invisible to the simulation.

Seed 2101, 10 ms. Before the film, touch (10,20) and (30,20) simultaneously ten times, 14 s apart. Leave another 14 s after the last pair. Now tap only (20,20), three times, 4.8 s apart. The three stimuli are identical. No exterior reset, no hand-drawn lines, no cell modifications. The first wave spreads broadly. During the second, 572 cells in the square shine. The other 53 ignite from light and spend fuel without shining. Only three of those 53 emit after the third tap.

The earlier collisions leave some cells with a lower emission threshold. A plausible explanation is that they can shine during partial recovery, while their neighbours have enough fuel to respond but too little to shine. The silent strips are temporary. The threshold pattern and the fuel pattern can both steer the next wave.

## Rotate the two training sites

![Three directions of prior training and the same point test](shadow_rotation.gif)

Seed 2153, 10 ms. White circles mark the two earlier sources. The three later taps stay at the centre. At 2.45 s the brown trail shows the direction especially clearly. Activity near the outer corners at the start belongs to the preceding wave.

Within a radius of 12 cells we recorded every cell emitting in the first 2.5 s after tap three, counting each once. For each axis take the root mean square of the projected displacement from the centre. Spread perpendicular to the line between the training points was **3.72–4.73 times** the spread parallel to it in nine runs. The two sites are the centre plus and minus (10,0), (7,7) or (0,10). Seeds 2153 and 2161 at 10 ms and 2153 again at 5 ms.

This describes the early shape. The earlier threshold pattern rotates too, so the rotation alone cannot establish what the silent cells contribute.

## What changes if we restore only the missing fuel?

![Matched intact sheet, refuelled diagnostic copy and omitted third tap](shadow_control.gif)

Seed 2101, 10 ms. Just before tap three, on a **diagnostic copy only**, replace fuel at the 53 dotted positions with the values they would have had if tap two had been omitted. Keep q, flame, the launch cell and all other cells unchanged. The centre emits at 240 ms in both runs. On the copy, all 53 cells now emit. Surprisingly the wave dies locally. On the original, the wave reaches both side detectors after going round the ends.

| At 4.8 s spacing | Silent cell observations that later emitted |
| --- | ---: |
| Intact | 20 / 321 |
| Restore fuel at those cells | 321 / 321 |
| Omit second tap, measure the same positions | 321 / 321 |

Seven runs contributed 34–55 marked cells each. These totals count correlated cells, not independent trials. Seeds 2101, 2111, 2121, 2131 and 2141 at 10 ms, with 2101 and 2131 repeated at 5 ms. The entire central square is free of flame before tap three. With that tap omitted there are no new emissions in the square, even while the previous front finishes near the edges. Without the initial training the second tap produces no emission there in these runs.

The effect on distant transmission is mixed. With detectors ten cells east and west, six intact runs reached both. Two of those six lost both arrivals on refuelling. Four still reached both, and the remaining run reached neither in either condition. The temporary obstacle reliably changes which cells participate locally. It does not guarantee a particular distant output. At the exploratory 4.5 s spacing, residual activity in the square or failed launches complicate the comparison. Those data are retained separately in the same table.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in order.

```sh
python3 shadow_test.py
python3 shadow_controls.py
python3 shadow_angle.py
python3 shadow_movies.py
python3 check_shadow.py
```

[Main measurements](shadow.csv) · [Controls](shadow_controls.csv) · [Rotation](shadow_angle.csv) · [Unchanged cell](medium.py) · [Writing rule](chain.py)

The open 41 × 41 sheet uses 80% stochastic updates and fresh ±1% light noise. All matched continuations use identical random draws. Times in the tables are milliseconds, with zero for missing arrivals. After tap three observe up to 10 s or until all flames vanish. The films sample at 100 ms. Pilot scripts in order were [fresh screen](shadow.py), [earlier relaunch](trail.py), [training count](shadow_lab.py), [alternative training geometries](spot.py) and [pulse trains](wings.py). The pilots informed the chosen intervals. The key result here is local silent depletion caused by light from a travelling wave. The experiment has yet to demonstrate spontaneous selection of the training sites or a self-sustaining switch.
