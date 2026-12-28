"""Excitable fronts with a divider or with a broken refractory wake."""
from medium import Sheet
from pathlib import Path
import numpy as np
from concurrent.futures import ProcessPoolExecutor
out=Path('results/turns')
out.mkdir(exist_ok=True)


def spiral(job):
    delay,seed,dt,n,end=job
    y,x=np.indices((n,n))
    s=Sheet(n,seed,dt)
    frames=[]
    hits=[]
    s.strike(x==0)
    for i in range(round(end/dt)):
        if delay and i==round(abs(delay)/dt):
            s.strike(((y<n//2) if delay>0 else (y>n//2))&(x<n//2))
        fired,_=s.step()
        if (i+1)%round(.2/dt)==0:
            frames.append((np.minimum(1,s.flame*2)*255).astype('uint8'))
        if fired[n//2,n//2]:
            hits.append(round((i+1)*dt,3))
        if (i+1)*dt>max(abs(delay),1) and not s.flame.any():
            break
    print(job,round((i+1)*dt,2),hits,flush=True)
    np.save(out/f'spiral{delay}_{seed}.npy',frames)


if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        list(pool.map(spiral,[(d,11,.01,121,42) for d in (0,7,9,11,13)]))
