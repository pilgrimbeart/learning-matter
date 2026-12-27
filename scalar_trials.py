"""Matched training and separate probe copies for the scalar material."""

import ctypes as ct
from pathlib import Path

import numpy as np

from experiment import margins, schedule

evolve = ct.CDLL("./scalar.so").evolve
evolve.argtypes = [ct.c_void_p, ct.c_int, ct.c_int, ct.c_void_p, ct.c_void_p]
evolve.restype = None


def measure(state, rate):
    traces = np.zeros((5, 60 * rate, 4))
    for j in range(5):
        pulse = np.zeros_like(traces[j])
        if j < 4:
            pulse[: 2 * rate, j] = 1
        copy = state.copy()
        evolve(
            copy.ctypes.data, rate, len(pulse), pulse.ctypes.data, traces[j].ctypes.data
        )
    return (traces[:4] - traces[4]).sum(axis=1) / rate, traces[4].sum(axis=0) / rate


def train(events, rate):
    state = np.zeros((3, 96))
    drive = np.zeros((round(max(t for t, x, a in events) * rate) + 2 * rate, 4))
    for t, x, a in events:
        start = round(t * rate)
        drive[start : start + 2 * rate, x // 24] += a
    evolve(state.ctypes.data, rate, len(drive), drive.ctypes.data, None)
    cleared = state.copy()
    cleared[:2] = 0
    reflected = cleared.copy()
    reflected[2, 1:24] = cleared[2, 23:0:-1]
    copies = []
    for wait in (500, 1500):
        evolve(state.ctypes.data, rate, wait * rate, None, None)
        copies.append(state.copy())
    copies.extend([cleared, reflected])
    return np.array(copies)


def batch(name, seeds, rate=10, noise="", lag=12, n=64):
    base = measure(np.zeros((3, 96)), rate)[0]
    states = np.array(
        [
            [train(events[: 4 * n], rate) for events in schedule(seed, lag, noise)]
            for seed in seeds
        ]
    )
    r = np.empty((*states.shape[:3], 4, 4))
    silent = np.empty(r.shape[:-1])
    for ix in np.ndindex(states.shape[:3]):
        r[ix], silent[ix] = measure(states[ix], rate)
    scores = []
    for arm in (0, 2):
        raw, control = [
            margins(r[:, j], np.broadcast_to(base, r[:, j].shape), arm)
            for j in (arm, arm + 1)
        ]
        scores.append(np.concatenate([raw, raw - control], axis=-1))
    scores = np.stack(scores, 2)
    print(
        name,
        "base",
        base[0, 1],
        "residual",
        states[:, :, :2, 0].max((0, 1, 3)),
        "silent",
        silent.max((0, 1, 3)),
        "memory",
        states[:, :, 2, 2].mean(),
        "direction",
        scores.mean((0, 2))[:, 3],
        "cleared",
        scores[:, :, 0].mean(0)[2],
        scores[:, :, 1].mean(0)[2],
        flush=True,
    )
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/scalar" + name, states=states, r=r, silent=silent, scores=scores
    )


if __name__ == "__main__":
    batch("single", [0])
    batch("screen", range(32))
    batch("fine", range(4), 20)
    for label, noise, lag in [("fresh", "", 12), ("noise", "at", 12), ("lag", "", 18)]:
        batch(label, range(4000, 4032), noise=noise, lag=lag)
    for n in (1, 2, 4, 8, 16, 32):
        for label, seeds, rate in [
            ("early", range(32), 10),
            ("rep", range(4000, 4032), 10),
            ("step", range(4), 20),
        ]:
            batch(label + str(n), seeds, rate, n=n)
