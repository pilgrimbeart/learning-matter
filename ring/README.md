# Learning Matter

**Can we invent a material whose natural property is to learn temporal relationships between events experienced at its surface?**

We seek the simplest local interactions between identical units that give rise to this collective property, and an explanation of why it arises.

## The first experiment

Imagine four points on the surface of a material. We call them A, B, C and D. The material never sees those labels.

We stimulate all four points at irregular times. A pulse at A is often followed a little later by a pulse at B. The other points receive just as much stimulation, but their timing is unrelated.

After a quiet interval, we stimulate A alone. **Does B respond, even though the expected pulse never comes?**

A wave that always spreads everywhere would pass that test. So would a permanent route from A to B. To show that the material learned *which event predicts which*, we need more evidence.

- **Learning** — Does the response grow with experience, compared with the same pulses shuffled in time to break the pairing?
- **Selectivity** — Does A elicit more activity at B than at an equally distant, unpaired point? Does an unrelated stimulus elicit less activity at B?
- **Direction** — Does training A before B favour the forward response over the reverse? Does reversing the training order reverse the preference?
- **Retention** — Does the effect survive a pause long enough for ordinary activity from training to die away?

The first milestone is a learned, directional association. Whether B also responds at the expected *time* is a further question.

## What would make the result interesting?

We want to explain how the experience changes the material, where the association persists and how it influences later activity. If we think a particular structure carries the memory, we should be able to predict what disturbing it will do.

Simplicity counts inside each unit as well as between units. We will account for every state variable, adjustable parameter and interaction we supply. The geometry, signals and local dynamics are open questions. The contacts let us stimulate and observe the material. They do no learning for it.

If one association works, keep the rules fixed. Can the material learn C before D independently? Can it adapt when A starts predicting D instead of B? Can more of the same material remember more relationships?

## Earlier projects

- [Neuron 2025](https://github.com/pilgrimbeart/neuron2025) posed the [original question](https://github.com/pilgrimbeart/neuron2025/blob/main/BRIEF.md) about simple local rules giving rise to useful, understandable computation and learning.
- [nca-learn](https://github.com/pilgrimbeart/nca-learn) showed that identical cells could organise into a brain that learned which colour meant food. Even anonymous pulses sufficed for communication, while the machinery inside each cell remained substantial.
- [simple-learner](https://github.com/pilgrimbeart/simple-learner) explored how small circuits could recruit more computing power during life. Deciding what to grow and when remained an open problem.

Learning Matter isolates one part of that larger ambition. Can the experience of two events occurring in sequence change how a material responds to the first?

See the [notebook](NOTEBOOK.md) for the current state and [open questions](QUESTIONS.md) for what to investigate next.

## First result

In a simulated ring, each pulse sends fast and slow waves both ways. Where a slow wave meets a fast wave coming back, the material lets future slow waves through more easily in the slow wave’s direction. With A followed by B after 12 ms, that meeting left a small patch between them. Erasing just three sites there removed most of the learned preference. Reversing the training reversed the preference.

This worked on 128 fresh schedules with shared episode boundaries. The rule keeps memory indefinitely in silence. A follow-up on 128 fresh schedules also worked when pulses arrived without episode boundaries and travel times varied across links. Small independent timing errors actually strengthened the preference after repeated training. They spread the meetings across more sites, so nearby sites could keep learning as the centre filled up. See the [experiment and results](NOTEBOOK.md#2026-12-26--results-and-reproduction).

## Watch the experiment

Download [viewer.html](viewer.html) and open it in a browser. It works offline. The single pair plays at 1/200 speed. Pause near 15 ms to see where the waves meet. Choose **64 episodes** for real-time training, then try **Pulse A**. Toggle the three-site reset to see how much of the direction score survives. Reverse the order or choose shuffled training for comparison.

The viewer simulates one schedule (seed 1000). The live score probes quiet copies of memory so you can test what has changed without interrupting the simulated material.

## Can it change its mind?

The same ring learned two pairs at once. But when A started predicting C instead of B, it kept responding strongly to B. Eventually unrelated pulses made waves circulate long enough to spoil the quiet test.

We tried one extra local effect. A passing slow wave weakens existing memory, while meeting an opposing fast wave still reinforces it. On 128 fresh schedules this version favoured C over B after the switch every time. The original did so 68 times. The tradeoff is that unrelated activity also wears away useful memories. The new version could learn again after prolonged stimulation, but a normal pulse could no longer reach D on the far side.

In the [viewer](viewer.html), compare **Switch · original** and **Switch · forgetting**. Choose **Jump to switch** to see the preference after learning A before B. Press **Play** to watch A begin predicting C, or **Finish** to see the final preference. Both modes use the same trial. A positive score means C responds more than B.

Two simpler alternatives taught us something different. Sensitivity alone let the ring read a pattern we imposed, but training made almost every site equally sensitive. Diffusion learned a preferred direction, but less activity reached the destination than before training. The [notebook](NOTEBOOK.md) records the measurements and controls.

## Can it forget selectively?

A further experiment reduced the two memory values at each site to **one signed number**. Its sign tells us which direction has the advantage. The material still needs two wave speeds in the versions tested.

We then let an established meeting turn the fast wave into an erasing signal. It travels back through the source and weakens older writing along its path. In 128 fresh trials, unrelated activity left about 95% of the original directional preference on average. Changing the pairing left about 4% while a distant association survived.

There is a catch. An unrelated memory nearby can also be erased. The signal follows a path and has no information about who wrote the memories it encounters. Try **Switch · selective** in the [viewer](viewer.html) to compare all three rules on the same schedule. A diamond marks the erasing signal.

Larger rings supported more associations when the paths favoured the same direction. Overlapping paths interfered when their directions differed. Changing the training delay changed where memory formed, but the learned response still arrived at the slow wave's travel time.

## Protecting neighbouring memories

We found two separate reasons why changing one association can damage another. An erasing signal can reach both memory patches. Even when the second patch survives, its probe can lose the boost it used to get from the first patch.

Waves weaken as they travel. In one experiment we used their strength to decide when to erase a memory and when to apply it. With the sources six sites apart and a 12 ms delay, the neighbour kept about 97% of its response compared with the same amount of unrelated activity. The sites needed no extra memory. We chose the strength ranges for this experiment, and they failed at a 16 ms delay.

The [notebook](NOTEBOOK.md#2026-12-27--overlapping-memories-results) explains the controls and how to generate an interactive comparison of the two sites.

## Learning which waves to recognise

A site now remembers two things. How strongly does it favour one direction? How strong was the slow wave when that preference grew? Keeping those memories separate lets unrelated traffic weaken a preference without making the site forget which waves to recognise.

With this change, the same local rule passed the switching and neighbour-protection tests at both 12 and 16 ms. Training moved the centre of the accepted range. We still supplied the tolerance of ±12%. Two attempts to learn that width also weakened the neighbouring response. Moving the neighbour to the opposite side of the source caused interference again.

The [latest notebook entry](NOTEBOOK.md#2026-12-27--learned-window-results) gives the results and instructions for generating the interactive comparison.

## Where next?

[The research plan](PLAN.md) starts with one ring living through a changing relationship. If A begins predicting B later and later, does the old memory move or does a second one form? The next test asks whether the ring can use that memory to respond when B is due.
