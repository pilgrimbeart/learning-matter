"""Matched second blocks, keeping C and D fixed during a change of prediction."""

from pathlib import Path

import numpy as np

from capacity import events, probe, response, simulate

arms = ("quiet", "unrelated", "repeat", "maintain", "chain", "switch", "reverse")
criteria = (
    "AB",
    "CD",
    "prefer C",
    "retain AB",
    "retain CD",
    "erase direction",
    "erase forward",
    "protect CD",
    "plain direction",
    "plain forward",
    "dormant CD",
    "CD patch",
)


def second(seed, name, lag, noise):
    ab = {"repeat": 1, "reverse": 2}.get(name, 0)
    cd = int(name in ("repeat", "maintain", "chain", "reverse"))
    rows = events(seed, 1, lag, noise, ab, cd)
    # Centre the time supports so A is drawn from the same interval in every arm.
    rows = [(t + lag if x in (48, 72) else t, x, a) for t, x, a in rows]
    if name in ("chain", "switch"):
        a, _, _, c = np.random.default_rng([seed, 5, 1]).uniform(0, 17920, (4, 64))
        for j in range(64):
            t, x, v = rows[j]
            rows[j] = (t - a[j] + c[j], x, v)
    return rows


def bounds(s):
    n = len(s)
    counts = np.random.default_rng(900).multinomial(n, np.full(n, 1 / n), 50000)
    return np.quantile(counts @ s / n, 0.05 / s.shape[1], axis=0)


def batch(label, seeds, lag=12, noise=False, **rule):
    memories = []
    traces = []
    for seed in seeds:
        m = simulate(events(seed, 0, lag, noise, 1, 1), **rule)[0]
        states = [m] + [
            simulate(second(seed, name, lag, noise), m, **rule)[0] for name in arms[1:]
        ]
        memories.append(states)
        traces.append([probe(state, **rule) for state in states])
    r = response(np.array(traces))
    ab = r[:, :, 0, 1] - r[:, :, 1, 0]
    cd = r[:, :, 3, 2] - r[:, :, 2, 3]
    pref = r[:, :, 0, 3] - r[:, :, 0, 1]
    patch = 72 - round(6 + 0.75 * lag) + np.arange(-1, 2)
    cd_memory = np.array(memories)[:, :, patch, 1].mean(-1)
    s = np.column_stack(
        [
            ab[:, 0],
            cd[:, 0],
            pref[:, 4],
            ab[:, 1] - 0.8 * ab[:, 0],
            cd[:, 1] - 0.8 * cd[:, 0],
            0.5 * ab[:, 3] - ab[:, 4],
            r[:, 3, 0, 1] - r[:, 4, 0, 1],
            cd[:, 4] - 0.8 * cd[:, 2],
            0.5 * ab[:, 1] - ab[:, 5],
            r[:, 1, 0, 1] - r[:, 5, 0, 1],
            cd[:, 5] - 0.8 * cd[:, 1],
            cd_memory[:, 4] - 0.8 * cd_memory[:, 3],
        ]
    )
    if rule.get("model") != "polarity":
        s = s[:, :8]
    lower = bounds(s)
    print(
        label,
        "AB CD preference forward reverse",
        np.stack([ab, cd, pref, r[:, :, 0, 1], r[:, :, 1, 0]], -1).mean(0).round(5),
        "lower",
        lower.round(5),
        flush=True,
    )
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/select" + label,
        seeds=seeds,
        arms=arms,
        memory=memories,
        traces=traces,
        scores=s,
        lower=lower,
    )


def series(label, **rule):
    batch(label, range(32), **rule)
    batch(label + "Noise", range(32), noise=True, **rule)
    batch(label + "Lag", range(32), lag=18, **rule)
    batch(label + "Fresh", range(9000, 9128), **rule)


if __name__ == "__main__":
    series("original")
    series("loss", loss=1 / 64)
