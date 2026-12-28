"""Small tests of the existing rules. Run from sheet/."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from lens import X,Y,episode,Sheet,np,csv
out=Path('results/play_q')
out.mkdir(exist_ok=True)
trials=[(11,.005),(73,.005),(97,.0025)]
plane=X==0
upper=plane&(Y<36)
mid=(X==40)&(Y==40)


def learn(s,mask,n=4,sign=-1):
    for _ in range(n):
        episode(s,sign,source=mask,with_b=False)
    return s.q.copy()


def read(q,seed,dt,name,launch):
    s=Sheet(seed=seed+11000,dt=dt)
    s.q[:]=q
    first=np.full(X.shape,np.inf)
    first[s.strike(launch)]=0
    frames=[]
    repeat=0
    for i in range(round(22/dt)):
        fired,_=s.step()
        repeat+=int((fired&np.isfinite(first)).sum())
        first[fired&np.isinf(first)]=(i+1)*dt
        if seed==11 and (i+1)%round(.1/dt)==0:
            frames.append(s.flame.astype('float32'))
        if not s.flame.any():
            break
    if seed==11:
        np.savez(out/f'{name}.npz',frames=frames,q=s.q,first=first)
    return [seed,dt,name,s.q.min(),s.q.max(),np.isfinite(first).sum(),repeat,(i+1)*dt,
            first[40,80],first[60,5],first[45,44],first[45,20]]


def cases(job):
    seed,dt,group=job
    base=np.full(X.shape,.30)
    r=np.hypot(X-40,Y-40)
    divider=(abs(Y-40)<=4)&(X<56)
    stripe=abs(X-40)<=4
    if group==0:
        setups=[('reset',base,plane),('slow',np.where(stripe,.38,.30),plane),
                ('silent',np.where(stripe,.46,.30),plane),
                ('trained',learn(Sheet(seed=seed,dt=dt),plane|(X==80),sign=1),plane)]
    elif group==1:
        setups=[('open',base,upper),('bend',np.where(divider,.38,.30),upper),
                ('turn',np.where(divider,.46,.30),upper)]
    else:
        setups=[('lane',np.where(abs(Y-40)<=3,.22,.38),upper),
                ('ring',np.where(abs(r-27)<=3,.22,.38),(X==13)&(Y==40)),
                ('fast',learn(Sheet(seed=seed,dt=dt),(X==40)&(abs(Y-40)==22)),(X==0)&(Y==40))]
    return [read(q,seed,dt,name,mask) for name,q,mask in setups]


def batch(fn,jobs,path,header):
    with ProcessPoolExecutor(5) as pool, open(path,'w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header.split())
        for rows in pool.map(fn,jobs):
            w.writerows(rows)
            f.flush()


if __name__=='__main__':
    batch(cases,[(s,d,k) for s,d in trials for k in range(3)],'play_q.csv',
          'seed dt case min_q max_q fired repeats seconds east shadow near_tip further_west')
