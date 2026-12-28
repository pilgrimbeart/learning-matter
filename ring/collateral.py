"""Can an erasing signal damage a different memory that lies along its route?"""

from pathlib import Path

import numpy as np

from experiment import response, simulate
from selectivity import bounds

sites = (0, 24, 6, 30, 96, 120, 168)


def pulses(seed, block, lag, noise, switch=False):
    t = np.random.default_rng([seed, 9, block]).uniform(0, 17920, (7, 64))
    if block == 0:
        t[1:6:2] = t[0:6:2]
    if switch:
        t[6] = t[0]
    t[[1, 3, 5, 6]] += lag
    rng = np.random.default_rng([seed, 10, block])
    t += 2 + noise * rng.uniform(-1, 1, t.shape)
    amp = 1 + noise * rng.uniform(-0.05, 0.05, t.shape)
    return [(t[i, j], x, amp[i, j]) for i, x in enumerate(sites) for j in range(64)]


def trial(seed, lag, noise):
    rule = {"model": "polarity", "stride": 6}
    initial = simulate(pulses(seed, 0, lag, noise), np.zeros((192, 2)), **rule)[0]
    states = [initial] + [
        simulate(pulses(seed, 1, lag, noise, s), initial, **rule)[0]
        for s in (False, True)
    ]
    rows = []
    for m in states:

        def read(x, y, m=m):
            return response(simulate([(0, x, 1)], m, True, **rule)[1])[y // 6]

        rows.append(
            [
                [
                    m[x + round(6 + 0.75 * lag) + np.arange(-1, 2), 0].mean(),
                    read(x, y) - read(y, x),
                ]
                for x, y in zip(sites[:6:2], sites[1:6:2])
            ]
        )
    return rows


def batch(seeds, label, lag=12, noise=False):
    rows = np.array([trial(s, lag, noise) for s in seeds])
    drop = rows[:, 1] - rows[:, 2]
    tests = np.column_stack(
        [drop[:, :2].reshape(len(seeds), 4), rows[:, 2, 2] - 0.8 * rows[:, 1, 2]]
    )
    lower = bounds(tests)
    print(label, rows.mean(0).round(4), lower.round(5), flush=True)
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/collateral" + label, seeds=seeds, rows=rows, lower=lower
    )


if __name__ == "__main__":
    batch(range(32), "screen")
    batch(range(9800, 9928), "fresh")
    batch(range(32), "noise", noise=True)
    batch(range(32), "lag", lag=18)
