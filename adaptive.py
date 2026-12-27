"""Learning local amplitude windows. Use the same draws across all rules."""

import sys

import numpy as np

from independent import trial
from local_erasure import batch
from selectivity import bounds
from simplify import batch as learn


def controls(model, seeds):
    rows = np.array([trial(s, model, False) for s in seeds])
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
    print(model, "contribution", delta.mean(0), lower, flush=True)
    np.savez_compressed(
        f"results/attribution_{model}", rows=rows, scores=scores, lower=lower
    )


if __name__ == "__main__":
    for model in sys.argv[1:] or ["adaptive", "band_read", "matched"]:
        seeds = (
            range(11400, 11528)
            if model == "absolute"
            else range(11200, 11328)
            if model == "spread"
            else range(11000, 11128)
        )
        for label, kwargs in [
            ("test", {}),
            ("transfer", {"lag": 16}),
            ("jitter", {"noise": True}),
            ("mirror", {"spacing": -6}),
            ("large", {"size": 384}),
            ("weak", {"height": 0.95}),
            ("strong", {"height": 1.05}),
            ("distance", {"unequal": True}),
        ]:
            batch(model, seeds, label, **kwargs)
        learn(model, seeds, "test")
        controls(model, seeds)
