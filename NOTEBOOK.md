# Lab notebook

## Where it stands

The two-speed ring passed the first directional association test on episodic schedules. The effect depends on a few interior sites. Continuous trains and variable link delays remain untested. See [open questions](QUESTIONS.md).

## 2026-12-26 — Starting point

We separated association from navigation, action and reward so that we can vary the evidence a material receives and probe what it retains. The four contacts are experimental labels. They imply no particular geometry or internal organisation.

## 2026-12-26 — First run, before simulation

Use [proposal 1 and its apparatus](INVENTIONS.md) unchanged except for numerical discretisation. Round continuous event times to the nearest 1/3 ms tick. Read m at tick start and integrate writing exactly for constant arrivals over that tick. Predict 39 successful transmissions, excess clockwise writing at 14–16 after one pair, and all eight positive margins per order by 64 episodes. Expect the interior reset to destroy direction and the contact reset to preserve it. Check fixed spread, doubled gain and additive and interacting echoes first. Treat the two waits and cleared state as a single family of 48 final means, with 50,000 percentile bootstrap draws (PCG64 seed 900). Use exploration first. Check amplitude and onset noise and lag sensitivity on exploration schedules. Preserve the confirmation set until the implementation passes diagnostics.

Exploration passed (minimum lower bound 0.02253 activity·ms). A training trace overflow crashed the initial batch. Disabled trace writes outside probes and reran from blank. Check rotation by 7 and reflection about site 0 on exploration seed 0. Expect exact memory equivariance. Compare erasing 14–16 with 7–9 measured from the earlier contact in either order. Keep the original confirmation test and parameters.

## 2026-12-26 — Results and reproduction

From the repository root with Python 3.12.3 on Linux, run

```sh
python3 -m venv .venv
.venv/bin/pip install numpy==2.5.5 ziglang==0.17.1
.venv/bin/python -m ziglang c++ -O3 -shared -fPIC ring.cpp -o ring.so
OPENBLAS_NUM_THREADS=1 .venv/bin/python experiment.py explore stress confirm
```

With no arguments the script runs diagnostic assertions only. The local rule lives in ring.cpp. Python supplies the apparatus, including sorting injections and adding a common 2 ms time offset to allow for jitter. The [original protocol](INVENTIONS.md) gives units, parameters and seeds. In stress runs only training pulses vary. PCG64 seeded with [schedule seed, 1] draws jitter then amplitude errors in A,B,D,C order before swapping A and B. Errors stay with episode slots when shuffling. The lag sweep shifts D along with B.

Fixed propagation failed growth. Uniform doubling failed selectivity. Silent subtraction cancelled a synthetic exponential echo (10 ms decay). Making that echo multiply the A to B trace passed raw margins until clearing. In the actual simulations queues emptied within 59 ms of the final pulse in confirmation. No local variable evolves in silence once queues empty. Thus both waits and clearing give exactly the same state and zero silent traces. We compute them once. Permanent retention in silence follows from the supplied rule.

One pulse travelled 39 links. At 12 ms the pair wrote excess clockwise memory of 0.0310, 0.0899 and 0.0308 at sites 14–16 compared with isolated pulses. No reverse excess appeared. At 16 ms the same values moved three sites. Rotation and reflection checks passed.

Confirmation means in activity·ms across 128 schedules follow. Each row gives the response in the trained direction minus the indicated comparator. The last columns subtract the same margin after shuffling.

| Comparator | A first | B first | A first less shuffle | B first less shuffle |
|---|---:|---:|---:|---:|
| Blank | .1584 | .1566 | .0386 | .0376 |
| Other destination | .0466 | .0435 | .0416 | .0392 |
| Other source | .0427 | .0394 | .0379 | .0370 |
| Reverse | .0993 | .0951 | .0887 | .0883 |

Smallest simultaneous lower bound was .03018. Blank adjacent response was 1.5047. The fixed A to B minus B to A contrast grew from zero to +.0331, +.0781, +.0993 after 8, 32, 64 episodes with A first and to −.0331, −.0773, −.0951 with B first.

| Memory erased after 64 | A first trained direction margin | B first trained direction margin |
|---|---:|---:|
| Within two sites of contacts | .0940 | .0905 |
| Outside those neighbourhoods | .0011 | .0006 |
| Within two sites of arc midpoints | .0673 | .0637 |
| Outside midpoint neighbourhoods | .0270 | .0265 |
| Sites 14–16 from earlier towards later | .0060 | .0026 |
| Sites 7–9 instead | .0998 | .0962 |

A slow probe loses less amplitude crossing the trained patch. The designer supplied directional storage and two speeds. Experience selected the location and direction. Contact changes alone failed to reproduce the effect.

On exploration seeds, amplitude noise, onset jitter and both together passed, with minimum bounds .02286, .04368 and .04393. Jitter increased direction, possibly by spreading writing across more sites before saturation. Only 9, 12, 15, 18 and 21 ms passed in the lag sweep. Below 8 ms both wave assignments can meet, while beyond 24 ms even the slow leading edge has passed the second contact. Stress bounds are descriptive across settings.

Individual trials are regenerated under results/*.npz. Axes start with seed, condition (paired, shuffled, reversed, reversed shuffled), stage (0, 8, 32, 64 then six resets in table order, or only 64 for stress). Memory adds site and direction (clockwise first), tail gives ms after pulse end, traces and silent add source, tick and destination in A,B,D,C contact order. Scores omit condition and append training order and eight margins (table rows raw then shuffle-adjusted). Lower stores flattened final bounds in that order.
