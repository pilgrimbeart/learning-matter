"""Reversal learning. Only q persists. Time in ms except for gap and half-life."""
from seed import Sheet,advance,np,csv,Path,X,Y,left,right
from math import exp,log
out=Path('results/reversal')
out.mkdir(exist_ok=True,parents=True)
fronts=[left|right,((Y==8)|(Y==32))&(X==20)]
v=(abs(X-20)<=1)&(abs(Y-20)>=4)&(abs(Y-20)<=14)
h=v.T
bg=(abs(X-20)>3)&(abs(Y-20)>3)&(abs(X-20)<=14)&(abs(Y-20)<=14)
rules=['original','signed','passive']
decay=log(2)/120
rates={'passive':decay, 'fast':-log(.75)/15}

def step(s,rule):
    if rule=='original':
        advance(s)
        return
    threshold=s.q if rule=="early" else .30
    low=s.flame<threshold
    _,light=s.step()
    up=low&(s.flame>=threshold)
    d=light[up]-4.5
    if rule in rates:
        s.q[:]=.30-(.30-s.q)*exp(-s.dt*rates[rule])
        d=np.maximum(d,0)
    elif rule in ("signed","early"):
        pass
    elif rule=="adaptive":
        d-=25*(.30-s.q[up])
    elif rule=="discount":
        d=np.maximum(d,0)-25*(.30-s.q[up])
    else:raise ValueError(rule)
    s.q[up]=np.clip(s.q[up]-.01*d,.22,.30)

def wave(s,rule,axis,draws,gap=15,film=None):
    assert s.energy.min()==1 and not s.flame.any()
    s.rng=np.random.default_rng(draws)
    mask=fronts[axis] if isinstance(axis,int) else axis
    assert s.strike(mask).sum()==mask.sum()
    ticks=round(gap/s.dt)
    frame=round(.1/s.dt)
    for i in range(1,ticks+1):
        step(s,rule)
        if film is not None and i%frame==0:
            film.append(np.stack([s.flame,s.energy,s.q]))
        if not s.flame.any():break
    assert not s.flame.any()
    # No light or flame remains. Only fuel refill and any passive decay continue.
    while i<ticks:
        n=ticks-i if film is None else min(ticks-i,frame-i%frame)
        s.energy[:]=np.minimum(1,s.energy+s.rng.binomial(n,.8,X.shape)*(.144*s.dt/.8))
        if rule in rates:s.q[:]=.30-(.30-s.q)*exp(-rates[rule]*n*s.dt)
        i+=n
        if film is not None:film.append(np.stack([s.flame,s.energy,s.q]))
    assert s.energy.min()==1

def stats(q,first):
    a,b=(v,h) if first==0 else (h,v)
    d=.30-q
    return [d[a].mean(),d[b].mean(),d[bg].mean(),(q==.22).sum(),(q<=.225).sum(),d.mean()]

def run(seed,ms,first,rule,w,gap=15):
    s=Sheet(41,seed,ms/1000)
    maps=[s.q.copy()]
    for i in range(36):
        axis=first^((i//12)%2)
        wave(s,rule,axis,seed*1000+i+1,gap)
        w.writerow([seed,ms,first,rule,gap,i+1,axis,*stats(s.q,first)])
        maps.append(s.q.copy())
    np.save(out/f'{seed}_{ms}_{first}_{rule}_{gap}',maps)

def series(name,jobs):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first rule gap lesson axis initial other background floor near_floor mean'.split())
        for job in jobs:
            run(*job,w)
            f.flush()
            print(job,flush=True)
if __name__=='__main__':
    series('reversal_variants',[(3101,10,0,r) for r in ['early','adaptive']])
    series('reversal_pilot',[(3101,10,0,r) for r in rules])
