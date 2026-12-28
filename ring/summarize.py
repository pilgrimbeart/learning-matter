"""Summarise the saved follow-up trials without rerunning the simulator."""

from pathlib import Path

import numpy as np


def load(name, key):
    with np.load(Path("results") / (name + ".npz")) as data:
        return data[key]


def jitter(name):
    m = load(name, "memory")
    # Align both trained arcs to distance from the earlier contact.
    arc = np.stack((m[:, 0, 1:, 10:21, 0], m[:, 2, 1:, 14:3:-1, 1]), axis=2)
    total = arc.sum(-1)
    peak = arc.max(-1)
    direction = load(name, "scores")[:, 1:, :, 3]
    rows = np.stack([peak, total, total / peak, direction], axis=-1)
    print(name, rows.mean(axis=(0, 2)).round(5))


def convergence():
    for a, b in [
        ("continuous12", "fine60"),
        ("fine60", "fine120"),
        ("links60", "links120"),
    ]:
        delta = load(a, "scores")[:8, -1] - load(b, "scores")[:8, -1]
        print(
            a,
            b,
            "mean absolute direction change",
            abs(delta[..., 3]).mean(),
            "largest change in a mean margin",
            abs(delta.mean(0)).max(),
        )


def final(name):
    scores = load(name, "scores")[:, -1]
    memory = load(name, "memory")[:, :, -1]
    excess = memory[:, ::2] - memory[:, 1::2]
    print(
        name,
        "means",
        scores.mean(0).round(5),
        "lower",
        load(name, "lower").min(),
        "reset",
        load(name, "reset").mean(0).round(5),
        "peak sites",
        excess[:, 0, :24, 0].mean(0).argmax(),
        excess[:, 1, 24:0:-1, 1].mean(0).argmax(),
        "tail",
        load(name, "tail").max(),
    )


def transplant():
    from experiment import probe, response

    fixed = load("jitter3000", "memory")[:, ::2, -1]
    varied = load("jitter3000t", "memory")[:, ::2, -1]
    for distances in (range(10, 21), [10, 11, 12, 13, 17, 18, 19, 20], range(14, 17)):
        changes = []
        for left, right in zip(fixed, varied):
            for d, (m0, m1) in enumerate(zip(left, right)):
                ix = np.array(distances)
                if d:
                    ix = 24 - ix
                hybrid = m1.copy()
                hybrid[ix, d] = m0[ix, d]
                r = response(probe(m1)) - response(probe(hybrid))
                changes.append(r[d, 1 - d] - r[1 - d, d])
        print("direction lost replacing", distances, np.mean(changes))


if __name__ == "__main__":
    convergence()
    for start in (0, 3000):
        for noise in ("", "t", "tshared"):
            jitter(f"jitter{start}{noise}")
    for name in ("fresh", "freshLinks", "freshMixed"):
        final(name)
    final("circular")
    transplant()
