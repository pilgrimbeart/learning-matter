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

This worked on 128 fresh schedules with shared episode boundaries. The rule keeps memory indefinitely in silence. Whether the effect survives continuous stimulation remains open. See the [experiment and results](NOTEBOOK.md#2026-12-26--results-and-reproduction).
