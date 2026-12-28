"""Ring apparatus. Contact axes are A B D C, in that order."""

import ctypes as ct
from pathlib import Path

import numpy as np

run = ct.CDLL("./ring.so").run_windows
ptr = ct.c_void_p
run.argtypes = [
    ptr,
    ct.c_int,
    ptr,
    ptr,
    ptr,
    ct.c_int,
    ptr,
    ct.c_int,
    ct.c_int,
    ptr,
    ct.c_double,
    ct.c_int,
    ct.c_int,
    ct.c_int,
    ptr,
    ct.c_int,
    ptr,
    ptr,
    ptr,
]
blank = np.zeros((96, 2))


def simulate(
    events,
    memory=blank,
    probe=False,
    rate=3,
    links=None,
    wait=500,
    loss=0,
    model="original",
    stride=24,
    observe=None,
):
    mode = (
        "original",
        "signed",
        "equal",
        "single",
        "polarity",
        "band",
        "scaled",
        "band_read",
        "scaled_read",
        "matched",
        "adaptive",
        "spread",
        "absolute",
    ).index(model)
    if mode and loss:
        raise ValueError("Simplifications are tested separately from loss")
    assert loss >= 0
    m = np.array(memory, dtype=np.float64, order="C", copy=True)
    size = len(m)
    extra = {"adaptive": 1, "spread": 2, "absolute": 2}.get(model, 0)
    stats = []
    if extra:
        if m.shape == (size, 2 + extra):
            stats = [m[:, j].copy() for j in range(2, 2 + extra)]
            m = m[:, :2].copy()
        elif m.shape == (size, 2) and not np.any(m):
            stats = [np.zeros(size) for _ in range(extra)]
        else:
            raise ValueError("Missing learned amplitude statistics")
    if size < 3 or m.shape != (size, 2) or stride <= 0 or size % stride:
        raise ValueError(
            "Expected two directions per site and a stride dividing ring size"
        )
    assert rate >= 3 and rate % 3 == 0
    factors = np.ones(size) if links is None else np.asarray(links)
    assert factors.shape == (size,) and np.all((0.95 <= factors) & (factors <= 1.05))
    delays = np.rint(factors[:, None] * [rate, rate / 3]).astype("i")
    if model == "equal":
        delays[:, 1] = delays[:, 0]
    onset, site, amp = np.asarray(events).T
    t = (np.rint(onset[:, None] * rate) + np.arange(2 * rate)).ravel()
    order = t.argsort(kind="stable")
    t = t[order].astype("i")
    if t[0] < 0 or np.any((site < 0) | (site >= size)):
        raise ValueError("Invalid pulse onset or site")
    x = site[order // (2 * rate)].astype("i")
    a = amp[order // (2 * rate)].astype(float)
    start = int(t[-1]) + 1
    trace = np.zeros((60 * rate, size // stride))
    end = 60 * rate if probe else start + wait * rate
    watch = np.ascontiguousarray([] if observe is None else observe, dtype="i")
    if (
        watch.ndim != 1
        or np.any((watch < 0) | (watch >= size))
        or (probe and watch.size)
    ):
        raise ValueError("Observe valid training sites only")
    if watch.size:
        trace = np.zeros((end, watch.size, 6 + extra))
    last = run(
        m.ctypes.data,
        len(t),
        t.ctypes.data,
        x.ctypes.data,
        a.ctypes.data,
        end,
        trace.ctypes.data if probe else None,
        0,
        rate,
        delays.ctypes.data,
        loss,
        mode,
        size,
        stride,
        watch.ctypes.data,
        watch.size,
        trace.ctypes.data if watch.size else None,
        stats[0].ctypes.data if extra else None,
        stats[1].ctypes.data if extra == 2 else None,
    )
    # Empty queues imply exact equality at later waits and after clearing.
    if not probe and last >= end - 1:
        raise TimeoutError("Nonquiet trial at requested wait")
    if extra:
        m = np.column_stack([m, *stats])
    return m, trace, (last - start + 1) / rate


def probe(m, rate=3, links=None, loss=0, model="original", stride=24):
    return np.array(
        [
            simulate(
                [(0, x, 1)], m, True, rate, links, loss=loss, model=model, stride=stride
            )[1]
            for x in range(0, len(m), stride)
        ]
    )


def response(trace, silent=0):
    return (trace - silent).sum(axis=-2) / 3


def margins(r, base, rev):
    x, y, z, w = (1, 0, 2, 3) if rev else (0, 1, 3, 2)
    return r[..., x, y, None] - np.stack(
        [base[..., x, y], r[..., x, z], r[..., w, y], r[..., y, x]], -1
    )


def checks():
    p = probe(blank)
    b = response(p)
    assert np.allclose(margins(b, b, False), 0)
    assert np.allclose(margins(2 * b, b, False)[1:], 0)
    echo = np.exp(-np.arange(180)[:, None] / 30)
    assert np.allclose(response(p + echo, echo), b)
    interaction = p.copy()
    interaction[0, :, 1] *= 1 + echo[:, 0]
    assert (margins(response(interaction + echo, echo), b, False) > 0).all()
    assert np.allclose(margins(response(p), b, False), 0)
    a, d = (0, 0, 1), (12, 24, 1)
    ma, _, tail = simulate([a])
    assert tail == 39
    events = next(schedule(0, 12, ""))
    m = simulate(events)[0]
    for sign, shift in [(1, 7), (-1, 0)]:
        transformed = [(t, (shift + sign * x) % 96, a) for t, x, a in events]
        actual = simulate(transformed)[0]
        assert np.array_equal(actual[(shift + sign * np.arange(96)) % 96, ::sign], m)
    for lag in (12, 16):
        pair = simulate([a, (lag, 24, 1)])[0]
        excess = pair - ma - simulate([d])[0]
        ix = np.flatnonzero(excess[:, 0] > 1e-10)
        print(lag, tail, ix, excess[ix, 0], margins(response(probe(pair)), b, False))
        assert np.array_equal(ix, np.arange(14, 17) + (lag - 12) * 3 // 4)
        assert np.allclose(excess[:, 1], 0)


def schedule(seed, lag, noise):
    rng = np.random.default_rng(seed)
    onset = np.r_[0, np.cumsum(rng.uniform(240, 320, 63))]
    u, c, d = rng.uniform(0, 160, (3, 64))
    shift = rng.integers(1, 64)
    perturb = np.random.default_rng([seed, 1])
    jitter = perturb.uniform(-1, 1, (4, 64)) * ("t" in noise)
    if "shared" in noise:
        jitter[1] = jitter[0]
    amp = 1 + perturb.uniform(-0.05, 0.05, (4, 64)) * (
        "a" in noise and "shared" not in noise
    )
    for rev in (False, True):
        for shuffle in (False, True):
            times = (
                np.array([u, np.roll(u, shift * shuffle) + lag, d + lag, c])
                + onset
                + 2
                + jitter
            )
            yield [
                (times[i, j], 24 * (i ^ rev if i < 2 else i), amp[i, j])
                for j in range(64)
                for i in range(4)
            ]


def trial(seed, lag, noise, full):
    records = []
    for events in schedule(seed, lag, noise):
        states = [(blank, 0)] if full else []
        for k in [8, 32, 64] if full else [64]:
            m, _, tail = simulate(events[: 4 * k])
            states.append((m, tail))
        if full:
            for offset, invert in [(0, False), (0, True), (12, False), (12, True)]:
                reset = m.copy()
                reset[(((np.arange(96) - offset + 2) % 24 < 5) != invert)] = 0
                states.append((reset, tail))
            for first in (14, 7):
                reset = m.copy()
                ix = np.arange(first, first + 3)
                reset[24 - ix if len(records) >= 2 else ix] = 0
                states.append((reset, tail))
        records.append([(m, tail, probe(m)) for m, tail in states])
    return records


def report(traces, rate=3, base=None):
    r = traces.sum(axis=-2) / rate
    if base is None:
        base = np.broadcast_to(response(probe(blank)), r[:, 0].shape)
    scores = []
    for i in (0, 2):
        raw, shuffled = [margins(r[:, j], base, i) for j in (i, i + 1)]
        scores.append(np.concatenate([raw, raw - shuffled], -1))
    s = np.stack(scores, 2)
    n = len(s)
    counts = np.random.default_rng(900).multinomial(n, np.full(n, 1 / n), 50000)
    final = s[:, min(3, s.shape[1] - 1)].reshape(n, 16)
    lower = np.quantile(counts @ final / n, 0.05 / 48, axis=0)
    print("means by stage and order", s.mean(0).round(6), "lower", lower.round(6))
    return s, lower


def batch(seeds, name, lag=12, noise="", full=True):
    data = [trial(i, lag, noise, full) for i in seeds]
    m, tail, traces = [
        np.array([[[row[i] for row in arm] for arm in seed] for seed in data])
        for i in range(3)
    ]
    print(name, "max tail", tail.max())
    scores, lower = report(traces)
    Path("results").mkdir(exist_ok=True)
    np.savez_compressed(
        "results/" + name,
        memory=m,
        tail=tail,
        traces=traces,
        silent=np.zeros_like(traces),
        scores=scores,
        lower=lower,
    )


if __name__ == "__main__":
    import sys

    checks()
    if "explore" in sys.argv:
        batch(range(32), "explore")
    if "stress" in sys.argv:
        for lag in range(0, 37, 3):
            batch(range(32), f"lag{lag}", lag, full=False)
        for noise in ["a", "t", "at"]:
            batch(range(32), noise, noise=noise, full=False)
    if "confirm" in sys.argv:
        batch(range(1000, 1128), "confirm")
