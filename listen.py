"""Observations of the original eraser on overlapping paths."""

from pathlib import Path

import numpy as np

from collateral import pulses
from experiment import simulate

settings = [
    (12, 6, False),
    (12, 6, True),
    (9, 6, False),
    (15, 6, False),
    (18, 6, False),
    (12, 4, False),
    (12, 9, False),
    (12, -6, False),
]


def schedule(seed, block, lag, noise, spacing, switch=False, size=192):
    mapping = {
        6: spacing % size,
        30: spacing + 24,
        96: size // 2,
        120: size // 2 + 24,
        168: size - 24,
    }
    return [
        (t, mapping.get(x, x), a) for t, x, a in pulses(seed, block, lag, noise, switch)
    ]


def listen(lag, spacing, noise):
    sites = round(6 + 0.75 * lag) + np.array([0, spacing])
    rows = []
    for seed in range(32):
        m = simulate(
            schedule(seed, 0, lag, noise, spacing), np.zeros((192, 2)), model="polarity"
        )[0]
        for switch in (False, True):
            events = schedule(seed, 1, lag, noise, spacing, switch)
            end, tr, _ = simulate(events, m, model="polarity", observe=sites)
            if seed == 0:
                np.testing.assert_array_equal(
                    end, simulate(events, m, model="polarity")[0]
                )
            for i, arr in enumerate(tr.transpose(1, 0, 2)):
                active = np.flatnonzero(np.any(arr[:, :4], axis=1))
                slow = arr[:, 0] > 0
                onset = np.flatnonzero(slow & ~np.r_[False, slow[:-1]])
                prior = np.searchsorted(onset, active, side="right") - 1
                gap = np.where(prior >= 0, (active - onset[prior]) / 3, np.nan)
                rows.append(
                    np.column_stack(
                        [
                            np.tile([seed, switch, i], (len(active), 1)),
                            active,
                            arr[active],
                            gap,
                        ]
                    )
                )
    data = np.vstack(rows)
    label = f"{lag}_{spacing}_{int(noise)}"
    np.savez_compressed("results/listen" + label, data=data, sites=sites)
    for switch in (0, 1):
        for i in (0, 1):
            neg = data[(data[:, 1] == switch) & (data[:, 2] == i) & (data[:, 6] < 0)]
            if not len(neg):
                print(label, switch, i, "no negative arrivals")
                continue
            print(
                label,
                switch,
                i,
                len(neg),
                np.percentile(-neg[:, 6], [10, 50, 90]).round(3),
                np.nanpercentile(neg[:, -1], [10, 50, 90]).round(2),
                (neg[:, 4] > 0).mean().round(3),
                flush=True,
            )


if __name__ == "__main__":
    Path("results").mkdir(exist_ok=True)
    for setting in settings:
        listen(*setting)
