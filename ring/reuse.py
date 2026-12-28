"""Test whether a ring remains trainable after unrelated traffic."""

import numpy as np

from capacity import blank, events, metrics, probe, response, simulate

LOSS = 1 / 64


def train(m, seed, block, noise, ab=0, target=None):
    return simulate(events(seed, block, 12, noise, ab=ab, target=target), m, loss=LOSS)[
        0
    ]


def read(m):
    return response(probe(m, loss=LOSS))


def trial(seed, noise):
    initial = train(blank, seed, 0, noise, 1)
    m = initial
    for block in range(1, 65):
        m = train(m, seed, block, noise)
    new = read(train(m, seed, 65, noise, 1))
    independent = read(train(m, seed, 65, noise))
    clean = read(train(blank, seed, 65, noise, 1))
    base = read(blank)
    _, dest, source, direction = metrics(new, 0, 1, base)
    unpaired = independent[0, 1] - independent[1, 0]
    single = clean[0, 1] - clean[1, 0]
    margins = [
        direction,
        direction - unpaired,
        direction - 0.8 * single,
        1.2 * single - direction,
        dest,
        source,
    ]
    reach = []
    for target in (2, None):
        state = train(initial, seed, 1, noise, target=target)
        reach.append(
            [
                response(simulate([(0, 0, a)], state, True, loss=LOSS)[1])[2]
                for a in (1, 1.25, 1.5, 2)
            ]
        )
    return margins, reach


if __name__ == "__main__":
    for start, noise in [(7000, False), (8000, False), (8000, True)]:
        scores, reach = map(
            np.array, zip(*(trial(i, noise) for i in range(start, start + 32)))
        )
        counts = np.random.default_rng(900).multinomial(32, np.full(32, 1 / 32), 50000)
        bounds = np.quantile(counts @ scores / 32, 0.05 / 6, axis=0)
        print(
            start,
            noise,
            scores.mean(0),
            bounds,
            reach.mean(0),
            (reach[:, 0] > 0).sum(0),
            flush=True,
        )
        np.savez_compressed(
            f"results/reuse{start}_{noise}", scores=scores, reach=reach, bounds=bounds
        )
