"""Separate residual activity from writing during the quiet period."""

import numpy as np

from scalar_trials import measure


def summary(label, rate=10):
    data = np.load("results/scalar" + label + ".npz")
    states, scores = data["states"], data["scores"]
    differences = []
    for seed, arms in enumerate(states):
        for d in (0, 1):
            copy = arms[d * 2, 0].copy()
            copy[:2] = 0
            r, _ = measure(copy, rate)
            differences.append(r[d, 1 - d] - r[1 - d, d] - scores[seed, 0, d, 3])
    print(
        label,
        "mean m",
        states[:, :, 0, 2].mean(),
        "write in wait",
        np.abs(states[:, :, 0, 2] - states[:, :, 2, 2]).mean(),
        "direction",
        scores.mean((0, 2))[:, 3],
        "worst raw or adjusted margin",
        scores[:, 0].mean(0).min(),
        "clear after wait error",
        max(abs(np.array(differences))),
    )


if __name__ == "__main__":
    np.set_printoptions(precision=7)
    for n in (1, 2, 4, 8, 16, 32):
        for label in ("early", "rep", "step"):
            summary(label + str(n), 20 if label == "step" else 10)
    for label in ("screen", "fresh", "fine", "noise", "lag"):
        summary(label, 20 if label == "fine" else 10)
