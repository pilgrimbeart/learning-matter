"""Continuous schedules, link disorder and timing controls."""

import sys
from pathlib import Path

import numpy as np

from experiment import blank, checks, probe, report, schedule, simulate

out = Path("results")
out.mkdir(exist_ok=True)


def continuous(seed, lag, noise, circular=False):
    a, independent, d, c = np.random.default_rng([seed, 2]).uniform(0, 17920, (4, 64))
    if circular:
        shift = np.random.default_rng([seed, 4]).uniform(0, 17920)
        independent = (a + shift) % 17920
    rng = np.random.default_rng([seed, 1])
    jitter = rng.uniform(-1, 1, (4, 64)) * ("t" in noise)
    amp = 1 + rng.uniform(-0.05, 0.05, (4, 64)) * ("a" in noise)
    for reverse in (False, True):
        for b in (a, independent):
            times = np.array([a, b + lag, d + lag, c]) + 2 + jitter
            yield [
                (times[i, j], 24 * (i ^ reverse if i < 2 else i), amp[i, j])
                for j in range(64)
                for i in range(4)
            ]


def batch(
    name,
    seeds,
    rate=3,
    disorder=False,
    noise="",
    lag=12,
    episodic=False,
    circular=False,
):
    stages = (0, 8, 32, 64) if rate == 3 else (64,)
    shape = (len(seeds), 4, len(stages))
    traces = np.empty((*shape, 4, 60 * rate, 4))
    memory = np.zeros((*shape, 96, 2))
    tail = np.zeros(shape)
    base = np.empty((len(seeds), 1, 4, 4))
    reset = np.empty((len(seeds), 2, 2))
    for k, seed in enumerate(seeds):
        links = (
            np.random.default_rng([seed, 3]).uniform(0.95, 1.05, 96)
            if disorder
            else None
        )

        def read(m, links=links):
            return probe(m, rate, links)

        baseline = read(blank)
        base[k, 0] = baseline.sum(axis=-2) / rate
        arms = (
            schedule(seed, lag, noise)
            if episodic
            else continuous(seed, lag, noise, circular)
        )
        for arm, events in enumerate(arms):
            for j, n in enumerate(stages):
                if not n:
                    traces[k, arm, j] = baseline
                    continue
                m, _, tail[k, arm, j] = simulate(
                    events[: 4 * n], rate=rate, links=links
                )
                memory[k, arm, j] = m
                traces[k, arm, j] = read(m)
            if arm in (0, 2):
                for i, first in enumerate((14, 7)):
                    copy = m.copy()
                    ix = np.arange(first, first + 3)
                    copy[24 - ix if arm else ix] = 0
                    r = read(copy).sum(axis=-2) / rate
                    reset[k, arm // 2, i] = (r[0, 1] - r[1, 0]) * (1 - arm)
    scores, lower = report(
        traces, rate, np.broadcast_to(base, traces[:, 0].shape[:-2] + (4,))
    )
    peak = (memory[:, 0, -1, :24, 0] - memory[:, 1, -1, :24, 0]).mean(0).argmax()
    print(
        name,
        "min",
        lower.min(),
        "direction",
        scores[:, -1, :, 3].mean(0),
        "peak",
        peak,
        "tails",
        tail.max(),
        "reset",
        reset.mean((0, 1)),
    )
    np.savez_compressed(
        out / name,
        seeds=seeds,
        rate=rate,
        stages=stages,
        memory=memory,
        traces=traces,
        scores=scores,
        lower=lower,
        tail=tail,
        reset=reset,
    )


if __name__ == "__main__":
    checks()
    if "explore" in sys.argv:
        for lag in (12, 6, 18):
            batch(f"continuous{lag}", range(32), lag=lag)
        batch("continuousT", range(32), noise="t")
        for rate in (60, 120):
            batch(f"fine{rate}", range(8), rate)
            batch(f"links{rate}", range(32 if rate == 60 else 8), rate, True)
        batch("mixed", range(32), 60, True, "at")
        batch("episodicLinks", range(32), 60, True, episodic=True)
    if "confirm" in sys.argv:
        seeds = range(2000, 2128)
        batch("fresh", seeds)
        batch("freshLinks", seeds, 60, True)
        batch("freshMixed", seeds, 60, True, "at")
    if "jitter" in sys.argv:
        for start in (0, 3000):
            for noise in ("", "t", "tshared"):
                batch(
                    f"jitter{start}{noise}",
                    range(start, start + 32),
                    noise=noise,
                    episodic=True,
                )

    if "circular" in sys.argv:
        batch("circular", range(2000, 2128), circular=True)
