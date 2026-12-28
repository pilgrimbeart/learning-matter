"""Simultaneous associations, reassignment and unrelated traffic."""

import sys
from pathlib import Path

import numpy as np

from experiment import blank, probe, response, simulate

# Probe axes are A B D C. Pair state 0 = unrelated, 1 = forward, 2 = reversed.
pairs = [(0, 1), (3, 2)]


def events(seed, block, lag, noise, ab=0, cd=0, target=None):
    draws = np.random.default_rng([seed, 5, block]).uniform(0, 17920, (4, 64))
    perturb = np.random.default_rng([seed, 6, block])
    times = draws.copy()
    times[[1, 2]] += lag
    for (x, y), mode in zip(pairs, (ab, cd)):
        if mode:
            times[y] = times[x] + lag
    if target is not None:
        times[target] = times[0] + lag
    times += 2 + noise * perturb.uniform(-1, 1, (4, 64))
    amp = 1 + noise * perturb.uniform(-0.05, 0.05, (4, 64))
    sites = np.arange(4)
    for (x, y), mode in zip(pairs, (ab, cd)):
        if mode == 2:
            sites[x], sites[y] = y, x
    return [
        (times[i, j], 24 * sites[i], amp[i, j]) for i in range(4) for j in range(64)
    ]


def endpoints(pair, mode):
    x, y = pairs[pair]
    return (x, y) if mode == 1 else (y, x)


def metrics(r, x, y, base):
    # The other neighbour of x is two contacts away from y.
    return r[..., x, y, None] - np.stack(
        [
            np.broadcast_to(base[x, y], r.shape[:-2]),
            r[..., x, (y + 2) % 4],
            r[..., (x + 2) % 4, y],
            r[..., y, x],
        ],
        -1,
    )


def trial(seed, lag, noise, loss=0, blocks=64):
    def train(events, m=blank):
        return simulate(events, m, loss=loss)

    def read(m):
        return response(probe(m, loss=loss))

    joint = np.empty((3, 3, 4, 4))
    erased = np.zeros((3, 3, 2, 4, 4))
    memories = np.empty((3, 3, 96, 2))
    for a, b in np.ndindex(3, 3):
        m, _, _ = train(events(seed, 0, lag, noise, a, b))
        memories[a, b] = m
        joint[a, b] = read(m)
        if a and b:
            for pair, mode in enumerate((a, b)):
                x, y = endpoints(pair, mode)
                sign = 1 if (y - x) % 4 == 1 else -1
                centre = round(6 + 0.75 * lag)
                cut = m.copy()
                cut[(24 * x + sign * np.arange(centre - 1, centre + 2)) % 96] = 0
                erased[a, b, pair] = read(cut)
    initial = memories[1, 0]
    switch = np.array(
        [
            read(train(events(seed, 1, lag, noise, target=target), initial)[0])
            for target in (None, 1, 2, 3)
        ]
    )
    # Keep the first failure block. Do not treat nonquiet trials as zero response.
    traffic = np.full((5, 4), np.nan)
    m = initial
    fail = 0
    for block in range(blocks + 1):
        if block:
            try:
                m, _, _ = train(events(seed, block, lag, noise), m)
            except TimeoutError:
                fail = block
                break
        if block in (0, 1, 4, 16, 64):
            r = read(m)
            traffic[(0, 1, 4, 16, 64).index(block)] = [
                m.mean(),
                r[0, 1] - r[1, 0],
                r[0, 1] - r[0, 3],
                r[0, 2],
            ]
            if block == 1:
                np.testing.assert_array_equal(r, switch[0])
    return joint, erased, memories, switch, traffic, fail


def analysis(joint, erased, memories, switch, traffic, fail, loss=0):
    base = response(probe(blank, loss=loss))
    rows = []
    for p in (0, 1):
        for own in (1, 2):
            x, y = endpoints(p, own)
            for other in (1, 2):
                a, b = (own, other) if p == 0 else (other, own)
                raw = metrics(joint[:, a, b], x, y, base)
                alone = metrics(joint[:, a if not p else 0, b if p else 0], x, y, base)
                unrelated = metrics(
                    joint[:, a if p else 0, b if not p else 0], x, y, base
                )
                cut = metrics(erased[:, a, b, 1 - p], x, y, base)
                rows.append(
                    np.column_stack(
                        [
                            raw,
                            raw - unrelated,
                            raw[:, 3] - 0.8 * alone[:, 3],
                            1.2 * alone[:, 3] - raw[:, 3],
                            cut[:, 3],
                            alone[:, 3],
                        ]
                    )
                )
    scores = np.stack(rows, 1)
    n = len(scores)
    counts = np.random.default_rng(900).multinomial(n, np.full(n, 1 / n), 50000)
    lower = np.quantile(
        counts @ scores.reshape(n, -1) / n, 0.05 / (8 * 10 * 3), axis=0
    ).reshape(8, -1)
    print(
        "joint means min/max",
        scores.mean(0).min(0),
        scores.mean(0).max(0),
        "lower min",
        lower.min(0),
    )
    for target in (1, 3, 2):
        r = switch[:, target]
        delta = np.column_stack(
            [
                r[:, 0, target] - switch[:, 0, 0, target],
                r[:, 0, target] - r[:, target, 0],
                r[:, 0, 1] - r[:, 1, 0],
                r[:, 0, target] - r[:, 0, 1],
                r[:, 0, target],
            ]
        )
        print("target", target, delta.mean(0), "wins", sum(delta[:, 3] > 0))
    print(
        "traffic",
        np.isfinite(traffic[:, :, 0]).sum(0),
        "fail",
        np.unique(fail, return_counts=True),
    )
    for stage in traffic.transpose(1, 0, 2):
        if np.isfinite(stage[:, 0]).any():
            print(np.nanmean(stage, axis=0))
    return scores, lower


def batch(name, seeds, lag=12, noise=False, loss=0, extended=128):
    data = list(
        zip(
            *(
                trial(s, lag, noise, loss, 64 if i < extended else 4)
                for i, s in enumerate(seeds)
            )
        )
    )
    arrays = list(map(np.asarray, data))
    print(name, flush=True)
    scores, lower = analysis(*arrays, loss=loss)
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/capacity" + name,
        seeds=seeds,
        scores=scores,
        lower=lower,
        **dict(
            zip(("joint", "erased", "memories", "switch", "traffic", "fail"), arrays)
        ),
    )


if __name__ == "__main__":
    np.set_printoptions(precision=6)
    if "explore" in sys.argv:
        batch("screen", range(32))
        batch("noise", range(32), noise=True)
        batch("lag", range(32), 18)
    if "confirm" in sys.argv:
        batch("fresh", range(5000, 5128))
