"""Decompose learned variance using the observed confidence increments."""

import numpy as np

from experiment import simulate
from listen import schedule


def check():
    parts = []
    for seed in range(32):
        m, tr, _ = simulate(
            schedule(seed, 0, 12, False, 6),
            np.zeros((192, 2)),
            model="spread",
            observe=[15, 21],
        )
        for site, samples in zip((15, 21), tr.transpose(1, 0, 2)):
            active = samples[(samples[:, :4] != 0).any(1)]
            contribution = 0.0
            for row, after in zip(active, np.vstack((active[1:, 4:], m[site]))):
                slow = row[:2]
                w = row[4:6].copy()
                for d in (0, 1):
                    power = -row[2 + d]
                    if (
                        power > 0
                        and row[6] > 0
                        and abs(2 * power - row[6]) <= 2 * np.sqrt(row[7]) + 1e-14
                    ):
                        w[d] *= np.exp(-power / 24)
                d = np.argmax(after[:2])
                if after[d] > w[d]:
                    f = 1 - w[d] / after[d]
                    delta = slow[d] - row[6]
                    contribution = (1 - f) * (
                        contribution + f * delta**2 * (abs(delta) > 0.25 * row[6])
                    )
                    np.testing.assert_allclose(
                        (1 - f) * (row[7] + f * delta**2), after[3], atol=1e-12
                    )
            parts.append([contribution, m[site, 3]])
    print(
        "large deviations / total variance",
        np.sum(parts, axis=0),
        np.sum(parts, axis=0)[0] / np.sum(parts, axis=0)[1],
    )


if __name__ == "__main__":
    check()
