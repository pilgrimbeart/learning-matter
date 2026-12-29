"""One continuous history per sheet. Matched exposure and perturbations."""
from routes import north,south,pair,advance
from options import X,Y,Sheet,np,out,batch,both,ys
from echoes import learn
sets=[(701,.005),(719,.005),(733,.005),(743,.005),(757,.0025)]
cases={'south':(-1.6,'U'),'together':(0,'UD'),'north':(1.6,'D'),'separate':(None,'-')}


def read(s,gap,film=False):
    dt=s.dt
    assert np.min(s.energy)==1 and not s.flame.any()
    s.strike((X==0)&(Y==40))
    first=np.full_like(s.q,np.inf)
    second=first.copy()
    t=round(gap/dt)
    frames=[]
    for i in range(round(27/dt)):
        if i==t:
            fuel=s.energy[list(ys),80].copy()
            q=s.q[list(ys),80].copy()
            assert s.strike((X==80)&both).sum()==2
        fired=advance(s)
        if i<t:
            first[fired&np.isinf(first)]=(i+1)*dt
        else:
            second[fired&np.isinf(second)]=(i+1-t)*dt
        if film and (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        if i>=t and not s.flame.any():
            break
    assert not s.flame.any()
    while np.min(s.energy)<1:
        s.energy+=.144*dt/.8*(s.rng.random(s.q.shape)<.8)
        np.minimum(s.energy,1,out=s.energy)
    side=''.join(tag for y,tag in zip(ys,'UD') if second[y,79]<=1) or '-'
    return [side,*first[list(ys),80],*fuel,*q,*second[list(ys),79],*second[list(ys),60]],frames


def run(job):
    seed,dt,condition=job
    rng=np.random.default_rng(seed+350000)
    offsets=rng.uniform(-.1,.1,4)
    delays=rng.uniform(12.,12.2,3)
    s=Sheet(seed=seed,dt=dt)
    lag,expected=cases[condition]
    film=seed==701
    for i in range(4):
        if lag is None:
            learn(s,north,1)
            learn(s,south,1)
        else:
            frames=pair(s,lag+offsets[i],film and i==0)
            if frames:
                np.save(out/f'example{condition}.npy',frames)
    rows=[]
    for k,g in enumerate(delays):
        before=s.q.copy()
        result,frames=read(s,g,film)
        if film:
            np.savez(out/f'confirm{condition}{k}.npz',frames=frames,q=before,final=s.q)
        rows.append([seed,dt,condition,expected,k+1,round(g/dt)*dt,*result])
    print(seed,condition,[r[6] for r in rows],flush=True)
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in sets for k in cases],'confirm.csv',
          'seed dt history expected read gap side arrivalU arrivalD fuelU fuelD qU qD nearU nearD farU farD')
