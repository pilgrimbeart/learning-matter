"""Intervene on the saved diffusion memories, holding the probe fixed."""

import numpy as np

from diffusion_trials import read


def reset(lag):
    data = np.load(f"results/diffusionfresh{lag}.npz")
    results = []
    for states in data["state"]:
        trial = []
        for x in (0, 1):
            y = 1 - x
            ix = np.arange(96)
            contacts = (ix + 3) % 24 < 6
            middle = (ix - 12 + 3) % 24 < 6
            source = (ix - 24 * x + 3) % 96 < 6
            destination = (ix - 24 * y + 3) % 96 < 6
            rows = []
            for mask in (
                ix < 0,
                contacts,
                ~contacts,
                middle,
                ~middle,
                source,
                destination,
            ):
                state = states[x * 2, 2].copy()
                state[2, mask] = 0
                r = read(state, 16)[0]
                rows.append([r[x, y], r[x, y] - r[y, x]])
            trial.append(rows)
        results.append(trial)
    print(lag, "response and direction", np.mean(results, (0, 1)))
    np.save(f"results/reset{lag}.npy", results)


if __name__ == "__main__":
    for lag in (12, 72):
        reset(lag)
