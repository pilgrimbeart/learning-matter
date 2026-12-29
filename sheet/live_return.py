from echoes import Sheet,learn,X,Y,np,batch,out,pair
from chain import advance
from return_wave import left,right
fresh=[(401,.005),(409,.005),(421,.0025),(431,.005)]


def run(job):
    seed,dt,condition=job
    s=Sheet(seed=seed,dt=dt)
    if condition=='vertical':
        learn(s,pair)
    elif condition=='horizontal':
        learn(s,pair.T)
    elif condition=='alternating':
        for _ in range(4):
            learn(s,pair&(Y<40),1)
            learn(s,pair&(Y>40),1)
    assert np.all(s.energy==1) and not s.flame.any()
    np.save(out/f'live{seed}_{condition}.npy',s.q)
    rows=[]
    for gap,reverse in [(12.1,False),(12.1,True),(11.95,False),(12.25,False)]:
        # Only the read noise stream is matched. Training has left fuel full everywhere.
        p=Sheet(seed=seed+91000,dt=dt)
        p.q[:]=s.q
        a,b=(right,left) if reverse else (left,right)
        x0=80 if reverse else 0
        x1=80-x0
        p.strike(a)
        arrival=None
        above=np.zeros_like(a)
        count=np.zeros_like(X)
        frames=[]
        for i in range(round(24/dt)):
            if i==round(gap/dt):
                energy=p.energy[40,x1]
                target=p.q[40,x1]
                assert p.strike(b).any()
            fired=advance(p)
            if arrival is None and fired[40,x1]:
                arrival=(i+1)*dt
            new=p.flame>p.q-.02
            count+=new&~above
            above=new
            if seed==401 and not reverse and gap==12.1 and (i+1)%round(.1/dt)==0:
                frames.append((np.minimum(1,p.flame*2)*255).astype('uint8'))
            if i>=round(gap/dt) and not p.flame.any():
                break
        if frames:
            np.savez(out/f'live{condition}.npz',frames=frames,q=s.q,final=p.q)
        assert not p.flame.any() and arrival is not None
        rows.append([seed,dt,condition,gap,int(reverse),s.q[40,x0],target,arrival,energy,count[40,x0],(count>=2).sum()])
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in fresh for k in ('vertical','horizontal','alternating','blank')],
          'live_return.csv','seed dt history gap reverse q_source q_target arrival fuel source_glows area2')
