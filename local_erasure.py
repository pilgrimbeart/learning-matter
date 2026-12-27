"""Measure both patch retention and functional readout on shared paths."""

import sys
from pathlib import Path

import numpy as np

from experiment import response, simulate
from listen import schedule, settings
from selectivity import bounds

names = (
    "old learned",
    "near learned",
    "old patch removed",
    "old direction removed",
    "near patch retained",
    "far patch retained",
    "near direction",
    "prefer new",
    "new direction",
    "near direction retained",
)


def trial(seed, model, lag, spacing, noise, size):
    rule = {"model": model, "stride": 1}
    original = simulate(
        schedule(seed, 0, lag, noise, spacing, size=size), np.zeros((size, 2)), **rule
    )[0]
    states = [original] + [
        simulate(schedule(seed, 1, lag, noise, spacing, s, size), original, **rule)[0]
        for s in (False, True)
    ]
    start = np.array([0, spacing, size // 2])
    ix = (start[:, None] + round(6 + 0.75 * lag) + np.arange(-1, 2)) % size
    patch = np.array(states)[:, ix, 0].mean(-1)
    sites = np.r_[start, start + 24, -24] % size
    r = np.array(
        [
            [
                response(simulate([(0, x, 1)], m, True, **rule)[1][:, sites])
                for x in sites
            ]
            for m in states
        ]
    )
    direction = (
        r[:, np.arange(3), np.arange(3) + 3] - r[:, np.arange(3) + 3, np.arange(3)]
    )
    tests = [
        *direction[0, :2],
        0.5 * patch[1, 0] - patch[2, 0],
        0.5 * direction[1, 0] - direction[2, 0],
        *(patch[2, 1:] - 0.8 * patch[1, 1:]),
        direction[2, 1],
        r[2, 0, 6] - r[2, 0, 3],
        r[2, 0, 6] - r[2, 6, 0],
        direction[2, 1] - 0.8 * direction[1, 1],
    ]
    return states, patch, r, direction, tests


def batch(model, seeds, label, lag=12, spacing=6, noise=False, size=192):
    data = [trial(s, model, lag, spacing, noise, size) for s in seeds]
    states, patch, r, d, scores = map(np.array, zip(*data))
    lower = bounds(scores)
    key = f"{model}_{label}_{lag}_{spacing}_{int(noise)}_{size}"
    print(
        key,
        "patch",
        patch.mean(0)[2, :2].round(3),
        "vs",
        patch.mean(0)[1, :2].round(3),
        "dir",
        d.mean(0)[2, :2].round(3),
        "vs",
        d.mean(0)[1, :2].round(3),
        "failed",
        np.flatnonzero(lower <= 0),
        flush=True,
    )
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/erase_" + key,
        seeds=seeds,
        states=states,
        patch=patch,
        r=r,
        direction=d,
        scores=scores,
        lower=lower,
        names=names,
    )


if __name__ == "__main__":
    for model in sys.argv[2:] or ["polarity", "band", "scaled"]:
        if sys.argv[1] == "screen":
            for setting in settings:
                batch(model, range(32), "screen", *setting)
        elif sys.argv[1] == "confirm":
            for setting in [
                (12, 6, False, 192),
                (12, 6, True, 192),
                (16, 6, False, 192),
                (12, -6, False, 192),
                (12, 6, False, 384),
            ]:
                start = (
                    10400
                    if model == "matched"
                    else 10200
                    if model.endswith("_read")
                    else 10000
                )
                batch(model, range(start, start + 128), "fresh", *setting)
