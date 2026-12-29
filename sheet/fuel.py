"""One-cell intervention on matched, independent continuations."""
from live_return import fresh,Sheet,left,right,np,X,Y,advance,out,batch
from copy import deepcopy


def start(seed,dt,condition):
    s=Sheet(seed=seed+91000,dt=dt)
    s.q[:]=np.load(out/f'live{seed}_{condition}.npy')
    s.strike(left)
    for _ in range(round(12.1/dt)):
        advance(s)
    assert not s.flame.any()
    return s


def run(job):
    seed,dt=job
    a=start(seed,dt,'vertical')
    b=start(seed,dt,'blank')
    neighbours=(abs(Y-40)<=1)&(X>=79)&~right
    rows=[]
    for mode,mask in [('normal',np.zeros_like(right)),('target',right),('neighbours',neighbours)]:
        for name,src,dst in [('paired',a,b),('blank',b,a)]:
            s=deepcopy(src)
            s.energy[mask]=dst.energy[mask]
            fuel=s.energy[40,80]
            q=s.q[40,80]
            assert s.strike(right).any()
            peak=0
            seen=np.zeros_like(left)
            frames=[]
            for i in range(round(11/dt)):
                advance(s)
                peak=max(peak,s.flame[40,80])
                seen|=s.flame>s.q-.02
                if seed==401 and (i+1)%round(.1/dt)==0:
                    frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
                if not s.flame.any():
                    break
            assert not s.flame.any()
            if frames:
                np.savez(out/f'fuel{mode}_{name}.npz',frames=frames,fuel=fuel)
            rows.append([seed,dt,name,mode,q,fuel,peak,seen.sum(),int(seen[40,0])])
    return rows


if __name__=='__main__':
    batch(run,fresh,'fuel.csv','seed dt history intervention q fuel peak area returned')
