"""Measure learning as ring size and path overlap increase."""

import sys
from pathlib import Path

import numpy as np

from experiment import probe, response, simulate
from selectivity import bounds


def trains(seed, pairs, lag, noise, paired, reverse):
    for x, y in pairs:
        segment, offset = divmod(x, 4)
        src, independent = np.random.default_rng([seed, 7, segment, offset]).uniform(
            0, 17920, (2, 64)
        )
        rng = np.random.default_rng([seed, 8, segment, offset])
        t = (
            np.array([src, (src if paired else independent) + lag])
            + 2
            + noise * rng.uniform(-1, 1, (2, 64))
        )
        amp = 1 + noise * rng.uniform(-0.05, 0.05, (2, 64))
        for i, site in enumerate((y, x) if reverse else (x, y)):
            for j in range(64):
                yield t[i, j], 12 * site, amp[i, j]


def check():
    pulses = list(trains(0, [(0, 2), (4, 6)], 12, False, True, False))
    m = simulate(pulses, model="polarity")[0]
    np.testing.assert_array_equal(
        probe(m, model="polarity"), probe(m, model="polarity", stride=12)[::2, :, ::2]
    )
    for sign in (-1, 1):
        changed = simulate(
            [(t, (12 + sign * x) % 96, a) for t, x, a in pulses], model="polarity"
        )[0]
        np.testing.assert_array_equal(
            changed[(12 + sign * np.arange(96)) % 96, ::sign], m
        )


def batch(model, size, dense, seeds, label, lag=12, noise=False):
    pairs = [(i, i + 2) for i in range(size // 12) if i % 4 <= int(dense)]
    blank = np.zeros((size, 2))

    def read(m):
        return response(probe(m, model=model, stride=12))

    base = read(blank)
    responses = []
    for seed in seeds:
        arms = []
        for reverse in (False, True):
            for paired in (True, False):
                pulses = list(trains(seed, pairs, lag, noise, paired, reverse))
                arms.append(read(simulate(pulses, blank, model=model)[0]))
        responses.append(arms)
    r = np.array(responses)
    scores = []
    for arm in (0, 2):
        for x, y in pairs:
            if arm:
                x, y = y, x
            z = (2 * x - y) % len(base)
            w = (2 * y - x) % len(base)
            values = r[:, arm : arm + 2]
            raw = values[:, :, x, y, None] - np.stack(
                [
                    np.full(values.shape[:2], base[x, y]),
                    values[:, :, x, z],
                    values[:, :, w, y],
                    values[:, :, y, x],
                ],
                axis=-1,
            )
            scores.append(np.column_stack([raw[:, 0], raw[:, 0] - raw[:, 1]]))
    scores = np.stack(scores, axis=1)
    lower = bounds(scores.reshape(len(seeds), -1)).reshape(-1, 8)
    name = f"{model}{label}{size}x{len(pairs)}"
    print(
        name,
        "means",
        scores.mean((0, 1)).round(5),
        "min",
        lower.min().round(6),
        "pairs passing",
        np.all(lower.reshape(2, len(pairs), 8) > 0, axis=(0, 2)).sum(),
        flush=True,
    )
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/scale" + name,
        seeds=seeds,
        pairs=pairs,
        responses=r,
        scores=scores,
        lower=lower,
    )


if __name__ == "__main__":
    check()
    for model in ("signed", "polarity"):
        for dense in (False, True):
            if "screen" in sys.argv:
                for size in (96, 192, 384):
                    batch(model, size, dense, range(32), "screen")
                batch(model, 384, dense, range(32), "noise", noise=True)
                batch(model, 384, dense, range(32), "lag", lag=18)
            if "confirm" in sys.argv:
                for size in (96, 192, 384):
                    batch(model, size, dense, range(9400, 9528), "fresh")
