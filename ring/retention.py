"""Diagnose loss of quiescence and response along overlapping paths."""

import numpy as np

from capacity import events, probe, response, simulate


def lap_stats(m):
    # Frozen, unit slow probe from A. No other wave is injected.
    gains = 0.96 + 0.04 * m
    ranges = []
    for d in (0, 1):
        a = 1.0
        for n in range(10000):
            a *= gains[(n if not d else -n) % 96, d]
            if a < 0.2:
                break
        ranges.append(n)
    return gains.prod(0).max(), max(ranges)


def retention(name):
    data = np.load("results/capacity" + name + ".npz")
    first = []
    late = []
    for seed, initial, fail in zip(
        data["seeds"], data["memories"][:, 1, 0], data["fail"]
    ):
        m = initial
        for block in range(1, 65):
            try:
                m, _, tail = simulate(events(seed, block, 12, False), m, wait=8000)
            except TimeoutError:
                late.append((seed, block, 0, 0))
                break
            if block == fail:
                assert tail >= 499
                first.append([tail, *lap_stats(m), m.mean()])
                if name == "fresh":
                    break
            if block in (16, 32, 64):
                r = response(probe(m))
                late.append((seed, block, m.mean(), r[0, 1] - r[1, 0]))
    print(
        name,
        "first failure tail, lap gain, range, mean m",
        len(first),
        np.percentile(first, [0, 50, 100], axis=0),
        flush=True,
    )
    late = np.array(late)
    if late.size:
        print("8 s timeouts", np.unique(late[late[:, 2] == 0, 1], return_counts=True))
        for block in (16, 32, 64):
            rows = late[(late[:, 1] == block) & (late[:, 2] > 0)]
            if len(rows):
                print(block, len(rows), rows[:, 2:].mean(0))
    np.savez_compressed("results/retention" + name, first=first, late=late)


def switch():
    data = np.load("results/capacityfresh.npz")
    r = data["switch"]
    rows = []
    for target in (3, 2):
        a = r[:, target]
        rows.extend(
            [
                a[:, 0, target] - r[:, 0, 0, target],
                a[:, 0, target] - a[:, target, 0],
                a[:, 0, 1] - a[:, 1, 0],
                a[:, 0, target] - a[:, 0, 1],
            ]
        )
    n = len(r)
    counts = np.random.default_rng(900).multinomial(n, np.full(n, 1 / n), 50000)
    print(
        "switch bounds",
        np.quantile(counts @ np.array(rows).T / n, [0.025 / 8, 1 - 0.025 / 8], axis=0),
    )
    drops = []
    for seed, m in zip(data["seeds"], data["memories"][:, 1, 0]):
        control = simulate(events(seed, 1, 12, False), m)[0]
        paired = simulate(events(seed, 1, 12, False, target=2), m)[0]
        full = response(probe(paired))
        changes = []
        for centre in (21, 8):
            ix = np.arange(centre - 1, centre + 2)
            ix = np.r_[ix, -ix]
            copy = paired.copy()
            copy[ix] = control[ix]
            changes.append((full - response(probe(copy)))[0, 1:3])
        drops.append(changes)
    print("B,D response lost", np.mean(drops, axis=0))
    np.savez_compressed("results/switch", drops=drops, contrasts=rows)


if __name__ == "__main__":
    switch()
    retention("screen")
    retention("fresh")
