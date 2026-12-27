"""Cross-check read gates on matched training, probe strengths and nearby-only association."""

import numpy as np

from experiment import response, simulate
from listen import schedule
from local_erasure import batch
from selectivity import bounds
from simplify import batch as learn


def controls(model, seeds):
    if model != "matched":
        batch(model, seeds, "cross")
    learn(model, seeds, "cross")
    states = np.load(
        f"results/erase_{model}_{'fresh' if model == 'matched' else 'cross'}_12_6_0_192.npz"
    )["states"]

    def read(m, x, y, h):
        return response(simulate([(0, x, h)], m, True, model=model, stride=6)[1])[
            y // 6
        ]

    def direction(m, x, h):
        return read(m, x, x + 24, h) - read(m, x + 24, x, h)

    tests = []
    for seed, arms in zip(seeds, states):
        row = []
        for h in (0.95, 1.0, 1.05):
            for m in arms:
                row.extend([direction(m, 0, h), direction(m, 6, h)])
        paired, unrelated = [
            [(t, x, a) for t, x, a in schedule(seed, b, 12, False, 6) if x in (6, 30)]
            for b in (0, 1)
        ]
        # Keep the source train and replace only the destination by independent times.
        shuffled = [*paired[:64], *unrelated[64:]]
        for events in (paired, shuffled):
            m = simulate(events, np.zeros((192, 2)), model=model)[0]
            row.append(direction(m, 6, 1))
        tests.append(row)
    tests = np.array(tests)
    print(
        model,
        tests.mean(0).round(5),
        "near only minus unpaired lower",
        bounds((tests[:, -2] - tests[:, -1])[:, None]),
        flush=True,
    )
    np.save("results/read_control_" + model, tests)


if __name__ == "__main__":
    for model in ("polarity", "band_read", "scaled_read", "matched"):
        controls(model, range(10400, 10528))
