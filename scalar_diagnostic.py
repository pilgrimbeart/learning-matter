"""Direct Euler diagnostics for proposal 3. Time in ms."""

import numpy as np


def diagnostic(rate):
    # Batch over height, profile, source and writing state.
    a = np.zeros((3, 3, 2, 2, 96))
    h, m, peak, integral, pulse = [np.zeros_like(a) for _ in range(5)]
    m[:, 1, :, :, 1:24] = np.linspace(0, 1, 23)
    m[:, 2, :, :, 1:24] = np.linspace(1, 0, 23)
    for i, height in enumerate([0.5, 1, 2]):
        for j in range(2):
            pulse[i, :, j, :, 24 * j] = height
    for t in range(rate * 500):
        b = np.maximum(np.roll(a, 1, -1), np.roll(a, -1, -1))
        da = (
            np.maximum((0.99 + 0.01 * m) * b - 0.002, pulse if t < 2 * rate else 0) - a
        ) / rate
        m[:, :, :, 0] += ((1 - m) * h * np.maximum(da, 0))[:, :, :, 0]
        h += (a - h) / (12 * rate)
        a += da
        np.maximum(peak, a, out=peak)
        if t < 60 * rate:
            integral += a / rate
    contrast = integral[:, :, 0, :, 24] - integral[:, :, 1, :, 0]
    np.testing.assert_allclose(contrast[:, 1], -contrast[:, 2], atol=1e-12)
    print(
        rate,
        "range",
        [np.flatnonzero(row > 1e-10)[-1] for row in peak[:, 0, 0, 0, :49]],
        "B peak",
        peak[:, 0, 0, 0, 24],
        "blank integral",
        integral[:, 0, 0, 0, 24],
        "residual",
        a.max(),
        h.max(),
        "ramp writing/frozen",
        contrast[:, 1],
    )


if __name__ == "__main__":
    for rate in (10, 20, 40):
        diagnostic(rate)
