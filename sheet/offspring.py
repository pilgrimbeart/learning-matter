"""One collision, oblique illumination, natural recovery. Run from sheet/."""
from seed import Sheet,advance,np,csv,Path,X,Y,left,right
from scipy.ndimage import maximum_filter
import copy
out=Path('results/offspring')
out.mkdir(exist_ok=True,parents=True)
tests=[(s,10,15) for s in range(2801,2807)]+[(s,5,15) for s in (2801,2802)]+[(2801,10,19)]
source=(X==8)&(Y==8)
probe=(X==20)&(Y==3)

def masks(q):
    original=q<.30
    far=~maximum_filter(original,size=13,mode='constant')
    return dict(new=~original,far=far,right=(X>26)&~original)

def pulse(s,mask,learn=True,gap=15,film=None):
    assert not s.flame.any() and s.energy.min()==1
    assert s.strike(mask).sum()==mask.sum()
    z=np.zeros_like(X)
    ms=round(s.dt*1000)
    for i in range(1,gap*1000//ms+1):
        advance(s) if learn else s.step()
        z[(z==0)&(s.flame>s.q-.02)]=i*ms
        if film is not None and i*ms%100==0:
            film.append(np.stack([s.flame,s.energy,s.q]).astype('float32'))
        if not s.flame.any():break
    assert not s.flame.any()
    # With no flame only Bernoulli refills remain. Aggregate the identical
    # increments until the next tap. The next wave uses its own seed.
    remain=gap*1000//ms-i
    while remain:
        n=min(remain,100//ms if film is not None else remain)
        s.energy[:]=np.minimum(1,s.energy+s.rng.binomial(n,.8,X.shape)*(.144*s.dt/.8))
        if film is not None:film.append(np.stack([s.flame,s.energy,s.q]).astype('float32'))
        remain-=n
    assert s.energy.min()==1
    return z

def run(seed,ms,gap,w,f):
    tag=f'{seed}_{ms}_{gap}'
    a=Sheet(41,seed,ms/1000)
    show=tag=='2801_10_15'
    collision=[] if show else None
    pulse(a,left|right,gap=gap,film=collision)
    arms=[a,copy.deepcopy(a),Sheet(41,seed,ms/1000)]
    initial=a.q.copy()
    regions=masks(initial)
    maps=[]
    films={}
    if show:films['collision']=collision
    for n in range(33):
        if n:
            for j,s in enumerate(arms):
                s.rng=np.random.default_rng(seed*1000+n)
                film=[] if show and n in (1,32) else None
                pulse(s,source,j!=1,gap,film)
                if film is not None:films[f'w{n}_{j}']=film
        assert np.array_equal(arms[1].q,initial)
        maps.append(np.stack([s.q for s in arms]))
        d=arms[2].q-a.q
        for name,m in regions.items():
            if not m.any():
                w.writerow([seed,ms,gap,n,name,0,0,"","","",0])
                continue
            w.writerow([seed,ms,gap,n,name,m.sum(),(abs(d[m])>=.001).sum(),d[m].mean(),abs(d[m]).mean(),abs(d[m]).max(),(a.q[m]==.22).sum()])
        if n%8==0:
            f.flush()
            print(tag,n,[(k,int(m.sum()),int((abs(d[m])>=.001).sum())) for k,m in regions.items()],flush=True)
    np.savez_compressed(out/tag,maps=maps,**films)

if __name__=='__main__':
    with open('offspring.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms gap wave region sites changed signed absolute peak floor'.split())
        for test in tests:run(*test,w,f)
