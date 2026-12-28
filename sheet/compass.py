"""Probe independent copies of each trained sheet. Angles clockwise from east."""
from concurrent.futures import ProcessPoolExecutor
import csv
import numpy as np
from lens import Sheet, X, Y, episode, OUT

disk = np.hypot(X-40,Y-40) <= 10
angles = np.arange(16)*22.5
axes = [0,45,90,135]
extra = [22.5,67.5,112.5,157.5]
trials = [(11,.005),(73,.005),(97,.0025)]


def point(a):
    t = np.radians(a)
    return (X == 40+round(22*np.cos(t))) & (Y == 40+round(22*np.sin(t)))


def scan(job):
    seed,dt,axis = job
    s = Sheet(seed=seed,dt=dt)
    if axis >= 0:
        pair = point(axis) | point(axis+180)
        for _ in range(4):
            episode(s,-1,source=pair,with_b=False)
    q = s.q.copy()
    rows = []
    movies = []
    for k,a in enumerate(angles):
        p = Sheet(seed=seed+30000+k,dt=dt)
        p.q[:] = q
        p.strike(point(a))
        seen = np.zeros_like(disk)
        change = np.zeros_like(q)
        film = []
        for i in range(round(8/dt)):
            below = p.flame < .30
            _,light = p.step()
            rise = below & (p.flame >= .30) & ~seen
            change[rise] = np.minimum(q[rise]-.22,.01*np.maximum(light[rise]-4.5,0))
            seen |= rise
            if seed == 11 and (i+1)%40 == 0 and i < 600:
                film.append(p.flame.astype('float32'))
            if (i+1)%40 == 0 and (i+1)*dt >= 3 and seen[disk].all():
                break
        assert seen[disk].all()
        rows.append((seed,dt,axis,a,change[disk].mean()))
        movies.append(film)
    if seed == 11:
        np.savez(OUT/f'sweep{axis}.npz',q=q,flame=np.array(movies))
    print(seed,axis,flush=True)
    return rows


if __name__ == '__main__':
    import sys
    second = "--intermediate" in sys.argv
    with ProcessPoolExecutor(5) as pool, open("intermediate.csv" if second else "compass.csv",'w') as f:
        writer = csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','dt','axis','probe','possible'])
        for rows in pool.map(scan, [(s,d,a) for s,d in trials for a in (extra if second else [-1]+axes)]):
            writer.writerows(rows)
            f.flush()
