# Can the sheet change its mind?

## Start with the simplest change

Two simultaneous taps on the left and right send waves towards one another. They meet along a roughly vertical line. Repeat twelve times, then move the two taps to the top and bottom for twelve lessons, then move them back. We ask which direction a new wave can travel faster after **all** fuel has recovered.

![Five rules on the same sequence of 36 pairs](reversal.gif)

The rings mark the taps. Brightness shows the stored change in the emission threshold, m = 0.30 − q. Each frame is the same fully recovered sheet one lesson later. Seed 3102 at 10 ms. See [training](reversal_confirm.csv) and [predictions](REVERSAL_PLAN.md).

The original rule only lowers q. When flame rises through 0.30 the cell samples light L from its neighbours. It strengthens the mark by 0.01 times the excess above 4.5. We tried letting a shortfall weaken the mark by the same amount. This **signed** rule cleared a lot of background but left the original line in charge.

Why? On the first contradictory example in the pilot, 27 of 29 strongly marked cells on the original line still received light above 4.5. They were already shining early enough to illuminate one another. The mean reading was 5.50 when contradicting the line and 6.62 when reinforcing it. Both groups would usually strengthen. This is consistent with mutual reinforcement. The frozen measurement alone cannot establish its precise source.

The **early** rule sampled at the cell's own q. In the same frozen diagnostic, none of those 29 cells crossed the light criterion on contradiction and only three did on reinforcement. This version switched quickly but wrote a weak mark. The moving threshold can cross flame again within a burn. We did not add a latch.

## One state variable, two directions

The **adaptive** rule keeps the original sampling instant. A cell that is already sensitive needs more evidence to become even more sensitive. Its light criterion rises from 4.5 on a virgin cell to 6.5 at the strongest possible mark.

```python
# Once, as flame rises through 0.30
criterion = 4.5 + 25 * (0.30 - q)
q = clip(q - 0.01 * (incoming_light - criterion), 0.22, 0.30)
```

This uses only q and quantities already available to the cell. The experimenter chose 25 using the pilot measurements. No timer, orientation label, comparison sheet, reward or extra persistent state enters the rule. In terms of the stored mark the same calculation is:

```python
m = clip(0.75 * m + 0.01 * (incoming_light - 4.5), 0, 0.08)
```

The second form exposes the 25% discount on each qualifying event. During silence there is no event, so the memory does not fade.

![Selected waves under the adaptive rule, with flame, fuel and threshold shown separately](reversal_wave.gif)

Seed 3102, step 10 ms. The two line strengths exclude their intersection. On all four 10 ms confirmation histories, the newly trained line overtook the previous one on the third conflicting example in both directions. At 5 ms it took four or five. After the first contradictory example the old line retained 55–62% of its strength at 10 ms and 71–73% at 5 ms.

## Does the choice affect another wave?

![Two frozen probes test the same recovered q map from perpendicular directions](reversal_probe.gif)

Each read uses two fully recovered copies. Strike (20,3) on one and (3,20) on the other. Measure first emission at the opposite point, respectively (20,37) and (37,20). Learning is disabled. The second probe transposes the field and the noise coordinates so the same noise drives the same relative positions. No probe alters the training sheet. The film shows seed 3102 at 10 ms with read seed 3102501.

The table reports mean milliseconds by which the **currently trained** direction wins. Negative means the old direction still wins. The same one probe stream per history is used for every method, with four histories at 10 ms. At lesson 13 the direction has just changed.

| Rule | Lesson 12 | Lesson 13 | Lesson 24 | Lesson 36 |
| --- | ---: | ---: | ---: | ---: |
| Original | 722.5 | −710 | −425 | 417.5 |
| Signed | 545 | −502.5 | −347.5 | 332.5 |
| Passive, 120 s half-life | 565 | −542.5 | −197.5 | 352.5 |
| Early | 52.5 | 15 | 50 | 55 |
| Adaptive | 302.5 | −172.5 | 307.5 | 275 |

The frozen speed preference first switched strictly in favour of the new line after 3–5 contradictory lessons at 10 ms and 5–6 at 5 ms, using the first probe stream. This can lag behind the stored line crossover.

The adaptive sheet retained its previous preference after one conflicting lesson, then switched. Three probe streams per history at lesson 24 gave a mean advantage of 324 ms at 10 ms and 362 ms at 5 ms. The two finer histories are repeats of seed numbers at a different step. They are a sensitivity check. They are not independent replicates of the four 10 ms histories.

## Does it keep working?

![Ten alternating blocks with vertical and horizontal changes plotted over time](reversal_long.gif)

On one uninterrupted 120-lesson run, seed 3102 at 10 ms, all ten block-end probes favoured the latest orientation by 200–300 ms. The graph measures mean stored change in the two strips. The actual detectors are evaluated separately on copies. After 36 lessons across four histories, the adaptive sheet had 12–15 cells at the q floor, compared with 249–274 under the original rule. This checks repeated reversal on one task. It does not show unlimited capacity.

## Silence and ordinary traffic

![Silence, matching pairs, contradictory pairs and a single passing wave compared after identical training](reversal_interference.gif)

We branched after lesson 12. The film shows the first minute, seed 3102 at 10 ms. Four more matching pairs strengthened the old line. Four orthogonal pairs replaced most of it. **Even a solitary passing front weakened it.** After four single taps at 10 ms the old line retained 15–18% of its strength for a source from the original pair and 3–8% for one from the opposing pair, rounded to the nearest percent. At 5 ms these ranges were 31–34% and 15–25%.

In a separate eight-minute quiet interval, the adaptive rule preserved every q exactly. The baseline passive rule retained one sixteenth of the stored change. We evaluated the silent interval analytically because there were no flames and all cells had full fuel. Time alone cannot erase this adaptive memory, but even an innocent read can weaken it if learning remains enabled.

## Is bidirectional learning necessary?

![Faster passive loss and a fixed loss at each event also allow a switch](reversal_discount.gif)

We tested two more controls. Fast passive loss continuously discounts memory by 25% every 15 seconds. The event control keeps 75% of the old mark each time flame rises through 0.30 and adds only positive evidence. Unlike fast passive decay, this leaves memory unchanged in silence. Unlike the adaptive rule, it discards the size of the light shortfall.

| Rule | Lead of new direction after 12 conflicting examples, ms |
| --- | ---: |
| Fast passive | 180, 250, 255 |
| Fixed loss per event | 240, 340, 350 |
| Adaptive | 240, 310, 390 |

In order, seeds 3102 and 3103 at 10 ms and 3102 at 5 ms, one shared probe stream per history. Movie seed 3102 at 10 ms. The controls show that faster forgetting alone can produce reversals in regularly spaced lessons. **We do not need a finely graded penalty for weak light to switch.** The event-based alternatives also have the advantage of indefinite retention during silence in this simulation.

![Four waves from above versus four opposing lessons, comparing three learning rules](reversal_traffic.gif)

With four single taps from one source of the competing pair, the fixed event discount retained 38–41% of the original line strength on those three histories. The adaptive rule retained 3–15%. The discount rule still favoured the old axis after four conflicting pairs in all three tests. It eventually switched by twelve. This is a trade-off between keeping a memory through incidental traffic and changing it quickly. We have not shown that the cell recognises which traffic is relevant. The simpler rule is a useful starting point for the next experiment.

## Reproduce

From `sheet/` with [requirements.txt](requirements.txt) installed, run the following in sequence. The study does not modify the common sheet or the earlier learning rule.

```sh
set -e
for study in reversal reversal_diag reversal_confirm reversal_read reversal_report \
             reversal_challenge reversal_controls reversal_switch reversal_movies \
             reversal_more reversal_traffic reversal_check
do
    python3 "$study.py"
done
```

Pilot seed 3101, main seeds 3102–3105 at 10 ms and 3102–3103 at 5 ms. Even seeds learn vertical first, odd confirmation seeds horizontal first. The pilot used vertical first. At 10 ms this gives two runs per starting orientation. Use training draws 1000 × seed + lesson number and probe draws 1000 × seed + 501, with offsets 502 and 503 for additional adaptive block-end probes. The diagnostic replays lesson 13 with updates to q disabled. All films use seed 3102 at 10 ms. The two sources are (8,20) and (32,20), or (20,8) and (20,32). Coordinates start at zero. Inputs recur every 15 seconds. The line metric averages columns 19–21 and rows 6–16 and 24–34 for the vertical line, transposed for horizontal. Background uses both coordinates between 6 and 34 and outside 17–23. A switch in the summary is the first lesson with a stronger newly trained line, with 0 for no crossover in that block.

The 41 × 41 open sheet uses 80% updates and ±1% emitted light noise. We wait for all flames to die, then aggregate the remaining independent fuel updates by their binomial count and verify full recovery. Passive controls exponentially relax the mark at each elapsed step, including during activity, with positive writing at the threshold event. Their quiet tails are computed analytically. Fast passive loss and per-event loss match a 25% discount over one interval with one qualifying event. They need not give the same map because the timing of the loss differs.

[Original pilot](reversal_pilot.csv) · [Pilot variants](reversal_variants.csv) · [Light diagnostic](reversal_diag.csv) · [Confirmation](reversal_confirm.csv) · [Probe data](reversal_read.csv) · [Summary](reversal_summary.csv) · [Switch timing](reversal_switch.csv) · [Long sequence](reversal_long.csv) · [Interference](reversal_challenge.csv) · [Extra controls](reversal_controls.csv) · [Control reads](reversal_controls_read.csv) · [Traffic test](reversal_traffic.csv)
