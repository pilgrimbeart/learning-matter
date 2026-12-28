# The excitable sheet

Run the commands below from this folder. Use Python 3.10+ and install the dependencies in a virtual environment.

```sh
python3 -m pip install -r requirements.txt
python3 play.py
```

Click on the left to strike the sheet. Drag on the right to paint the emission threshold q. Keys 1, 2 and 3 select fast, normal and slow. Space pauses. C restores fuel and clears flames, X clears the paint too. Press D then L for a slow disc in a wave’s path. Pause and press L and R before resuming to make two fronts meet. For matched comparisons use the scripts below, since the playground keeps drawing random numbers.

## One rule

Each cell has fuel and flame. A resting cell with at least 0.12 fuel ignites at flame 0.12 when incident light reaches 0.2. A flame below 0.06 goes out. Otherwise it relaxes towards the fuel level with a one-second time constant. Burning consumes three times the flame level per second, exhaustion puts the fire out and fuel refills at 0.144 per second up to one.

The cell shines a little before its flame reaches q. Light rises linearly from zero at q − 0.02 to 0.5 at q + 0.02. Each neighbour receives a Gaussian-weighted contribution. The kernel is normalised before removing self-light. Independent cell updates use 80% probability and advance by the step divided by 0.8. Each emitter adds independent uniform ±1% multiplicative noise. The same noisy signal reaches all its neighbours with spatial attenuation. See [medium.py](medium.py) and the [original propagation study](https://github.com/pilgrimbeart/neuron2025/tree/cc562f141bf6406542f180f9b9ce621aad473a73/experiments/propagation).

The experimenter sets q. A remembered change to q would be an extra state variable. All arrival times, peak values and recorded images belong to the observer.

## Repeat the experiments

```sh
python3 -m unittest -v
python3 study.py > repeat.csv
python3 launch.py > repeat-launch.csv
python3 render.py
python3 extra_movies.py
```

Compare with [measurements.csv](measurements.csv) and [launch.csv](launch.csv). The renderers regenerate the four GIFs in the [project overview](../README.md) with seed 11, step 5 ms, one frame per 80 simulated ms and a pause at the end. Use the same seed to pair sites across conditions. Script parameters, predictions and interpretation are in the [notebook](../NOTEBOOK.md).

## Writing and reading a possible lens

From this directory run these commands in order. Intermediate arrays go into results/lens/. Allow roughly 250 MB and several minutes. Only the emission threshold stores a persistent change. The scripts use the unmodified Sheet and apply the local learning rule on each rising crossing of the fixed reference 0.30. The two directions of change are tested in separate sheets. Seed 11 supplies the animations at 5 ms, sampled every 80 ms, with faster playback for repeated strikes. The arrival map accumulates differences after both waves arrive. Light maps and histories are observer data.

```sh
python3 lens.py
python3 lens_check.py
python3 lens_movie.py
python3 replay.py
python3 direction.py
python3 follow_movie.py
```

See the [predictions, matched controls and measurements](../NOTEBOOK.md). In lens.csv times are signed seconds relative to reset, light and peak are percentage changes, and xy entries name the centre of a 3 × 3 patch. Raw CSVs for replay and direction use changes in q units.
