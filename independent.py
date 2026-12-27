"""Remove just the overlapping association, retaining all other draws."""

from pathlib import Path

import numpy as np

from experiment import response, simulate
from listen import schedule
from selectivity import bounds


def trial(seed, model, noise):
    rule = {"model": model, "stride": 6}
    first = schedule(seed, 0, 12, noise, 6)
    independent = np.random.default_rng([seed, 11]).uniform(0, 17920, 64)
    src = np.random.default_rng([seed, 9, 0]).uniform(0, 17920, (7, 64))[2]
    control = first.copy()
    for i, delta in enumerate(independent - src, 192):
        t, x, a = first[i]
        assert x == 30
        control[i] = (t + delta, x, a)

    def read(m):
        def probe(x, y):
            return response(simulate([(0, x, 1)], m, True, **rule)[1])[y // 6]

        return [probe(6, 30) - probe(30, 6), probe(0, 24)]

    rows = []
    for block in (first, control):
        m = simulate(block, np.zeros((192, 2)), **rule)[0]
        row = [read(m)]
        for repeat in (False, True):
            for switch in (False, True):
                events = schedule(seed, 1, 12, noise, 6, switch)
                if repeat:
                    draws = np.random.default_rng([seed, 9, 1]).uniform(
                        0, 17920, (7, 64)
                    )
                    for i, delta in enumerate(draws[2] - draws[3], 192):
                        t, x, a = events[i]
                        events[i] = (t + delta, x, a)
                row.append(read(simulate(events, m, **rule)[0]))
        rows.append(row)
    return rows


if __name__ == "__main__":
    Path("results").mkdir(exist_ok=True)
    for model in ("polarity", "band_read"):
        for noise in (False, True):
            rows = np.array([trial(s, model, noise) for s in range(10600, 10728)])
            delta = rows[:, 0, :, 0] - rows[:, 1, :, 0]
            near, old = rows[:, 0].transpose(2, 0, 1)
            scores = np.column_stack(
                [
                    delta[:, 0],
                    delta[:, 2],
                    delta[:, 2] - 0.8 * delta[:, 1],
                    old[:, 1] - old[:, 2],
                    near[:, 4] - 0.8 * near[:, 3],
                    old[:, 3] - old[:, 4],
                ]
            )
            lower = bounds(scores)
            print(model, noise, delta.mean(0), near.mean(0), lower, flush=True)
            np.savez_compressed(
                f"results/independent_{model}_{noise}",
                rows=rows,
                scores=scores,
                lower=lower,
            )
