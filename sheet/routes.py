"""Delay at one set of perimeter inputs, probe between other perimeter points."""
from echoes import np,Sheet,X,Y,out,batch
from chain import advance
north=(X==40)&(Y==0)
south=(X==40)&(Y==80)
tests=[(601,.005),(613,.005),(631,.0025)]
rows_y=(28,40,52)


def pair(s,lag,record=False):
    first,second=(north,south) if lag>=0 else (south,north)
    s.strike(first)
    frames=[]
    for i in range(round(22/s.dt)):
        if i==round(abs(lag)/s.dt):
            s.strike(second)
        advance(s)
        if record and (i+1)%round(.1/s.dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        if i>=round(abs(lag)/s.dt) and not s.flame.any():
            break
    assert not s.flame.any()
    while np.min(s.energy)<1:
        s.energy+=.144*s.dt/.8*(s.rng.random(s.q.shape)<.8)
        np.minimum(s.energy,1,out=s.energy)
    return frames


def query(q,y,seed,dt,record=False,erase_edges=False):
    s=Sheet(seed=seed+120000+y,dt=dt)
    s.q[:]=q
    if erase_edges:
        s.q[(X<9)|(X>71)]=.30
    left=(X==0)&(Y==y)
    right=(X==80)&(Y==y)
    source=s.q[y,0]
    s.strike(left)
    crossing=None
    frames=[]
    before=np.zeros_like(left)
    count=np.zeros_like(X)
    for i in range(round(25/dt)):
        if i==round(12.1/dt):
            fuel=s.energy[y,80]
            target=s.q[y,80]
            assert s.strike(right).any()
        fired=advance(s)
        if crossing is None and fired[y,80]:
            crossing=(i+1)*dt
        new=s.flame>s.q-.02
        count+=new&~before
        before=new
        if record and (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        if i>=round(12.1/dt) and not s.flame.any():
            break
    assert not s.flame.any() and crossing is not None
    return [source,target,crossing,fuel,count[y,0],(count>=2).sum()],frames


def run(job):
    seed,dt,lag=job
    s=Sheet(seed=seed,dt=dt)
    rows=[]
    for n in ([0] if lag=='blank' else [1,4]):
        for _ in range(1 if n==1 else 3 if n==4 else 0):
            film=pair(s,lag,seed==601 and n==1)
            if film:
                np.save(out/f'train{lag}.npy',film)
        np.save(out/f'route{seed}_{lag}_{n}.npy',s.q)
        for y in rows_y:
            values,frames=query(s.q,y,seed,dt,seed==601 and n==4)
            if frames:
                np.save(out/f'route{lag}_{y}.npy',frames)
            rows.append([seed,dt,lag,n,y,*values])
    print(job,[r[-2] for r in rows],flush=True)
    return rows


if __name__=='__main__':
    batch(run,[(s,d,g) for s,d in tests for g in (-1.6,0,1.6,'blank')],'routes.csv',
          'seed dt lag pairs row q_west q_east arrival fuel west_glows area2')
