# Can the sheet ignore a passing wave?

## Watch the choice

![The same vertical memory gets simultaneous, alternating or repeated single taps](selective.gif)

The left sheet receives two simultaneous taps every 15 seconds. The middle gets a single tap, alternating top and bottom. The right gets just the top tap. Each starts with the same vertical line. Watch the horizontal bar. All three lose some of the first memory, but the left sheet writes a strong second one.

![Matched waves, fuel and stored changes on the first, sixth and twelfth inputs](selective_waves.gif)

Seed 3202, 10 ms. The rows have identical random draws. White shows the change in emission threshold, 0.30 − q. We show actual flame, fuel and q during each selected input. No intervention restores or erases a mark.

## What can a cell actually know?

![Light from the two sources and the corresponding nearer single wave](evidence.gif)

We first replayed [Study 21](REVERSAL.md) with its adaptive mark frozen, before choosing a rule. The boxes cover the old line away from the intersection. The middle panel is an observer's comparison assembled from separate runs. Each location shows what it would receive from its nearer source alone. All three calculations share identical initial conditions and random draws. The right panel shows the absolute difference in incident light.

At the upward crossing of flame 0.30, **365 of 396 old-line observations** had exactly the same history of incoming light in the pair and the corresponding single. Even where they differed, no sample on the old line differed by more than 0.1. Waiting until the downward crossing did little to help. In contrast, the incoming light history differed at every one of the 396 new-line observations.

These are observations across six runs, with 66 cells in each strip. They share inputs and are not independent trials. In this geometry almost all old-line cells lack a direct clue at the update instant. Identical histories force identical decisions for a deterministic local rule with the same state. Other cells can have very different evidence, especially where the waves meet. The middle panel does **not** describe information that a cell can access.

Seed 3102 at 10 ms in the movie. [Measurements](evidence.csv) · [Later sampling](evidence_late.csv) · [Predictions](SELECTIVE_PLAN.md).

## Change a single coefficient

Let m = 0.30 − q denote the stored change. As in Study 21, update once as flame rises through 0.30, using incoming light L at that instant.

```python
if L >= 4.5:
    m = 0.75 * m + 0.01 * (L - 4.5)
else:
    m = 0.95 * m
q = 0.30 - clip(m, 0, 0.08)
```

This still uses one stored scalar. In silence there is no update. A weak event costs 5% of the mark. A sufficiently bright event mixes in new evidence. It can still weaken a strong mark. There is no variable for direction, no count of taps, no clock in the cell and no label for an input's meaning.

![Three weak-event losses on the same pair and single tasks](selective_controls.gif)

The pilot compared losses of 25% (Study 21), 0% and 5% below 4.5, keeping the bright-event rule unchanged. In seed 3201 the 25% rule switched but lost almost all the original preference after single waves. At 0% it kept the old preference even after the conflicting pairs. We chose the intermediate rule before running fresh histories. Seed 3202 in the movie. The starting maps here differ because each rule first learned from a blank sheet. Comparisons down a column share the same starting map.

[Pilot](selective_pilot.csv) · [Benchmark runs](selective_controls.csv) · [Confirmation](selective_confirm.csv).

## Would a constant 5% loss do?

![Comparison of uniform and light-dependent losses](selective_flat.gif)

We kept the gain for bright events identical and retrained from blank with 5% loss on every event. After twelve conflicting pairs the **old** axis still led by 370–535 ms in all twelve probes across four histories. This control also started with a much stronger old line. The result shows that constant 5% loss failed over this training schedule. It leaves open whether another constant or a longer challenge would work.

[Constant loss](selective_flat.csv) · [Constant-loss probes](selective_flat_read.csv)

## Can another wave read it?

![Frozen probes along each axis on copies of the same sheet](selective_probe.gif)

Each row has its own learned q map in the middle. On either side, matched probe waves pass through identical recovered copies with learning off. The difference in arrival times is an external measurement. The sheet has no built-in comparison or choice mechanism.

| Inputs after the initial line | Faster direction, 10 ms | Faster direction, 5 ms |
| --- | ---: | ---: |
| 12 simultaneous pairs | New by 74 ms | New by 73 ms |
| 12 pairs with one source 100 ms late | New by 74 ms | New by 46 ms |
| 12 singles alternating between sources | Old by 163 ms | Old by 167 ms |
| 24 singles alternating between sources | Old by 87 ms | Old by 84 ms |
| 12 singles from just one source | Old by 161 ms | Old by 168 ms |

The signs held on every one of three matched probe streams in all six histories for all five conditions. The 24-single comparison matches the number and positions of the individual taps. The 12-single comparison matches the elapsed time and number of waves passing most sites. Neither matches both simultaneously. The 100 ms delay is a single fixed offset.

The simultaneous pairs left **51%** of the old line's strength at 10 ms, compared with **49%** after 12 alternating singles. Mean stored change along the new line was 0.02394 versus 0.00297. At 5 ms the corresponding retention figures were 48% and 45%. This evidence goes against selective erasure of the old mark. Most of the distinction came from writing the competing mark.

[Raw probes](selective_reads.csv) · [Per-history means and ranges](selective_summary.csv).

## Move the competing mark

![The two middle sheets exchange just the three rows of the new line](selective_swap.gif)

On fully recovered copies we exchanged the three rows of the new horizontal line, or three columns for a horizontal starting memory. This includes the intersection. The two outer sheets in the movie are unchanged. The two inner sheets are the diagnostic copies. The experimenter alone performs the exchange. This tests where the functional distinction resides, without building any geometry into the update rule.

The preference followed the donor strip in all twelve exchanges (six histories, both directions, one paired read stream). Giving a pair-trained sheet the singles strip restored the old lead by 120–200 ms. Giving a singles sheet the paired strip produced a new lead of 40–160 ms. The detector lies on the strip, so this is evidence for a stored route. It does not show that an arbitrary remote location can interpret the pattern.

An additional check started from blank q. With no original mark, twelve pairs gave the new axis a 400–480 ms advantage. Alternating singles left the axes within 30 ms of each other. A new line therefore forms even without any competing memory. [Diagnostic copies](selective_cuts.csv).

## Can the sheet be read with learning left on?

![Repeated probes along and across the memory with learning enabled](selective_live.gif)

On two separate copies we sent twelve ordinary probes from one direction, with learning enabled throughout. After the first probe 91–95% of the original line strength remained. After twelve, 40–52% remained. In all twelve continuations the original direction was still faster by 70–195 ms on a fresh two-axis diagnostic read. The memory is usable after repeated reads, but these reads are destructive. [Live reads](selective_live.csv).

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run in sequence. Skip the first command if the [Study 21](REVERSAL.md) adaptive maps already exist.

```sh
set -e
python3 reversal_confirm.py
for study in evidence evidence_late selective selective_confirm selective_reads \
             selective_cuts selective_live selective_flat selective_report \
             selective_movies selective_probe selective_live_movie \
             selective_flat_movie selective_check
do
    python3 "$study.py"
done
```

* Frozen light comparison uses Study 21 seeds 3102–3105 at 10 ms and 3102–3103 at 5 ms. The rule pilot uses 3201 at 10 ms. New histories use seeds 3202–3205 at 10 ms and 3202–3203 at 5 ms. Finer runs repeat seed numbers. Benchmark arms use 3202–3203 at both steps. All movies except the light comparison use seed 3202 at 10 ms.
* Open 41 × 41 sheet, per-step update probability 0.8, emitted light noise ±1%. Alternating and paired inputs start from the same trained sheet for each rule. Even seeds learn the vertical line first, odd confirmation seeds horizontal first. The pilot started vertical. Left and right contacts are (8,20) and (32,20), top and bottom (20,8) and (20,32). Alternating starts at the top or left. The delay test shifts the bottom or right stimulus only. All other launches are 15 s apart. After extinction we aggregate the remaining independent fuel updates by their binomial count and verify complete recovery.
* Training stream = 1000 × seed + input number, 1–12 initially and 13 onward for the challenge. Frozen probe streams use offsets 501–503. The cuts, movie reads and live-read diagnostics use 501. Probes run from (20,3) to (20,37) or (3,20) to (37,20) with transposed noise. Arrival is first light. In the CSVs, a positive lead means the original axis wins. Source identity and geometry do not enter the cell update.
* The old vertical line measure averages 0.30 − q in columns 19–21 over rows 6–16 and 24–34, excluding the intersection. Transpose for horizontal. Strength retention divides by that sheet's value after initial training. The field comparison and arrival detectors are external. No new state or side channel was added. [Study plan and exploratory decisions](SELECTIVE_PLAN.md).
