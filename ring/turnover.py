"""Matched comparison for activity-dependent loss, with original as control."""

import sys

import numpy as np

from capacity import batch


def compare():
    controls, loss = [
        np.load("results/capacity" + s + ".npz") for s in ("matched", "turnover")
    ]
    contrasts = []
    for data in (controls, loss):
        r = data["switch"]
        b = r[:, 1, 0, 1] - r[:, 1, 1, 0]
        c = r[:, 3, 0, 1] - r[:, 3, 1, 0]
        contrasts.extend(
            [
                r[:, 3, 0, 3] - r[:, 3, 0, 1],
                b - c,
                r[:, 3, 0, 3] - r[:, 3, 3, 0],
                r[:, 2, 0, 2] - r[:, 2, 0, 1],
                r[:, 3, 0, 3] - r[:, 0, 0, 3],
                c,
            ]
        )
    n = len(r)
    counts = np.random.default_rng(900).multinomial(n, np.full(n, 1 / n), 50000)
    print("switch means", np.mean(contrasts, axis=1))
    print(
        "intervals",
        np.quantile(
            counts @ np.array(contrasts).T / n, [0.025 / 12, 1 - 0.025 / 12], axis=0
        ),
    )
    print(
        "initial direction loss",
        (controls["scores"][:, :, 3] - loss["scores"][:, :, 3]).mean(),
    )


if __name__ == "__main__":
    if "explore" in sys.argv:
        batch("turnScreen", range(32), loss=1 / 64)
        batch("turnNoise", range(32), noise=True, loss=1 / 64)
        batch("turnLag", range(32), lag=18, loss=1 / 64)
    if "confirm" in sys.argv:
        batch("matched", range(7000, 7128), extended=32)
        batch("turnover", range(7000, 7128), loss=1 / 64, extended=32)
        compare()
