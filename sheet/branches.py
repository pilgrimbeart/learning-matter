from echoes import np,mid,X,Y,out,batch
from chain import advance,Sheet
from after import seeds

north=Y<=30
south=Y>=50
bands=[(abs(X-40)<=15)&(abs(Y-c)<=1) for c in (5,75)]


def replay(seed,dt):
    history=np.load(out/f'after{seed}_intact.npz')
    q=history['before']
    s=Sheet(seed=seed+50000,dt=dt)
    s.q[:]=q
    tape=[]
    for i in range(round(84.2/dt)):
        if i%round(5.6/dt)==0 and i<=round(39.2/dt):
            s.strike(mid)
        advance(s)
        if (i+1)%round(.2/dt)==0:
            tape.append(s.q.astype('float32'))
        if i+1==round(49.2/dt):
            early=s.q.copy()
        if i>=round(49.2/dt) and not s.flame.any():
            break
    np.testing.assert_array_equal(history['final'],s.q)
    np.save(out/f'changes{seed}.npy',tape)
    return q,early,s.q


def measure(q,seed,dt):
    p=Sheet(seed=seed+70000,dt=dt)
    p.q[:]=q
    first=np.full_like(q,np.inf)
    first[p.strike(mid)]=0
    frames=[]
    for i in range(round(8/dt)):
        fired,_=p.step()
        first[fired&np.isinf(first)]=(i+1)*dt
        if (i+1)%round(.1/dt)==0:
            frames.append((np.minimum(1,p.flame*2)*255).astype('uint8'))
        if not p.flame.any():
            break
    assert np.isfinite(first).all()
    return first,frames


def run(job):
    seed,dt=job
    q,early,final=replay(seed,dt)
    rows=[]
    for stage,field in [('before',q),('early',early),('final',final),
                        ('band',np.where(north|south,early,final))]:
        first,frames=measure(field,seed,dt)
        np.savez(out/f'branch{seed}_{stage}.npz',q=field,first=first,frames=frames)
        rows.append([seed,dt,stage,*[(q-field)[mask].sum() for mask in [north,south]],
                     *[first[mask].mean() for mask in bands]])
    return rows


if __name__=='__main__':
    batch(run,seeds,'branches.csv','seed dt stage north_write south_write north_time south_time')
