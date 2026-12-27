"""Separate the contribution of a single paired train from its neighbours."""

import numpy as np

from scaling import bounds, probe, response, simulate, trains


def contrasts(r, x, y):
    z = (2 * x - y) % len(r)
    w = (2 * y - x) % len(r)
    return r[x, y] - np.array([r[x, z], r[w, y], r[y, x]])


def batch(model):
    data = np.load(f"results/scale{model}fresh384x16.npz")
    scores = []
    blank = np.zeros((384, 2))

    def read(events):
        m = simulate(events, blank, model=model)[0]
        return response(probe(m, model=model, stride=12))

    for seed, arms in zip(data["seeds"], data["responses"]):
        rows = []
        for d in (0, 1):
            pairs = data["pairs"]
            full, control = arms[2 * d : 2 * d + 2]
            blocks = list(trains(seed, pairs, 12, False, True, d))
            alt = [(y, x) if x % 4 else (x, y) for x, y in pairs]
            mixed, unrelated = [
                read(list(trains(seed, alt, 12, False, p, d))) for p in (True, False)
            ]
            for j in (0, 1):
                copy = blocks.copy()
                copy[128 * j : 128 * (j + 1)] = list(
                    trains(seed, [pairs[j]], 12, False, False, d)
                )
                cut = read(copy)
                x, y = pairs[j][:: 1 - 2 * d]
                i, k = alt[j][:: 1 - 2 * d]
                rows.append(
                    [
                        *contrasts(full - cut, x, y),
                        *contrasts(cut - control, x, y),
                        *contrasts(mixed, i, k),
                        *contrasts(mixed - unrelated, i, k),
                    ]
                )
        scores.append(rows)
    scores = np.array(scores)
    lower = bounds(scores.reshape(len(scores), -1)).reshape(4, -1)
    print(
        model,
        "means",
        scores.mean(0).round(5),
        "min bounds",
        lower.min(0).round(5),
        flush=True,
    )
    np.savez_compressed("results/overlap" + model, scores=scores, lower=lower)


if __name__ == "__main__":
    for model in ("signed", "polarity"):
        batch(model)
