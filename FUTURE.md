# Future work

[Study index](README.md#studies) · [Lessons so far](LESSONS.md) · [Open questions](QUESTIONS.md) · [Original research plan](PLAN.md)

The goal is for experience to change what the material does on its own. The first three experiments below are proposed in order. The rest are independent lines of enquiry. Numbers marked Q refer to the [sheet questions](QUESTIONS.md).

## Next experiment — can the early wave stop the late one?

[Study 23](sheet/COMMON.md) found a 256 ms mean lead along a single learned line. At 1.25 seconds only the intended pair of observation points was lit in all eight newly trained sheets. Every point eventually lit. After contradictory training the mean lead was only 56 ms. Can the material itself use either interval? (Q2, Q18)

**Prediction.** On a fully recovered, open sheet the slower front will usually get through. The faster front must reach some of the same cells first for local exhaustion to matter. Simply scoring the first arrival would repeat Study 23.

1. Reproduce the central tap with learning enabled. Record flame, fuel, incident light and the persistent threshold q together. Follow the whole front until extinction. Distinguish a cell burning without emitting from a cell that never ignites.
2. Train two nearby collision lines at different angles and separations so that waves from one cue can meet again. Vary only the training contacts and timing. Leave the sheet intact. Supply no barrier, output gate, second cue or timed reset.
3. Before testing fresh sheets, specify equal-distance output regions and a downstream region beyond each. Require the favoured route to propagate beyond its output while the other fails throughout the event. Count late arrivals and runs in which neither route fires. Check whether a front goes around the observation points.
4. Reverse the training and test whether the surviving route reverses. Compare a blank sheet, q reset after training, equal taps given separately, and a transposed q map under matched noise. Repeat after full fuel recovery and with shifted cues.
5. If a route fails, replay the same run while restoring fuel only where the leading wave depleted it. Use a matched restoration away from that path. These interventions diagnose the cause and are excluded from the success test.

**Decision.** If the two paths never share recovering cells, record that failure. Try the [two learned regions](NOTEBOOK.md#one-input-two-learned-regions) with a single input and measure whether the collision position changes a subsequent local ignition. Keep a timing advantage, a missed flash and a blocked wave as separate outcomes.

## Then test memory under use

**Can ordinary reads spare a memory that contradictory examples can replace?** (Q1, Q9, Q18) In [Study 22](sheet/SELECTIVE.md), passing waves weakened the old line almost as much as conflicting pairs did. Repeat reads along, across and away from the mark with learning on. Interleave silence, isolated waves and conflicting pairs with matched tap counts. Track both line strengths, arrival order and the number of examples needed to reverse and reverse back. Test the same cases after shifting a collision and bending a single wave around a slow disc. Compare the light available locally at the rising threshold. If histories coincide, identify where else the distinction is available before changing the rule.

## Then test whether one memory can write another

**Can a learned response teach an untouched region?** (Q8, Q17) Repeat [the parent erasure tests](sheet/OFFSPRING.md) and [successive generations](sheet/GENERATIONS.md) with stochastic updates held at a fixed physical rate as the integration step shrinks. Compare interior and boundary effects on a larger sheet. Then leave the original marks intact and vary the cue position. After full recovery, test a distant region with and without its newly written q changes on matched diagnostic copies. Look for an effect without a precisely placed cue or an experimental erasure during learning.

## Other experiments on the sheet

| Question | Proposed test and decisive observation |
| --- | --- |
| Can one cue replay a rhythm? Q7, Q12 | Revisit [sequence recall](sheet/REPLAY.md) with missing middle and final taps. Require distinct regenerated waves with the trained intervals. Compare against [independent pairs](sheet/COUNTERS.md) and a common start with separate delays. For [four-way recall](sheet/OVERNIGHT.md#changing-the-size), replace the size-dependent delay with a naturally returning wave and vary sheet size. |
| Can a relationship change a local event? Q2, Q11, Q13 | Distort the [four-contact arrangement](sheet/PAIRS.md), vary the relative arrival times at [two patches](NOTEBOOK.md#two-patches-can-turn-orientation-into-a-collision-position), and map the strongest effect. In [parity training](sheet/PARITY.md), omit a third wave to see which pair collisions it prevents. Seek a later local ignition that distinguishes histories with identical pair statistics. |
| Can the material detect a missing event? Q10, Q14 | Double back over a [moving source’s path](sheet/PROD.md). Let an ordinary front cross the gap. In the [silent strips](sheet/SHADOW.md) compare local fuel restoration with changes to sideways spread. For the [intact switch](sheet/QUIET.md), exchange q alone on matched fuel and flame states and repeat at finer steps. |
| Can a mark control a spiral? Q6, Q15, Q16 | Test whether a learned mark starts or stops a [free spiral](NOTEBOOK.md#a-free-rotating-spiral) without another strike. Track tip distance to the edge in [long runs](sheet/RHYTHM.md) and repeat [seed 2203](sheet/TURN.md) on larger sheets. Look for double ignition before omissions in independent spirals. After natural extinction probe [remote marks](sheet/PHASE.md) away from the old centre. |
| Can a front focus, turn or sustain a different speed? Q3, Q4 | Compare gradients, oblique boundaries, gaps and diffraction around wall ends, including 90° and 180° turns. Measure independent ignition beyond the gap. At fixed coupling and cell parameters vary launch shape, spacing and recovery. Measure speed over successive distances to separate a launch delay from a second stable speed. |
| Can two polarities share one channel? Q5 | First test whether excitation and recovery can each regenerate a distinguishable disturbance under the [current rules](sheet/medium.py). Only as a separate model, test signed light with equal and offset opposite inputs. Identify where sign survives regeneration and distinguish cancellation at a receiver from annihilation in transit. |

## Earlier ring experiments

The [ring plan](ring/PLAN.md) and [eight ring questions](ring/QUESTIONS.md) remain available for follow-up. Priorities are to vary the delay within a single lifetime, distinguish residual memory from faster relearning, and ask whether patch position alone sets response time. Further controls cover overlapping reversible associations, reverse bias at equal speed, distant probes without recirculation, diffusion, learned tolerance and smooth alternatives to the amplitude window.

## Recording results

Before each run, write down the prediction, controls and failure criteria. Show q alongside fast activity, label imposed geometry and keep observer measurements out of the rule. Repeat promising results with fresh histories, noise, timing offsets and finer steps. Link the resulting study from the [README](README.md), update [lessons](LESSONS.md) and retire answered [questions](QUESTIONS.md). The [original plan](PLAN.md) also proposes a **Computing with Fire** demonstration using the same local physics across several examples.
