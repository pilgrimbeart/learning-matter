"""Oblique fronts in the unmodified sheet. Run here with python3 angles.py."""
import csv
import numpy as np
from medium import Sheet

ANGLES = (60, 90, 120, 180)
Y, X = np.indices((81, 81)) - 40
LINE = np.s_[25:56, 40]
BOX = np.s_[25:56, 25:56]


def run(mask, seed, dt, film):
    s = Sheet(seed=seed, dt=dt)
    hits = s.strike(mask).astype(int)
    arrival = np.where(mask, 0., np.inf)
    sample = np.full_like(s.q, np.nan)
    frames = []
    for i in range(1, round(6/dt)+1):
        below = s.flame < s.q
        fired, light = s.step()
        arrival[fired & (hits == 0)] = i*dt
        hits += fired
        starts = below & (s.flame >= s.q) & np.isnan(sample)
        sample[starts] = light[starts]
        if film and i % round(.08/dt) == 0:
            frames.append((s.flame.copy(), np.nan_to_num(sample)))
    return arrival, hits, sample, frames


def experiment(angle, seed, dt, film=False):
    a = np.radians(angle / 2)
    projections = [Y*np.cos(a) + sign*X*np.sin(a) for sign in (1, -1)]
    masks = [np.abs(p+28) <= .51 for p in projections]
    speed, controls = [], []
    for mask, p in zip(masks, projections):
        at, _, light, _ = run(mask, seed, dt, False)
        speed.append(1/np.polyfit(p[BOX].ravel(), at[BOX].ravel(), 1)[0])
        controls.append(light[LINE])
    at, hits, light, frames = run(masks[0] | masks[1], seed, dt, film)
    reference = np.maximum(*controls)
    assert np.isfinite(reference).all() and (reference > 0).all()
    assert np.isfinite(light[LINE]).all()
    slope = np.polyfit(Y[LINE], at[LINE], 1)[0]
    row = dict(angle=angle, seed=seed, step=dt, wave_speed=np.mean(speed),
               sweep_speed=1/slope if angle < 180 else '',
               light_ratio=np.median(light[LINE]/reference),
               single_median=np.median(reference), pair_median=np.median(light[LINE]),
               min_hits=hits[BOX].min(), max_hits=hits[BOX].max())
    return row, frames


if __name__ == '__main__':
    from pathlib import Path
    Path('results').mkdir(exist_ok=True)
    with open('angles.csv','w') as f:
        writer = None
        for seed, dt in [(11,.005),(23,.005),(47,.0025)]:
            for angle in ANGLES:
                row, frames = experiment(angle, seed, dt, seed == 11)
                if frames:
                    np.save(f'results/{angle}.npy',np.array(frames, dtype='float32'))
                if writer is None:
                    writer = csv.DictWriter(f, fieldnames=row, lineterminator='\n')
                    writer.writeheader()
                writer.writerow(row)
                f.flush()
