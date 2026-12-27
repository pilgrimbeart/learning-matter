"""Remove directional storage, a speed difference or a channel, one at a time."""

from pathlib import Path

import numpy as np

from experiment import blank, margins, probe, response, simulate
from followup import continuous
from selectivity import series


def batch(model, seeds, name, lag=12, noise=""):
    base = response(probe(blank, model=model))
    memories = []
    trials = []
    for seed in seeds:
        states = [
            simulate(events, model=model)[0] for events in continuous(seed, lag, noise)
        ]
        memories.append(states)
        trials.append([probe(m, model=model) for m in states])
    traces = np.array(trials)
    if model in ("signed", "polarity"):
        assert not np.any(np.prod(memories, axis=-1))
    r = response(traces)
    rows = []
    for arm in (0, 2):
        paired, unrelated = [
            margins(r[:, j], np.broadcast_to(base, r[:, j].shape), arm)
            for j in (arm, arm + 1)
        ]
        rows.extend([paired, paired - unrelated])
    s = np.column_stack(rows)
    n = len(seeds)
    counts = np.random.default_rng(900).multinomial(n, np.full(n, 1 / n), 50000)
    lower = np.quantile(counts @ s / n, 0.05 / 48, axis=0)
    curve = np.array(
        [
            (traces[:, 2 * d, d, :, 1 - d] - traces[:, 2 * d + 1, d, :, 1 - d]).mean(0)
            for d in (0, 1)
        ]
    )
    print(
        model,
        name,
        "min",
        lower.min(),
        "direction",
        s[:, [3, 11]].mean(0),
        "peak ms",
        curve.argmax(1) / 3,
        "gains at 8,24 ms",
        curve[:, [24, 72]],
        flush=True,
    )
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/simple" + model + name,
        seeds=seeds,
        traces=traces,
        memory=memories,
        scores=s,
        lower=lower,
    )


if __name__ == "__main__":
    for model in ("signed", "equal", "single", "original"):
        batch(model, range(32), "screen")
        batch(model, range(32), "noise", noise="at")
        batch(model, range(9100, 9228), "fresh")
        if model in ("signed", "original"):
            for lag in (9, 18):
                batch(model, range(32), f"lag{lag}", lag)
    series("signed", model="signed")
