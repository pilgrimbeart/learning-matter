"""Intervene on q and replay the matched A-only probe."""
import numpy as np
from lens import OUT, probe
import csv

patch = np.s_[30:51,38:43]
target = np.s_[39:42,61:64]


def check(seed, dt, sign):
    d = np.load(OUT/f'{seed}_{sign}_0.npz')
    q = d['q'].copy()
    drive = .01 * np.maximum(d['light']-4.5,0)
    blank = .01 * np.maximum(d['reset_light']-4.5,0)
    possible = np.abs(np.clip(q+sign*drive,.22,.38)-q)
    q[:,38:43] = .30
    replay = probe(q,seed,dt,False)
    return dict(seed=seed,sign=sign, drive=drive[patch].mean(), reset_drive=blank[patch].mean(),
                possible=possible[patch].mean(), B_shift=(d['time']-d['reset_time'])[target].mean(),
                erased_shift=(replay['time']-d['reset_time'])[target].mean())


if __name__ == '__main__':
    with open('lens_check.csv','w') as f:
        writer=None
        for seed,dt in [(11,.005),(23,.005),(47,.0025)]:
            for sign in [1,-1]:
                r = check(seed,dt,sign)
                if writer is None:
                    writer=csv.DictWriter(f, fieldnames=r, lineterminator='\n')
                    writer.writeheader()
                writer.writerow(r)
