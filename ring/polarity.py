"""Check selective forgetting with signed fast signals."""

import numpy as np

from experiment import probe, response, simulate
from selectivity import batch, events, second
from simplify import batch as learn


def checks():
    for lag in (12, 18):
        train = events(0, 0, lag, False, 1, 1)
        m = simulate(train, model="polarity")[0]
        trials = second(0, "chain", lag, False)
        actual = simulate(trials, m, model="polarity")[0]
        mirror = [(t, (-x) % 96, a) for t, x, a in train]
        reflected = simulate(mirror, model="polarity")[0]
        other = simulate(
            [(t, (-x) % 96, a) for t, x, a in trials], reflected, model="polarity"
        )[0]
        np.testing.assert_array_equal(actual, other[(-np.arange(96)) % 96, ::-1])


def block(label, lag, noise):
    data = np.load("results/select" + label + ".npz")
    rows = []
    for seed, states in zip(data["seeds"], data["memory"]):
        cut = simulate(second(seed, "chain", lag, noise), states[0], model="signed")[0]
        rows.append(
            [response(probe(m, model="polarity"))[0, 1] for m in (states[4], cut)]
        )
    print("forward with vs without conversion", np.mean(rows, 0))


if __name__ == "__main__":
    checks()
    for label, seeds, lag, noise in [
        ("screen", range(32), 12, False),
        ("noise", range(32), 12, True),
        ("lag", range(32), 18, False),
        ("fresh", range(9200, 9328), 12, False),
    ]:
        batch("polarity" + label, seeds, lag, noise, model="polarity")
        block("polarity" + label, lag, noise)
        learn("polarity", seeds, label, lag, "at" if noise else "")
