# Sheet notebook

## 2026-12-28 · Predictions before the first run

Use the graded light rule from [neuron2025](https://github.com/pilgrimbeart/neuron2025/tree/cc562f141bf6406542f180f9b9ce621aad473a73/experiments/propagation). An 81 × 81 square with open boundaries, gain 16, Gaussian σ 1.5 cells, q = 0.30. At each step each cell independently updates with probability 0.8. Each emitter has fresh uniform ±1% light noise. Use the same random draws in each condition. Explore seed 11 at 5 ms, then check seeds 23, 47 and 91 at 5 and 2.5 ms. Record 8 simulated seconds. Observers never feed measurements back.

1. Strike the line x = 4 once. Raise q to 0.38 inside a radius-15 disc centred at (40,40). Predict later first ignition at (60,40) than on the blank twin. Expect less delay at (60,10). Use time of first ignition, without interpreting a dent as focusing.
2. Strike x = 4 and x = 76 together and separately. Predict no second crossing at x = 20 or 60 after collision. Compare peak incident illumination in the central column against the larger of the two single-front peaks, per cell in rows 10–70. Measure whether cells at the meeting receive more light even when their own flame saturates. Peak over the whole run is an observer statistic. No cell stores it. A null result is useful.

The earlier [ring notebook](ring/NOTEBOOK.md) is archived separately.

## 2026-12-28 · Follow-up prediction after inspecting seed 11

Peak light was almost unchanged (ratio 1.0014). Once a broad band is glowing, a cell can be surrounded by light even in the one-front control. The threshold crossing may be more revealing. Without changing any cell dynamics, measure the light received on the very update that first ignites each cell. Compare the median over the same centre line with the stronger matched single-front value per cell. Prediction: the combined front will more often overshoot threshold. A larger median alone would not demonstrate reliable single-cell recognition. Check how it changes with step size.

## 2026-12-28 · Third prediction after the ignition test

Across the seven runs the ignition ratio ranges from 0.980 to 1.008. The ignition threshold itself selects similar values. Look a little later, using an event already present in the cell. On the first update that raises the flame through q, measure the incident light used for that update. By then two incoming fronts should illuminate a larger fraction of the neighbourhood than one. Predict a ratio above one in every trial. Compare to the stronger of the two singles at each site, and check the distributions separately. This is exploratory reuse of seeds. Confirm with new seeds 101 and 137. No new state or feedback.

## 2026-12-28 · Launch speed prediction

Change only the initial flame of the line at x = 4 from 0.12 to 0.24 or 0.36. All other cells have the same q = 0.30. Predict an earlier arrival, but less than 5% change in established speed on average. Measure median first arrival across y = 10…70 at x = 20, 44 and 68. Compare the head start at 20 and 68 and speed over 24-cell intervals. Match seed 11 at 5 ms, then 23, 47, 91 at both 5 and 2.5 ms. The apparatus supplies the stronger flame only once. This tests amplitude, not all possible ways of encoding speed.

## 2026-12-28 · Outcomes

[Reproduce](sheet/README.md) · [paired trials](sheet/measurements.csv) · [launch trials](sheet/launch.csv) · [animated comparisons](README.md)

All 11 matched sets (including the four new seed/step combinations) reached all 6,561 cells in every condition. The imposed disc delayed the centre 0.730–0.780 s and the flank 0 s. The two-front probes in columns 20 and 60 each ignited once. This counts events, without tracking wave identity.

Each ratio below is the median across 61 centre-line cells of the two-front signal divided by that same cell’s larger single-front signal. Intervals are ranges of trial medians, not confidence intervals. Cells in a trial are correlated.

| Observation | Range |
|---|---:|
| Peak flame | 1.000 |
| Peak incident light | 1.0008–1.0014 |
| Incident light at ignition | 0.979–1.014 |
| Incident light on the update crossing q | 1.619–1.679 |

For the last measurement, fresh seeds 101 and 137 gave 1.620–1.670. Within each trial the two-front fifth percentile exceeded the single-control 95th percentile, narrowly for seed 11. The two tails can overlap. Do not infer a general collision detector. q marks the midpoint of the emission ramp. The sample uses the incoming light **before** the update that carries flame through that midpoint. The display remembers the reading. The sheet does not.

For launch strengths 0.12, 0.24 and 0.36, respectively, mean speeds over x = 44–68 were 12.312, 12.344 and 12.344 cells/s. Comparing the extremes, the mean lead was 0.245 s at x = 20 and 0.255 s at x = 68. The largest paired change in late speed was 0.77%. These means pool seven seed/step pairs. A difference in arrival time alone is insufficient evidence of a different mode of propagation.
