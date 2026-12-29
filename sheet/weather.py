"""One continuous life, no resets, followed by quiet."""
from chain import np,Sheet,advance
from pathlib import Path
import csv

out=Path('results/weather')
out.mkdir(parents=True,exist_ok=True)
xy=[(6,13),(53,18),(14,53),(41,5),(56,48),(9,35),(26,8),(33,56),
    (20,24),(45,32),(22,42),(36,19)]
duration=1200
tests=[(1601,.01),(1607,.01),(1613,.005)]
Y,X=np.indices((61,61))
masks=[(X==x)&(Y==y) for x,y in xy]


def events(seed,shift):
    rng=np.random.default_rng(seed+22000)
    ticks=rng.integers(0,duration*100,(12,200))
    for j in range(4):
        k=2*j+1
        lag=[0,50,100,150][j]
        ticks[k,:160]=(ticks[k-1,:160]+lag+rng.integers(-12,13,160))%(100*duration)
        if shift:
            ticks[k]=(ticks[k]+100*[137,311,457,521][j])%(100*duration)
    return sorted((int(t),k) for k,ts in enumerate(ticks) for t in ts)


def run(seed,dt,mode):
    name=f'{mode}_{seed}'
    s=Sheet(61,seed,dt)
    stream=events(seed,mode=='shift')
    p=0
    shots=[]
    frames=[]
    snaps=[]
    scale=round(.01/dt)
    stop=round(duration/dt)
    limit=round((duration+60)/dt)
    prev=np.zeros_like(X,bool)
    onsets=np.zeros_like(X)
    with open('weather_'+name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seconds offered accepted mean_q sd_q at_floor unchanged emitting onsets'.split())
        for i in range(limit):
            while p<len(stream) and stream[p][0]*scale==i:
                t,k=stream[p]
                shots.append((t,k,int(s.strike(masks[k]).any())))
                p+=1
            advance(s)
            active=s.flame>s.q-.02
            onsets+=active & ~prev
            prev=active
            if (i+1)%(10*scale)==0 and seed==1601:
                frames.append(np.stack((s.flame*450,(.30-s.q)*3000)).clip(0,255).astype('uint8'))
            if (i+1)%(100*scale)==0:
                sec=(i+1)//(100*scale)
                w.writerow([sec,p,sum(x[2] for x in shots),s.q.mean(),s.q.std(),
                            (s.q==.22).sum(),(s.q==.30).sum(),active.sum(),onsets.sum()])
                if sec%60==0:
                    snaps.append(s.q.copy())
                    f.flush()
                if sec%300==0 or sec==60:
                    print(name,sec,p,round(s.q.mean(),4),(s.q==.22).sum(),flush=True)
            if i>=stop and not s.flame.any():
                break
    assert len(shots)==2400
    np.savez(out/f'{name}.npz',frames=frames,shots=shots,snaps=snaps,q=s.q,
             onsets=onsets,tail=(i+1-stop)*dt,active=bool(s.flame.any()))
    print(name,'end',(i+1-stop)*dt,bool(s.flame.any()),flush=True)


if __name__=='__main__':
    for seed,dt in tests:
        for mode in ('mixed','shift'):
            run(seed,dt,mode)
