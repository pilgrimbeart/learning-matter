"""Unstructured stimulation. Coupled random numbers across rates and controls."""
from echoes import Sheet,X,Y,np,mid,out,batch
from chain import advance
tests=[(901,.005),(907,.005),(929,.0025)]
amounts=(12,96,480)


def schedule(seed,dt,n):
    rng=np.random.default_rng(seed+130000)
    times=rng.integers(0,round(96/dt),size=480)
    xy=rng.integers(0,81,size=(480,2))
    hits={}
    for t,(x,y) in zip(times[:n],xy[:n]):
        hits.setdefault(int(t),[]).append((int(x),int(y)))
    return hits


def probe(q,seed,dt):
    p=Sheet(seed=seed+140000,dt=dt)
    p.q[:]=q
    p.strike(mid)
    a=np.full_like(q,np.inf)
    for i in range(round(9/dt)):
        fired,_=p.step()
        a[fired&np.isinf(a)]=(i+1)*dt
        if not p.flame.any():
            break
    return a[(abs(np.hypot(X-40,Y-40)-34)<.5)].mean()


def run(job):
    seed,dt,n,live=job
    s=Sheet(seed=seed,dt=dt)
    hits=schedule(seed,dt,n)
    last=round(96/dt)
    onset=0
    accepted=0
    prev=np.zeros_like(mid)
    frames=[]
    grid=[]
    count=np.zeros_like(X)
    after=np.zeros_like(X)
    for i in range(round(141/dt)):
        for x,y in hits.get(i,[]):
            accepted+=int(s.strike((X==x)&(Y==y)).any())
        if live:
            advance(s)
        else:
            s.step()
        glow=s.flame>s.q-.02
        count+=glow&~prev
        if i>=last+round(12/dt):
            after+=glow&~prev
        prev=glow
        if i+1==last:
            onset=(.30-s.q).sum()
        if (i+1)%round(.2/dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
            if seed==901 and live:
                grid.append(np.rint((.30-s.q)*3000).astype('uint8'))
        if i>=last and not s.flame.any():
            break
    np.savez(out/f'rain{seed}_{n}_{live}.npz',frames=frames,grid=grid,q=s.q,count=count)
    row=[seed,dt,n,live,accepted,round((i+1)*dt-96,4),int(s.flame.any()),count.mean(),
         int((after>0).sum()),onset,(.30-s.q).sum(),int((s.q==.22).sum()),probe(s.q,seed,dt)]
    print(row,flush=True)
    return [row]


if __name__=='__main__':
    batch(run,[(s,d,n,k) for s,d in tests for n in amounts for k in (0,1)],'rain.csv',
          'seed dt offered learning accepted tail active mean_glows late_area mark96 mark_end floor_cells time34')
