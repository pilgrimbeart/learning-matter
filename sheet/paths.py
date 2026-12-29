from echoes import learn
from fork import Sheet,X,Y,band,left,window,tests,np,out,batch,pair
from chain import advance


def probe(q,seed,dt):
    p=Sheet(seed=seed+200000,dt=dt)
    p.q[:]=q
    p.strike(left)
    arrival=np.full_like(q,np.inf)
    frames=[]
    for i in range(round(12/dt)):
        fired,_=p.step()
        arrival[fired&np.isinf(arrival)]=(i+1)*dt
        if seed==811 and (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,p.flame*2)*255).astype('uint8'))
        if not p.flame.any():
            break
    return arrival,frames


def run(job):
    seed,dt,name=job
    base=np.load(out/f'forkQ{seed}_{name}.npy')
    s=Sheet(seed=seed+160000,dt=dt)
    s.q[:]=base
    rows=[]
    for n in (0,1,4,8):
        if n:
            learn(s,left,1 if n==1 else 3 if n==4 else 4)
        copies={'intact':s.q}
        if n==8:
            copies['restore']=np.where(band,base,s.q)
            copies['isolated']=np.where(band,.30+s.q-base,.30)
            copies['reset']=np.full_like(base,.30)
        for label,q in copies.items():
            arrival,frames=probe(q,seed,dt)
            if seed==811:
                np.savez(out/f'path{name}_{n}_{label}.npz',q=q,frames=frames)
            rows.append([seed,dt,name,n,label,(base-s.q)[window].sum(),(s.q[window]<=.25).sum(),
                         *arrival[[28,40,52],70],arrival[39:42,69:72].mean()])
    print(seed,name,flush=True)
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in tests for k in ('both','reverse','upper','lower','empty')],
          'paths.csv','seed dt history n variant accumulated fast_cells upper centre lower patch')
