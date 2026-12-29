"""Timing interventions in identical material without learning."""
from return_wave import Sheet,X,Y,left,right,np,batch,out
cases=('regular','once','twice','jitter','pause')
tests=[(509,.005),(521,.005),(541,.0025)]


def run(job):
    seed,dt,condition=job
    s=Sheet(seed=seed,dt=dt)
    ticks=12.1*np.arange(12)
    if condition!='regular':
        ticks[3]+=.9
    if condition in ('twice','jitter'):
        ticks[8]+=.9
    if condition=='jitter':
        ticks[1:]+=np.random.default_rng(seed+17).uniform(-.1,.1,11)
    if condition=='pause':
        ticks[6:]+=15
    stamps=np.rint(np.r_[ticks,ticks[-1]+12.1]/dt).astype(int)
    rows=[]
    frames=[]
    for k,start in enumerate(stamps[:-1]):
        side=left if k%2==0 else right
        x=0 if k%2==0 else 80
        fuel=s.energy[40,x]
        assert s.strike(side).any()
        passes=[None,None]
        peak=0
        for i in range(start,stamps[k+1]):
            s.step()
            peak=max(peak,s.flame[40,x])
            for m,px in enumerate((20,60)):
                if passes[m] is None and s.flame[40,px]>.28:
                    passes[m]=(i+1-start)*dt
            if seed==509 and (i+1)%round(.2/dt)==0:
                frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        assert not s.flame.any()
        assert (passes[0] is None)==(passes[1] is None)
        direction='.' if passes[0] is None else ('E' if passes[0]<passes[1] else 'W')
        rows.append([seed,dt,condition,k+1,x,start*dt,fuel,peak,*passes,direction])
    if frames:
        np.save(out/f'switch{condition}.npy',frames)
    print(job,''.join(r[-1] for r in rows),flush=True)
    return rows


if __name__=='__main__':
    batch(run,[(s,d,k) for s,d in tests for k in cases],'switch.csv',
          'seed dt mode event x time fuel peak t20 t60 direction')
