"""One-way local contacts between otherwise independent sheets."""
import csv
from concurrent.futures import ProcessPoolExecutor
from compass import np, X, Y, Sheet, OUT, episode, point

jobs = [(11,.005,0),(11,.005,90),(11,.005,-1),
        (73,.005,0),(73,.005,90),(73,.005,-1),
        (97,.0025,0),(97,.0025,90),(97,.0025,-1),
        (131,.005,45),(131,.005,135),(131,.005,-1),
        (157,.005,45),(157,.005,135),(157,.005,-1),
        (199,.0025,45),(199,.0025,135),(199,.0025,-1)]
out = OUT/'relay'
out.mkdir(exist_ok=True)
yy,xx = np.indices((41,41))-20
far = np.hypot(xx,yy)>=15


def train(seed,dt,axis):
    s = Sheet(seed=seed,dt=dt)
    if axis>=0:
        for _ in range(4):
            episode(s,-1,source=point(axis)|point(axis+180),with_b=False)
    return s.q


def deliver(events,seed,dt,width,film):
    r = Sheet(size=41,seed=seed+50000,dt=dt)
    times = {}
    for i,y,x,value in events:
        if max(abs(x),abs(y))<=width//2 and value>4.5:
            times.setdefault(i,[]).append((y+20,x+20))
    arrival = None
    frames = []
    for i in range(round(4/dt)):
        if i in times:
            mask = np.zeros_like(far)
            mask[tuple(zip(*times[i]))] = True
            r.strike(mask)
        if times and i>=min(times):
            fired,_ = r.step()
            if arrival is None and fired[far].any():
                arrival = (i+1)*dt
        if film and (i+1)%round(.08/dt)==0:
            frames.append(r.flame.astype('float32'))
    return arrival,frames


def run(job):
    seed,dt,axis = job
    q = train(*job)
    np.save(out/f'q{seed}_{axis}.npy',q)
    rows = []
    for a in range(0 if seed<100 else 45,360,90):
        film = seed==11 and a==180
        noise = seed+40000+a
        s = Sheet(seed=noise,dt=dt)
        s.q[:] = q
        seen = s.strike(point(a))
        events,frames = [],[]
        repeats = 0
        for i in range(round((14 if film else 4)/dt)):
            low = s.flame<.30
            fired,light = s.step()
            repeats += (seen & fired).sum()
            seen |= fired
            rise = (low & (s.flame>=.30))[36:45,36:45]
            if rise.any():
                for y,x in zip(*np.where(rise)):
                    events.append((i,y-4,x-4,light[y+36,x+36]))
            if film and (i+1)%round(.08/dt)==0 and i<round(4/dt):
                frames.append(s.flame.astype('float32'))
            if film and not s.flame.any():
                break
        if film:
            assert not s.flame.any() and seen.all()
        assert len(events)==81
        key = out/f'{seed}_{axis}_{a}'
        np.save(str(key)+'.npy',events)
        for width in [1,3]:
            arrival,movie = deliver(events,noise,dt,width,film)
            if film:
                np.savez(f'{key}_{width}.npz',source=frames,receiver=movie)
            rows.append([seed,dt,axis,a,width,repeats,(i+1)*dt,arrival])
    print(seed,axis,flush=True)
    return rows


if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool, open('relay.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','dt','axis','probe','width','repeats','duration','arrival'])
        for rows in pool.map(run,jobs):
            writer.writerows(rows)
            f.flush()
