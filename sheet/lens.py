"""Write with two sources, read with one. Run from sheet/."""
from pathlib import Path
import csv
import numpy as np
from scipy.ndimage import uniform_filter
from medium import Sheet

Y, X = np.indices((81,81))
A = (X == 18) & (Y == 40)
B = (X == 62) & (Y == 40)
R = np.hypot(X-62, Y-40)
INTERIOR = (np.maximum(abs(X-40),abs(Y-40)) <= 35) & (np.hypot(X-18,Y-40) >= 5)
OUT = Path('results/lens')
OUT.mkdir(parents=True,exist_ok=True)


def episode(s, sign, lag=0., film=False, with_b=True, source=A):
    """sign=0 gives an A-only probe. The observer never modifies the local rule."""
    starts = np.full_like(s.q,np.inf)
    sample = np.zeros_like(s.q)
    peak = sample.copy()
    frames = []
    da, db = round(max(-lag,0)/s.dt), round(max(lag,0)/s.dt)
    for i in range(round(14/s.dt)):
        if i == da:
            starts[s.strike(source)] = i*s.dt
        if sign and with_b and i == db:
            starts[s.strike(B)] = i*s.dt
        below = s.flame < .30
        fired, incoming = s.step()
        rise = below & (s.flame >= .30)
        if sign and rise.any():
            s.q[rise] = np.clip(s.q[rise] + sign*.01*np.maximum(0,incoming[rise]-4.5),.22,.38)
        starts[fired & np.isinf(starts)] = (i+1)*s.dt
        record = rise & (sample == 0)
        sample[record] = incoming[record]
        np.maximum(peak, incoming, out=peak)
        if film and (i+1) % round(.08/s.dt) == 0:
            frames.append(np.array([s.flame, s.q, sample],dtype='float32'))
        if i > max(da,db) and not s.flame.any():
            break
    assert not s.flame.any()
    # With no flame nothing can reignite. Advance refill alone to saturation.
    # No time-dependent external input until the next trial.
    while np.min(s.energy)<1:
        s.energy += .144 * s.dt/.8 * (s.rng.random(s.q.shape)<.8)
        np.minimum(s.energy,1,out=s.energy)
    return dict(time=starts,light=sample,peak=peak,frames=np.asarray(frames))


def probe(q, seed, dt, film):
    s = Sheet(seed=seed+10000,dt=dt)
    s.q[:] = q
    return episode(s,0,film=film)


def experiment(seed,dt,sign,dispersed=False):
    film = seed==11 and not dispersed
    s = Sheet(seed=seed,dt=dt)
    name = f'{seed}_{sign}_{int(dispersed)}'
    history = []
    for lag in ([-1.2,.6,1.2,-.6] if dispersed else [0]*4):
        resp = episode(s, sign, lag, film)
        if film:
            history.append(resp['frames'])
    trial = probe(s.q,seed,dt,film)
    baseline = probe(.30,seed,dt,film)
    if film:
        np.savez(OUT/f'movie{sign}.npz',write=np.concatenate(history),
                 read=trial['frames'],reset=baseline['frames'])
    data = dict(q=s.q)
    row = dict(seed=seed,dt=dt,sign=sign,dispersed=int(dispersed),
               changed=int((s.q!=.30).sum()),mid_q=s.q[40,40],b_q=s.q[40,62])
    for key in ['time','light','peak']:
        a,b = trial[key],baseline[key]
        assert np.isfinite(a).all() and np.isfinite(b).all()
        data[key],data['reset_'+key]=a,b
        delta = uniform_filter(a-b,3)
        if key != 'time':
            delta *= 100 / np.maximum(uniform_filter(b,3),1e-8)
        row[key+'_B'] = delta[40,62]
        row[key+'_ring'] = np.mean(delta[(R>=5)&(R<=9)])
        for label,k in [('high',1),('low',-1)]:
            y,x = np.unravel_index(np.argmax(np.where(INTERIOR,k*delta,-np.inf)),delta.shape)
            row[key+'_'+label] = delta[y,x]
            row[key+'_'+label+'_xy'] = f'{x} {y}'
    np.savez(OUT/f'{name}.npz',**data)
    return row


if __name__ == '__main__':
    with open('lens.csv','w') as f:
        writer=None
        for dispersed in [False,True]:
            for seed,dt in [(11,.005),(23,.005),(47,.0025)]:
                for sign in [1,-1]:
                    row=experiment(seed,dt,sign,dispersed)
                    if writer is None:
                        writer=csv.DictWriter(f,fieldnames=row,lineterminator='\n')
                        writer.writeheader()
                    writer.writerow(row)
                    f.flush()
