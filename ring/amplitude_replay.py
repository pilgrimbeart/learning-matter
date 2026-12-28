"""Replay observed arrivals through the previous single-value update."""

import numpy as np

from experiment import simulate
from listen import schedule


def replay(w, arrivals, reverse=True):
    for a, b, f, g in arrivals:
        if f < 0 and 0.2 <= -f <= 0.255 and w > 0:
            w *= np.exp(f / 24)
        if g < 0 and 0.2 <= -g <= 0.255 and w < 0:
            w *= np.exp(g / 24)
        u = a * max(0, g) / 8
        v = b * max(0, f) / 8 if reverse else 0
        if u + v:
            w += ((u * min(a, 1) - v * min(b, 1)) / (u + v) - w) * (
                -np.expm1(-(u + v) / 3)
            )
    return w


if __name__ == "__main__":
    data = np.load("results/erase_matched_fresh_12_6_0_192.npz")["states"]
    rows = []
    for seed, (initial, control, _) in enumerate(data, 10400):
        end, tr, _ = simulate(
            schedule(seed, 1, 12, False, 6), initial, model="matched", observe=[15, 21]
        )
        np.testing.assert_allclose(end, control, atol=1e-12)
        for j, x in enumerate((15, 21)):
            samples = tr[:, j, :4]
            samples = samples[(samples[:, 2:] != 0).any(1)]
            start = initial[x, 0] - initial[x, 1]
            final = replay(start, samples)
            np.testing.assert_allclose(final, end[x, 0] - end[x, 1], atol=1e-12)
            rows.append([start, final, replay(start, samples, False)])
    values = np.array(rows).reshape(-1, 2, 3)
    print(
        "signed means",
        values.mean(0),
        "matches",
        (abs(values - 0.96**15) <= 0.12 * values).mean(0),
    )
