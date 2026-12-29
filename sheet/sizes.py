"""Scaling test. Change the supplied geometry and test delay, never cell constants."""
from echoes import Sheet,out,batch,np
from chain import advance
from confirm import cases

tests=[(953,.005),(967,.005),(983,.0025)]


def settled(s):
    while s.energy.min()<1:
        s.energy+=.144*s.dt/.8*(s.rng.random(s.q.shape)<.8)
        np.minimum(s.energy,1,out=s.energy)


def run(job):
    n,seed,dt,name=job
    y,x=np.indices((n,n))
    end=n-1
    centre=end//2
    north=(x==centre)&(y==0)
    south=(x==centre)&(y==end)
    lag,expected=cases[name]
    rows=np.rint(np.array([.35,.65])*end).astype(int)
    s=Sheet(n,seed,dt)
    gap=0 if lag is None else round(abs(lag)*end/80/dt)
    for rep in range(8 if lag is None else 4):
        s.strike((north if rep%2==0 else south) if lag is None else (north if lag>=0 else south))
        for i in range(round(22/dt)):
            if lag is not None and i==gap:
                s.strike(south if lag>=0 else north)
            advance(s)
            if i>=gap and not s.flame.any():
                break
        assert not s.flame.any()
        settled(s)
    results=[]
    for mode,delay in [('fixed',12.1),('scaled',12.1+(n-81)/12.3)]:
        p=Sheet(n,seed+170000,dt=dt)
        p.q[:]=s.q
        p.strike((x==0)&(y==centre))
        first=np.full_like(p.q,np.inf)
        second=first.copy()
        frames=[]
        step=round(delay/dt)
        for i in range(round(30/dt)):
            if i==step:
                fuel=p.energy[rows,end].copy()
                target=p.q[rows,end].copy()
                assert p.strike((x==end)&np.isin(y,rows)).sum()==2
            fire=advance(p)
            if i<step:
                first[fire&np.isinf(first)]=(i+1)*dt
            else:
                second[fire&np.isinf(second)]=(i+1-step)*dt
            if seed==953 and (i+1)%round(.1/dt)==0:
                frames.append((np.minimum(1,2*p.flame)*255).astype('uint8'))
            if i>=step and not p.flame.any():
                break
        assert not p.flame.any()
        answer=''.join(c for c,r in zip('UD',rows) if second[r,end-1]<=1) or '-'
        if frames:
            np.savez(out/f'size{n}_{mode}_{name}.npz',frames=frames,q=s.q)
        results.append([n,seed,dt,name,expected,mode,step*dt,answer,*first[rows,end],*fuel,*target,*second[rows,end-1]])
    print(job,[r[7] for r in results],flush=True)
    return results


if __name__=='__main__':
    batch(run,[(n,s,d,k) for n in (61,101) for s,d in tests for k in cases],'sizes.csv',
          'size seed dt history expected mode gap side arrivalU arrivalD fuelU fuelD qU qD nearU nearD')
