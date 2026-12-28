"""Matched trials. Only the observer keeps histories or compares locations."""
import csv
import sys
import numpy as np
from medium import Sheet


def trial(name, seed, dt, record=False):
    s = Sheet(seed=seed, dt=dt)
    y, x = np.indices(s.q.shape)
    if name == 'disc':
        s.q[(x-40)**2 + (y-40)**2 <= 15**2] = .38
    source = {'left': x == 4, 'right': x == 76, 'both': (x == 4) | (x == 76),
              'disc': x == 4}[name]
    hits = s.strike(source).astype(int)
    arrival = np.where(source, 0., np.inf)
    peak = np.zeros_like(s.q)
    hottest = peak.copy()
    crossing = peak.copy()
    emission = peak.copy()
    frames = []
    for i in range(1, round(8/dt)+1):
        below = s.flame < s.q
        fired, light = s.step()
        starts = below & (s.flame >= s.q) & (emission == 0)
        emission[starts] = light[starts]
        first = fired & np.isinf(arrival)
        crossing[first] = light[first]
        arrival[first] = i*dt
        hits += fired
        np.maximum(peak, light, out=peak)
        np.maximum(hottest, s.flame, out=hottest)
        if record and i % round(.08/dt) == 0:
            frames.append(s.flame.copy())
    return dict(arrival=arrival, hits=hits, peak=peak, flame=hottest, crossing=crossing, emission=emission, frames=frames)


def measure(seed, dt, record=False):
    trials = {key: trial(key, seed, dt, record) for key in ('left','disc','right','both')}
    a, d, b, both = trials.values()
    delay = d['arrival'][:, 60] - a['arrival'][:, 60]
    line = np.s_[10:71, 40]

    def ratio(key):
        reference = np.maximum(a[key][line], b[key][line])
        return np.median(both[key][line] / reference)

    single = np.maximum(a['emission'][line], b['emission'][line])
    assert np.all(single > 0) and np.all(both['emission'][line] > 0)
    row = dict(emission_ratio=ratio('emission'),
               single_p95=np.percentile(single, 95),
               both_p05=np.percentile(both['emission'][line], 5), seed=seed, dt=dt, centre_delay=delay[40], flank_delay=delay[10],
               crossing_ratio=ratio('crossing'), light_ratio=ratio('peak'), flame_ratio=ratio('flame'),
               probe_min=both['hits'][10:71, [20, 60]].min(),
               probe_max=both['hits'][10:71, [20, 60]].max(),
               min_reach=min(np.isfinite(t['arrival']).sum() for t in trials.values()))
    return row, trials


if __name__ == '__main__':
    writer = None
    for seed, dt in [(11, .005)] + [(s, h) for s in (23,47,91,101,137) for h in (.005,.0025)]:
        row, _ = measure(seed, dt)
        if writer is None:
            writer = csv.DictWriter(sys.stdout, fieldnames=row, lineterminator='\n')
            writer.writeheader()
        writer.writerow(row)
        sys.stdout.flush()
