"""Intervene on amplitude centres independently of the signed confidence."""

import numpy as np

from experiment import response, simulate
from listen import schedule


def check(label, lag, spacing):
    archive = np.load(f"results/erase_adaptive_{label}_{lag}_{spacing}_0_192.npz")
    ix = round(6 + 0.75 * lag)
    rows = []
    for seed, states in zip(archive["seeds"], archive["states"]):
        initial = states[0]
        events = schedule(seed, 1, lag, False, spacing, True)
        result, tr, _ = simulate(
            events, initial, model="adaptive", observe=[ix, ix + spacing]
        )
        np.testing.assert_allclose(result, states[2], atol=1e-12)
        signal = -tr[:, :, 2]
        hits = (signal > 0) & (abs(signal * 2 - tr[:, :, 6]) <= 0.12 * tr[:, :, 6])
        rows.append([*hits.sum(0), *initial[[ix, ix + spacing], 2]])
        for offset in (None, 0, -6):
            copy = initial.copy()
            if offset is not None:
                copy[ix + offset + np.arange(-1, 2), 2] *= 1.5
            values = []
            for sign in (1, -1):
                m = copy[(sign * np.arange(192)) % 192].copy()
                if sign < 0:
                    m[:, :2] = m[:, 1::-1]
                values.append(
                    response(simulate([(0, 0, 1)], m, True, model="adaptive")[1])[sign]
                )
            np.testing.assert_allclose(*values, atol=1e-12, rtol=0)
            rows[-1].append(values[0])
    print(label, np.mean(rows, 0), flush=True)
    np.save("results/centres_" + label, rows)


if __name__ == "__main__":
    check("test", 12, 6)
    check("mirror", 12, -6)
    check("transfer", 16, 6)
