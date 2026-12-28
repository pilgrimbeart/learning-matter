# Working on Learning Matter

Read [the brief](README.md), then [the current state](NOTEBOOK.md) and [open questions](QUESTIONS.md). This is an independent investigation. Earlier projects are references. Their implementations and substrate choices are optional.

- Work on main. When reporting a significant new finding (including an informative negative result), prepare a verified commit of the study, data, documentation and GIFs. Wait for the user’s next reply after reporting it. On that reply, automatically start pushing the reported work to main in the background while continuing the task. No separate “Push” is needed. Apply any corrections first and honour requests to hold or skip publication. Silence is never a trigger. Keep unreported work separate. Verify the remote result and report any failure or conflict. Never force-push.
- Keep the goal and explanations for newcomers in the README. Keep the current state, dated methods, findings and dead ends in the notebook. Park new questions in QUESTIONS.md and remove them when answered.
- Distinguish the local dynamics from the experimenter's apparatus. Record what the designer supplied and what arose through experience. Keep global measurements out of the local rule.
- Before a run, write down the prediction and controls. Record how to reproduce it, including units, parameters and seeds. Compare on matched trials, then check fresh seeds, noise and sensitivity to timing. Investigate unexpected behaviour before changing the rule.
- Make visualisations readable without colour. Pair colour with labels, shapes or line styles and use a colour-blind-friendly palette.
- Run one long job at a time on the shared laptop. Stop processes only by explicit PID.

## Documenting dynamics

- Every new experiment on dynamics includes a short looping animated GIF made from simulation frames, linked inline beside the result. Label the quantity, time, conditions and any imposed geometry. Pair the control and treatment at the same time and scale when comparing them.
- Give the reproduction command, seed and quantitative result alongside the GIF. Show failures when informative. Keep GIFs compact and review representative frames. Separate imposed features from emergent ones.
- Keep the original one-dimensional work under ring/. The active two-dimensional study is in sheet/. Read PLAN.md before extending it.
- Whenever presenting experimental results to Pilgrim, show the animated GIFs inline in the response as well as in the repository. A link alone is insufficient.
