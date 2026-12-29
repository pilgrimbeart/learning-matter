from routes import Sheet,X,Y,np,advance,out,batch,pair
from return_wave import left
band=abs(Y-40)<=3
window=band&(X>=50)&(X<=75)
conditions=('upper','lower','both','reverse','clear','empty')
tests=[(811,.005),(823,.005),(839,.0025)]


def probe(q,seed,dt,name):
    s=Sheet(seed=seed+160000,dt=dt)
    s.q[:]=q
    s.strike(left)
    frames=[]
    arrival=np.full_like(q,np.inf)
    for i in range(round(15/dt)):
        fired=advance(s)
        arrival[fired&np.isinf(arrival)]=(i+1)*dt
        if seed==811 and (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,s.flame*2)*255).astype('uint8'))
        if not s.flame.any():
            break
    assert not s.flame.any()
    w=q-s.q
    np.save(out/f"forkQ{seed}_{name}.npy",q)
    if seed==811:
        np.savez(out/f'fork{name}.npz',frames=frames,q=q,w=w,arrival=arrival)
    return [seed,dt,name,w[window].sum(),w[window&(q==.3)].sum(),(w[window]>.001).sum(),
            (q[window]==.3).sum(),*arrival[[28,40,52],70]]


def run(job):
    seed,dt,name=job
    s=Sheet(seed=seed,dt=dt)
    if name!='empty':
        lags={'both':[-1.6,1.6],'reverse':[1.6,-1.6],'upper':[-1.6]*2,'lower':[1.6]*2}
        for lag in lags[name]*4:
            pair(s,lag)
    rows=[probe(s.q,seed,dt,name)]
    if name=='both':
        rows.append(probe(np.where(band,.30,s.q),seed,dt,'clear'))
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in tests for k in conditions if k!='clear'],'fork.csv',
          'seed dt history new_write virgin_write cells untouched upper centre lower')
