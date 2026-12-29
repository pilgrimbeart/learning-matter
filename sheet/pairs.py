"""Equal input counts. Observe what pairing leaves behind."""
from pathlib import Path
import csv
from chain import Sheet, X, Y, np, advance

out = Path('results/pairs')
out.mkdir(exist_ok=True)
corners = dict(A=(18,18), B=(62,18), C=(18,62), D=(62,62))
sites = dict(N=(40,6), NE=(64,16), E=(74,40), SE=(64,64),
             S=(40,74), SW=(16,64), W=(6,40), NW=(16,16), **corners)
pairs = dict(blank=[], rows=['AB','CD'], columns=['AC','BD'],
             diagonals=['AD','BC'], separate=list('ABCD'))
points = dict(M=(40,40), **corners)
tests = [(101,.005),(127,.005),(163,.0025)]


def pulse(s,letters,film):
    assert not s.flame.any() and np.min(s.energy)==1
    for letter in letters:
        x,y = points[letter]
        assert s.strike((X==x)&(Y==y)).any()
    first = np.full(X.shape,np.inf)
    frames = []
    for i in range(round(15/s.dt)):
        advance(s)
        hot = s.flame > s.q-.02
        first[hot & np.isinf(first)] = (i+1)*s.dt
        if film and (i+1)%round(.1/s.dt)==0:
            frames.append(np.stack((s.flame*450,(.30-s.q)*3000)).clip(0,255).astype('uint8'))
        if not s.flame.any():
            break
    assert not s.flame.any()
    return [round(first[y,x],5) for x,y in sites.values()],np.asarray(frames)


def run(seed,dt,name,writer):
    q = np.full(X.shape,.30)
    film = seed==101
    for j,letters in enumerate(pairs[name]*2):
        s = Sheet(seed=seed+1000*j,dt=dt)
        s.q[:] = q
        _,frames = pulse(s,letters,film)
        q = s.q.copy()
        if film:
            np.save(out/f'{name}_{j}.npy',frames)
    np.save(out/f'{name}_{seed}_q.npy',q)
    for probe in ['M','A']:
        s = Sheet(seed=seed+50000,dt=dt)
        s.q[:] = q
        times,frames = pulse(s,probe,film)
        assert np.isfinite(times).all()
        writer.writerow([seed,dt,name,probe,*times])
        if film:
            np.save(out/f'{name}_{probe}.npy',frames)
        print(seed,name,probe,times,flush=True)


if __name__=='__main__':
    with open('pairs.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','dt','history','probe',*sites])
        for seed,dt in tests:
            for name in pairs:
                run(seed,dt,name,writer)
                f.flush()
