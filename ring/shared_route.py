"""Intervene on memory without changing the training dynamics."""

import numpy as np

from experiment import response, simulate


def study(model):
    data = np.load(f"results/erase_{model}_screen_12_6_0_192.npz")
    rows = []
    for _, control, switched in data["states"]:
        trial = []
        for centre in (None, 15, 21, 9):
            m = switched.copy()
            if centre:
                ix = centre + np.arange(-1, 2)
                m[ix] = control[ix]
            trial.append(
                [
                    response(simulate([(0, x, 1)], m, True, model=model, stride=6)[1])[
                        y // 6
                    ]
                    for x, y in ((0, 24), (24, 0), (6, 30), (30, 6))
                ]
            )
        rows.append(trial)
    print(model, np.mean(rows, 0).round(5))


if __name__ == "__main__":
    for model in ("polarity", "band", "scaled"):
        study(model)
