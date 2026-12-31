"""One persistent scalar. Time in ms except for the 15 s gap."""
from evidence import *
from reversal import stats
from reversal_read import compare
rules=['discount','gate','gentle']
arms=['pair','alternating','single']
def wave(s,rule,axis,kind,j,seed,delay=0,film=None,read_axis=None):
    assert not s.flame.any() and s.energy.min()==1
    s.rng=np.random.default_rng(seed)
    ms=round(1000*s.dt)
    a=left.T if axis else left
    b=fronts[axis]&~a
    if read_axis is not None:
        mask=(Y==3)&(X==20) if read_axis==0 else (X==3)&(Y==20)
        detector=(37,20) if read_axis==0 else (20,37)
        arrival=0
    elif kind=='pair':
        mask=a if delay else fronts[axis]
    else:
        mask=b if kind=='alternating' and j%2==0 else a
    assert s.strike(mask).sum()==mask.sum()
    for i in range(15000//ms):
        if delay and i*ms==delay and kind=='pair':assert s.strike(b).any()
        low=s.flame<.30
        _,L=s.step()
        up=low&(s.flame>=.30)
        m=.30-s.q[up]
        d=L[up]-4.5
        loss={'discount':.25,'gate':0,'gentle':.05,'flat':.05}[rule]
        retain=.95 if rule=='flat' else np.where(d>=0,.75,1-loss)
        s.q[up]=.30-np.clip(retain*m+.01*np.maximum(d,0),0,.08)
        if read_axis is not None and not arrival and s.flame[detector]>s.q[detector]-.02:arrival=(i+1)*ms
        if film is not None and (i+1)*ms%100==0:film.append(np.stack([s.flame,s.energy,s.q]))
        if not s.flame.any():break
    assert not s.flame.any()
    n=15000//ms-i-1
    # Sample quiet recovery up to each movie frame or the next launch.
    stride=100//ms
    while n:
        steps=n if film is None else min(n,stride-(15000//ms-n)%stride)
        s.energy[:]=np.minimum(1,s.energy+s.rng.binomial(steps,.8,X.shape)*(.144*s.dt/.8))
        n-=steps
        if film is not None:film.append(np.stack([s.flame,s.energy,s.q]))
    assert s.energy.min()==1
    if read_axis is not None:
        assert arrival>0
        return arrival

def branch(s,rule,t,kind,n=12,delay=0):
    seed,ms,first=t
    hist=[s.q.copy()]
    for j in range(1,n+1):
        wave(s,rule,1-first,kind,j,seed*1000+12+j,delay)
        hist.append(s.q.copy())
    return np.array(hist)

def train(rule,t):
    seed,ms,first=t
    s=Sheet(41,seed,ms/1000)
    for i in range(1,13):wave(s,rule,first,'pair',i,seed*1000+i)
    return s.q.copy()

def tag(t,rule,kind,delay):
    return '_'.join(map(str,(*t,rule,kind,delay)))

def trial(w,t,rule,kind,delay,n,q):
    seed,ms,first=t
    s=Sheet(41,seed,ms/1000)
    s.q[:]=q
    hist=branch(s,rule,t,kind,n,delay)
    np.save(out/tag(t,rule,kind,delay),hist)
    initial=stats(q,first)[0]
    for j,m in enumerate(hist):
        old,new,background,floor,_,_=stats(m,first)
        lag=''
        if j in (0,4,12,24):
            a,b=compare(m,first,seed*1000+501,ms)
            lag=b-a
        w.writerow([*t,rule,kind,delay,j,old,new,old/initial,background,floor,lag])

def series(name,jobs):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first rule kind delay n old new retained background floor old_lead_ms'.split())
        for t,rule,plans in jobs:
            q=train(rule,t)
            for kind,delay,n in plans:
                trial(w,t,rule,kind,delay,n,q)
                f.flush()
                print(t,rule,kind,delay,flush=True)
if __name__=='__main__':
    series('selective_pilot',[((3201,10,0),rule,[(a,0,12) for a in arms]) for rule in rules])
