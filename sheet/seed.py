"""One collision. Then identical isolated waves from one of three directions."""
from pathlib import Path
import csv
from chain import Sheet,advance,np

out=Path('results/seed')
out.mkdir(parents=True,exist_ok=True)
Y,X=np.indices((41,41))
left=(X==8)&(Y==20)
right=(X==32)&(Y==20)
sources={'along':(20,3),'across':(3,20),'diagonal':(8,8)}
tests=[(1701,10),(1723,10),(1701,5)]
bands=[(abs(X-20)<=1),(abs(X-20)>=2)&(abs(X-20)<=5),
       (abs(X-20)>=6)&(abs(X-20)<=12)]


def wave(s,mask,target=None,film=None):
    s.energy.fill(1)
    s.flame.fill(0)
    assert s.strike(mask).sum()==mask.sum()
    arrival=None
    for i in range(round(6/s.dt)):
        advance(s)
        if target and arrival is None and s.flame[target]>s.q[target]-.02:
            arrival=(i+1)*s.dt
        if film is not None and (i+1)%round(.05/s.dt)==0:
            film.append((s.flame*450).clip(0,255).astype('uint8'))
        if not s.flame.any():
            break
    assert not s.flame.any()
    return arrival


def run(seed,ms,w):
    dt=ms/1000
    record=(seed,ms)==tests[0]
    for history,taps in [('together',[left|right]),('apart',[left,right]),('fresh',[])]:
        initial=Sheet(41,seed,dt)
        for mask in taps:
            wave(initial,mask)
        for direction,(x,y) in sources.items():
            s=Sheet(41,seed+10000,dt)
            s.q[:]=initial.q
            maps=[s.q.copy()]
            frames=[]
            for n in range(33):
                arrival=''
                if n:
                    # Synchronise random draws even when one wave ends sooner.
                    s.rng=np.random.default_rng(seed+10000+n)
                    film=[] if record and n in (1,32) else None
                    arrival=wave(s,(X==x)&(Y==y),(40-y,40-x),film)
                    assert arrival is not None
                    if film is not None:
                        frames.append(film+[np.zeros_like(X,dtype='uint8')]*(120-len(film)))
                    maps.append(s.q.copy())
                loss=.30-s.q
                means=[loss[b&(Y>=6)&(Y<=34)].mean() for b in bands]
                w.writerow([seed,ms,history,direction,n,arrival,*means,loss.mean(),(s.q==.22).sum()])
            np.savez(out/f'{seed}_{ms}_{history}_{direction}.npz',maps=maps,frames=frames)
            print(seed,ms,history,direction,np.round(means,4),arrival,flush=True)


if __name__=='__main__':
    with open('seed.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('seed ms history direction wave arrival_s line near far whole floor'.split())
        for test in tests:
            run(*test,writer)
            f.flush()
