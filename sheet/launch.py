"""One strike of varying amplitude in the same medium."""
import csv
import sys
import numpy as np
from medium import Sheet


def launch(seed, dt, strength, record=False):
    s = Sheet(seed=seed, dt=dt)
    s.flame[:, 4] = strength
    arrival = np.full(s.q.shape, np.inf)
    frames = []
    for i in range(1, round(7/dt)+1):
        fired, _ = s.step()
        arrival[fired & np.isinf(arrival)] = i*dt
        if record and i % round(.08/dt) == 0:
            frames.append(s.flame.copy())
    times = np.median(arrival[10:71, [20, 44, 68]], axis=0)
    assert np.isfinite(times).all()
    return [seed, dt, strength, *times, *(24/np.diff(times))], frames


if __name__ == '__main__':
    writer = csv.writer(sys.stdout, lineterminator='\n')
    writer.writerow('seed dt strength t20 t44 t68 speed1 speed2'.split())
    for seed, dt in [(11, .005)] + [(s,h) for s in (23,47,91) for h in (.005,.0025)]:
        for strength in (.12,.24,.36):
            writer.writerow(launch(seed, dt, strength)[0])
            sys.stdout.flush()
