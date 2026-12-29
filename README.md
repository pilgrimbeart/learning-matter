# Learning Matter

**Can waves create structures which manipulate waves?**

We want to know whether activity in a material can change how it responds next time. We start with a sheet of identical excitable cells. Each has fuel, a flame and a threshold q that sets how brightly the flame shines on its neighbours. The first experiments set q by hand. Later ones let local illumination change it.

[Play with the sheet](sheet/README.md) · [Research plan](PLAN.md) · [Lab notebook](NOTEBOOK.md) · [Lessons](LESSONS.md) · [Open questions](QUESTIONS.md)
[Balanced lessons · What changes when the centre stays quiet?](sheet/BALANCE.md)

[Counterexamples · Can isolated pairs explain apparent sequence recall?](sheet/COUNTERS.md)

[Can the sheet finish a pattern after just one tap?](sheet/REPLAY.md)

[Field notes · How two inputs change travel between two other places](sheet/PAIRS.md)

[Field notes · What happens when a moving finger misses one tap?](sheet/PROD.md)


## New study · Can a wave read a memory from a distance?

Give the north and south edges four strikes each. Change only the timing. After recovery, give every sheet the same three test inputs. Different histories produce **four different responses** at the right edge. All 20 fresh sheets gave the expected response on the first read and kept it for two more. They share five matched random seeds. The test geometry and timing were supplied.

![Four histories and one common test](sheet/confirm.gif)

The first wave crosses the learned structure. Its arrival time determines how much fuel is available when the next input reaches the far edge. Swapping the fuel in a single cell reversed a two-site test.

[Read the illustrated study](sheet/OVERNIGHT.md) · [Timing as a switch](sheet/OVERNIGHT.md#timing-as-a-switch) · [One wave writes between two memories](sheet/OVERNIGHT.md#when-one-wave-writes-between-two-memories) · [Random rain](sheet/OVERNIGHT.md#random-rain)

## 1. Can a structure change a wave?

Strike a vertical line once. On the right we painted a slower disc by raising q from 0.30 to 0.38. The sides of the front overtake the middle. At the probe five cells beyond the disc the centre arrives **0.73–0.78 s later** than in the uniform sheet. A probe 30 rows off centre sees no delay. This demonstrates steering by an imposed structure. We have yet to test focusing.

![Matched waves crossing a uniform sheet and an imposed slow disc](sheet/disc.gif)

## 2. Can a cell tell that waves met?

On the left one front crosses the sheet. On the right two fronts meet and die out. Each probe cell away from the collision fires once. Neither peak flame nor peak incoming light gives an obvious signal at the meeting line.

![One front traverses the sheet while opposing fronts die at the middle](sheet/both.gif)

Now look at **incoming light at the instant each cell’s own flame rises through q**. At the centre, the median paired ratio is 1.62–1.68 times the stronger of the two single-front controls. The cell’s own rising flame supplies a local moment to sample. No global clock is needed.

![Observer map of local readings, with a bright vertical line where the two waves meet](sheet/sample.gif)

The observer freezes each reading to make that line visible. The material itself retains no such map. The next question is whether a curved front or another ordinary stimulus can produce the same reading.

## 3. Can the source select the speed?

Tripling the initial flame gave the wave about a quarter of a second’s head start. The lead barely grew. Mean speed over the final 24 cells was 12.31 versus 12.34 cells/s. The sheet largely determines speed under these conditions. Other pulse shapes and recovery states remain open questions.

![Two launches in the same medium maintain a small separation](sheet/launch.gif)

The four movies above show seed 11 at a 5 ms numerical step. See [methods and reproduction](sheet/README.md) and [measurements across seeds](NOTEBOOK.md).

## 4. Can a collision write a lens?

[Pairing two points](NOTEBOOK.md#the-first-mark-and-the-first-probe) changes the speed of the next wave. The effect extends well beyond the point that helped create it.

![Writing a slow or fast region with four pairs](sheet/write.gif)

![An A-only pulse with and without the mark](sheet/read.gif)

Four more waves from A alone strengthened the fast mark by 46% on average. A wave from an unfamiliar direction could also reinforce it. The last movie estimates the change with writing disabled.

![Further writing by A alone](sheet/reinforce.gif)

![Potential writing from three directions](sheet/directions.gif)

## 5. Does the preference turn with the pair?

The [angular sweep](NOTEBOOK.md#the-axis-turns-with-the-training-pair) found 4.7 times as much potential reinforcement along the training axis as across it. Each scene shows a separately trained sheet. The dashed line shows the imposed training axis. The lobes show the response to 16 independent probes.

![Eight training axes with west probe and angular response](sheet/compass.gif)

## 6. Can orientation change where two waves meet?

A [local contact](NOTEBOOK.md#a-local-contact-launches-a-pulse) can launch a new wave in a resting sheet. Nine contacts fire for either orientation. Their timing differs.

![One and nine contacts between source and receiver](sheet/relay.gif)

Connect two differently trained sources to opposite ends of one receiver. The earlier wave travels further. The [meeting point](NOTEBOOK.md#two-patches-can-turn-orientation-into-a-collision-position) switches sides with the input axis in all 16 fresh probes. The bottom row duplicates the same source at both contacts.

![Two sources and a duplicate control](sheet/race.gif)

## 7. One continuous sheet

A [single probe](NOTEBOOK.md#one-input-two-learned-regions) reaches two learned regions in different orders depending on its origin. Other marks also form during training. We still need a local way to compare these arrivals.

![Trained and reset copies with two alternative probes](sheet/continuous.gif)

## 8. Turning a wave

A front [spreads around an edge](NOTEBOOK.md#how-far-can-a-front-turn) and doubles back into the shadow.

![Closed and open divider](sheet/edge.gif)

A second strike in a recovering sheet can start a [free spiral](NOTEBOOK.md#a-free-rotating-spiral). The first two rotate in opposite directions and persist through 80 seconds. The late strike dies out.

![Two spiral directions and a late strike](sheet/spiral.gif)

## 9. Can experience decide whether a pulse travels?

At a 5.6 s gap, the second pulse travelled across the trained sheet and died at the source in the reset sheet. [Keeping the learned change in one cell](NOTEBOOK.md#a-learned-change-in-one-cell-can-admit-a-second-pulse) was enough at the chosen launch point.

![Paired, separate and centre-cell controls](sheet/live.gif)

An earlier strip also [shifted where a later pair wrote its mark](NOTEBOOK.md#one-mark-displaces-the-next) by three cells. The sweep includes [masking](NOTEBOOK.md#masking-without-erasure) and [failed barriers and spirals](NOTEBOOK.md#painted-and-learned-limits).

![One learned strip displaces another mark](sheet/compose.gif)

## Earlier work

The [one-dimensional ring](ring/README.md) explored how two events leave a directional memory where fast and slow waves meet. Its original code, viewer, notebooks and plan are together under [ring/](ring/). Run its commands from that directory. The sheet builds on the [propagation study in neuron2025](https://github.com/pilgrimbeart/neuron2025/tree/cc562f141bf6406542f180f9b9ce621aad473a73/experiments/propagation).
