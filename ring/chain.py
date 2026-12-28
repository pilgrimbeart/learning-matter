"""Locate additional writing caused by the indirect 24 ms A to D pair."""

import numpy as np

from experiment import probe, response


def measure(label, loss):
    states = np.load("results/select" + label + "Fresh.npz")["memory"]
    values = []
    for arm in states:
        control, chain = arm[3:5]
        row = []
        for centre in (None, 6, 10, 15):
            m = chain.copy()
            if centre:
                ix = 72 - centre + np.arange(-1, 2)
                m[ix] = control[ix]
            r = response(probe(m, loss=loss))
            row.append(r[3, 2] - r[2, 3])
        values.append(row)
    excess = (states[:, 4] - states[:, 3]).mean(0)
    print(
        label,
        np.mean(values, 0),
        "peak offsets",
        np.argmax(excess[72:48:-1, 1]),
        np.argmax(excess[24:48, 0]),
        "old patch mean change",
        excess[56:59, 1].mean(),
    )


if __name__ == "__main__":
    measure("original", 0)
    measure("loss", 1 / 64)
