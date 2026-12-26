"""Ring apparatus. Contact axes are A B D C, in that order."""
import ctypes as ct
from pathlib import Path
import numpy as np

run = ct.CDLL('./ring.so').run
ptr = ct.c_void_p
run.argtypes = [ptr, ct.c_int, ptr, ptr, ptr, ct.c_int, ptr, ct.c_int]
blank = np.zeros((96, 2))


def simulate(events, memory=blank, probe=False):
    m = memory.copy()
    rows = sorted((round(t*3)+j, x, a) for t, x, a in events for j in range(6))
    t, x, a = map(np.array, zip(*rows))
    t, x = t.astype('i'), x.astype('i')
    a = a.astype(float)
    start = int(t[-1])+1
    trace = np.zeros((180, 4))
    end = 180 if probe else start+1500
    last = run(m.ctypes.data, len(t), t.ctypes.data, x.ctypes.data, a.ctypes.data,
               end, trace.ctypes.data if probe else None, 0)
    if not probe:
        # Empty queues imply exact equality at 500 ms, 2 s and after clearing.
        assert last < end-1, 'nonquiet trial: need explicit silent twins'
    return m, trace, (last-start+1)/3


def probe(m):
    return np.array([simulate([(0, x, 1)], m, True)[1] for x in range(0, 96, 24)])


def response(trace, silent=0):
    return (trace-silent).sum(axis=-2)/3


def margins(r, base, rev):
    x, y, z, w = (1, 0, 2, 3) if rev else (0, 1, 3, 2)
    return r[..., x, y, None]-np.stack([base[..., x, y], r[..., x, z],
                                        r[..., w, y], r[..., y, x]], -1)


def checks():
    p = probe(blank)
    b = response(p)
    assert np.allclose(margins(b, b, False), 0)
    assert np.allclose(margins(2*b, b, False)[1:], 0)
    echo = np.exp(-np.arange(180)[:, None]/30)
    assert np.allclose(response(p+echo, echo), b)
    interaction = p.copy()
    interaction[0, :, 1] *= 1+echo[:, 0]
    assert (margins(response(interaction+echo, echo), b, False)>0).all()
    assert np.allclose(margins(response(p), b, False), 0)
    a, d = (0, 0, 1), (12, 24, 1)
    ma, _, tail = simulate([a])
    assert tail == 39
    events = next(schedule(0, 12, ""))
    m = simulate(events)[0]
    for sign, shift in [(1, 7), (-1, 0)]:
        transformed = [(t, (shift+sign*x)%96, a) for t, x, a in events]
        actual = simulate(transformed)[0]
        assert np.array_equal(actual[(shift+sign*np.arange(96))%96, ::sign], m)
    for lag in (12, 16):
        pair = simulate([a, (lag, 24, 1)])[0]
        excess = pair-ma-simulate([d])[0]
        ix = np.flatnonzero(excess[:, 0]>1e-10)
        print(lag, tail, ix, excess[ix, 0], margins(response(probe(pair)), b, False))
        assert np.array_equal(ix, np.arange(14, 17)+(lag-12)*3//4)
        assert np.allclose(excess[:, 1], 0)


def schedule(seed, lag, noise):
    rng = np.random.default_rng(seed)
    onset = np.r_[0, np.cumsum(rng.uniform(240, 320, 63))]
    u, c, d = rng.uniform(0, 160, (3, 64))
    shift = rng.integers(1, 64)
    perturb = np.random.default_rng([seed, 1])
    jitter = perturb.uniform(-1, 1, (4, 64))*('t' in noise)
    amp = 1+perturb.uniform(-.05, .05, (4, 64))*('a' in noise)
    for rev in (False, True):
        for shuffle in (False, True):
            times = np.array([u, np.roll(u, shift*shuffle)+lag, d+lag, c])+onset+2+jitter
            yield [(times[i,j], 24*(i^rev if i<2 else i), amp[i,j])
                   for j in range(64) for i in range(4)]


def trial(seed, lag, noise, full):
    records = []
    for events in schedule(seed, lag, noise):
        states = [(blank, 0)] if full else []
        for k in ([8, 32, 64] if full else [64]):
            m, _, tail = simulate(events[:4*k])
            states.append((m, tail))
        if full:
            for offset, invert in [(0, False), (0, True), (12, False), (12, True)]:
                reset = m.copy()
                reset[(((np.arange(96)-offset+2)%24<5) != invert)] = 0
                states.append((reset, tail))
            for first in (14, 7):
                reset = m.copy()
                ix = np.arange(first, first+3)
                reset[24-ix if len(records)>=2 else ix] = 0
                states.append((reset, tail))
        records.append([(m, tail, probe(m)) for m, tail in states])
    return records


def report(traces):
    r = response(traces)
    base = np.broadcast_to(response(probe(blank)), r[:, 0].shape)
    scores = []
    for i in (0, 2):
        raw, shuffled = [margins(r[:, j], base, i) for j in (i, i+1)]
        scores.append(np.concatenate([raw, raw-shuffled], -1))
    s = np.stack(scores, 2)
    n = len(s)
    counts = np.random.default_rng(900).multinomial(n, np.full(n, 1/n), 50000)
    final = s[:, min(3, s.shape[1]-1)].reshape(n, 16)
    lower = np.quantile(counts@final/n, .05/48, axis=0)
    print('means by stage and order', s.mean(0).round(6), 'lower', lower.round(6))
    return s, lower


def batch(seeds, name, lag=12, noise='', full=True):
    data = [trial(i, lag, noise, full) for i in seeds]
    m, tail, traces = [np.array([[[row[i] for row in arm] for arm in seed]
                                 for seed in data]) for i in range(3)]
    print(name, 'max tail', tail.max())
    scores, lower = report(traces)
    Path('results').mkdir(exist_ok=True)
    np.savez_compressed('results/'+name, memory=m, tail=tail, traces=traces,
                        silent=np.zeros_like(traces), scores=scores, lower=lower)


if __name__ == '__main__':
    import sys
    checks()
    if 'explore' in sys.argv:
        batch(range(32), 'explore')
    if 'stress' in sys.argv:
        for lag in range(0, 37, 3):
            batch(range(32), f'lag{lag}', lag, full=False)
        for noise in ['a', 't', 'at']:
            batch(range(32), noise, noise=noise, full=False)
    if 'confirm' in sys.argv:
        batch(range(1000, 1128), 'confirm')
