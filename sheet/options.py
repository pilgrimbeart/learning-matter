from routes import Sheet,X,Y,np,advance,out,batch,tests
ys=(28,52)
both=(Y==28)|(Y==52)


def test(q,seed,dt,mode,gap=12.1,film=False):
    s=Sheet(seed=seed+140000,dt=dt)
    s.q[:]=q
    s.strike((X==0)&((Y==40) if mode=='point' else both))
    arrival=np.full_like(q,np.inf)
    second=arrival.copy()
    frames=[]
    t=round(gap/dt)
    for i in range(round(25/dt)):
        if i==t:
            fuel=s.energy[list(ys),80].copy()
            target=s.q[list(ys),80].copy()
            assert s.strike((X==80)&both).sum()==2
        fired=advance(s)
        if i<t:
            arrival[fired&np.isinf(arrival)]=(i+1)*dt
        else:
            second[fired&np.isinf(second)]=(i+1-t)*dt
        if film and (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        if i>=t and not s.flame.any():
            break
    assert not s.flame.any()
    side=''.join(tag for y,tag in zip(ys,'UD') if second[y,79]<=1) or '-'
    return [side,*arrival[list(ys),80],*fuel,*target,*second[list(ys),79],*second[list(ys),60],np.isfinite(second).sum()],frames


def run(job):
    seed,dt,lag=job
    q=np.load(out/f'route{seed}_{lag}_{0 if lag=="blank" else 4}.npy')
    rows=[]
    for mode in ('point','twin'):
        values,frames=test(q,seed,dt,mode,film=seed==601)
        if frames:
            np.savez(out/f'option{mode}_{lag}.npz',frames=frames,q=q)
        rows.append([seed,dt,lag,mode,*values])
    return rows


header='seed dt lag mode side arrivalU arrivalD fuelU fuelD qU qD nearU nearD farU farD area'


if __name__=='__main__':
    batch(run,[(s,d,g) for s,d in tests for g in (-1.6,0,1.6,'blank')],'options.csv',header)
