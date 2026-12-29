from rain import np,X,Y,Sheet,mid,out,batch,tests

ring=abs(np.hypot(X-40,Y-40)-34)<.5
theta=np.arctan2(Y-40,X-40)
sector=np.rint(theta*8/np.pi).astype(int)%16


def read(q,seed,dt):
    s=Sheet(seed=seed+140000,dt=dt)
    s.q[:]=q
    a=np.full_like(q,np.inf)
    a[s.strike(mid)]=0
    frames=[]
    for i in range(round(10/dt)):
        fired,_=s.step()
        a[fired&np.isinf(a)]=(i+1)*dt
        if seed==901 and (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        if not s.flame.any():
            break
    assert np.isfinite(a).all()
    return a,frames


def run(job):
    seed,dt=job
    original=np.load(out/f'rain{seed}_480_1.npz')['q']
    rng=np.random.default_rng(seed+250000)
    flat=original.copy()
    flat[~mid]=flat[~mid].mean()
    variants={'blank':np.full_like(flat,.30),'original':original,'mirror':original.T,'mean':flat}
    for i in range(3):
        q=original.copy()
        q[~mid]=rng.permutation(q[~mid])
        variants[f'shuffle{i}']=q
    rows=[]
    for name,q in variants.items():
        a,frames=read(q,seed,dt)
        if name=='blank':
            base=a
        lead=base-a
        u=np.array([lead[ring&(sector==j)].mean() for j in range(16)])
        if name=='original':
            pattern=u.copy()
        if seed==901:
            np.savez(out/f'texture{name}.npz',frames=frames,q=q,arrival=a)
        rows.append([seed,dt,name,lead[ring].mean(),u.std(),u.max()-u.min(),
                     np.corrcoef(u,pattern[(4-np.arange(16))%16])[0,1] if name=='mirror' else ''])
    return rows


if __name__=='__main__':
    batch(run,tests,'texture.csv','seed dt case lead sector_std sector_range reflected_correlation')
