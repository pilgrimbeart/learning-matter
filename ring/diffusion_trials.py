"""Simulate proposal 2. Run after building diffusion.so and ring.so."""

import ctypes as ct
import sys
from pathlib import Path

import numpy as np

from experiment import margins, schedule

diffuse = ct.CDLL("./diffusion.so").diffuse
diffuse.argtypes = [
    ct.c_void_p,
    ct.c_int,
    ct.c_int,
    ct.c_void_p,
    ct.c_void_p,
    ct.c_bool,
]
diffuse.restype = None


def advance(state, rate, ticks, events=(), record=False, write=True):
    drive = None
    if events:
        drive = np.zeros((ticks, 4))
        for t, x, a in events:
            j = round(t * rate)
            drive[j : j + 2 * rate, x // 24] += a / 2
    trace = np.empty((ticks, 4)) if record else None
    diffuse(
        state.ctypes.data,
        rate,
        ticks,
        drive.ctypes.data if events else None,
        trace.ctypes.data if record else None,
        write,
    )
    assert np.isfinite(state).all() and state[0].min() >= 0
    return trace


def diagnostics():
    rate = 16
    for write in (False, True):
        state = np.zeros((3, 96))
        advance(state, rate, 60 * rate, [(0, 0, 1)], write=write)
        q = 1 - 1 / (80 * rate)
        np.testing.assert_allclose(
            state[0].sum(), sum(q**j for j in range(58 * rate, 60 * rate)) / (2 * rate)
        )
        np.testing.assert_allclose(state[2], -state[2, ::-1], atol=1e-14)
        if write:
            print("single pulse p", state[2, :8])
        else:
            assert not state[2].any()


def read(state, rate):
    traces = np.array(
        [
            advance(state.copy(), rate, 240 * rate, [(0, x, 1)] if x < 96 else (), True)
            for x in range(0, 97, 24)
        ]
    )
    net = traces[:4] - traces[4]
    return net.sum(1) / rate, net.max(1), traces[4].sum(0) / rate


def train(events, rate, lag):
    events = [
        (t + (60 * (i // 4) if lag == 72 else 0), x, a)
        for i, (t, x, a) in enumerate(events)
    ]
    state = np.zeros((3, 96))
    advance(state, rate, round(max(t for t, x, a in events) * rate) + 2 * rate, events)
    clear = state.copy()
    clear[:2] = 0
    neg = clear.copy()
    neg[2] *= -1
    copies = []
    for wait in (2000, 6000):
        advance(state, rate, wait * rate)
        copies.append(state.copy())
    copies.extend((clear, neg))
    return np.array(copies)


def batch(label, seeds, lag, noise="", rate=16):
    blank = read(np.zeros((3, 96)), rate)[0]
    state = np.array(
        [
            [train(events, rate, lag) for events in schedule(seed, lag, noise)]
            for seed in seeds
        ]
    )
    r = np.empty((*state.shape[:3], 4, 4))
    peak = np.empty_like(r)
    silent = np.empty(r.shape[:-1])
    for ix in np.ndindex(state.shape[:3]):
        r[ix], peak[ix], silent[ix] = read(state[ix], rate)
    scores = []
    for arm in (0, 2):
        raw, shuffled = [
            margins(r[:, j], np.broadcast_to(blank, r[:, j].shape), arm)
            for j in (arm, arm + 1)
        ]
        scores.append(np.concatenate([raw, raw - shuffled], axis=-1))
    scores = np.stack(scores, 2)
    profile = state[:, 0, 2, 2, :24] - state[:, 1, 2, 2, :24]
    print(
        label,
        lag,
        "blank",
        blank[0, 1],
        "silent",
        silent.max(),
        "cleared",
        scores[:, 2].mean(0),
        "direction",
        scores.mean((0, 2))[:, 3],
        "peak direction",
        (peak[:, 0, 2, 0, 1] - peak[:, 0, 2, 1, 0]).mean(),
        "p excess",
        profile.mean(),
        flush=True,
    )
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        f"results/diffusion{label}{lag}",
        state=state,
        r=r,
        peak=peak,
        silent=silent,
        scores=scores,
    )


if __name__ == "__main__":
    diagnostics()
    for lag in (12, 72):
        if "screen" in sys.argv:
            batch("coarse", [0], lag)
            batch("fine", [0], lag, rate=32)
            batch("screen", range(8), lag)
        if "fresh" in sys.argv:
            batch("fresh", range(6000, 6008), lag)
            batch("noise", range(6000, 6008), lag, "at")
