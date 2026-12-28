"""Follow-up checks for range, latency and the equal-speed control."""

import numpy as np

from experiment import probe, response, simulate
from selectivity import batch


def timing():
    for model in ("signed", "original"):
        for label in ("lag9", "screen", "lag18"):
            tr = np.load("results/simple" + model + label + ".npz")["traces"]
            for d in (0, 1):
                curve = (
                    tr[:, 2 * d, d, :, 1 - d] - tr[:, 2 * d + 1, d, :, 1 - d]
                ).mean(0)
                print(model, label, d, "gain ticks", np.flatnonzero(abs(curve) > 1e-12))


def equal():
    for model in ("equal", "single"):
        for n in (1, 8, 64):
            pulses = [
                (i * 280 + offset, x, 1)
                for i in range(n)
                for offset, x in ((0, 0), (12, 24))
            ]
            m = simulate(pulses, model=model)[0]
            rev = simulate([(t, 24 - x, a) for t, x, a in pulses], model=model)[0]
            np.testing.assert_array_equal(m, rev[(24 - np.arange(96)) % 96, ::-1])
            r = response(probe(m, model=model))
            print(model, n, "direction", r[0, 1] - r[1, 0], "centre", m[18])


if __name__ == "__main__":
    timing()
    equal()
    for lag, noise in ((18, False), (12, True), (21, False)):
        batch("range" + str(lag), range(9600, 9728), lag, noise, model="polarity")
