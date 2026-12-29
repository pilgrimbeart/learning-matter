from echoes import Sheet,X,Y,np,batch,out
from chain import advance
from return_wave import left,right


def run(job):
    seed,dt,condition,skip=job
    s=Sheet(seed=seed+105000,dt=dt)
    if condition=='trained':
        s.q[:]=np.load(out/f'live{seed}_vertical.npy')
    before=s.q.copy()
    rows=[]
    tape=[]
    period=round(12.1/dt)
    for k in range(10):
        source=left if k%2==0 else right
        x=0 if k%2==0 else 80
        fuel=s.energy[40,x]
        if k!=skip:
            assert s.strike(source).any()
        crossings=[None,None]
        for j in range(period):
            if condition=='fixed':
                s.step()
            else:
                advance(s)
            for m,px in enumerate((20,60)):
                if crossings[m] is None and s.flame[40,px]>s.q[40,px]-.02:
                    crossings[m]=(j+1)*dt
            if seed==401 and j%round(.2/dt)==0:
                tape.append((np.minimum(1,s.flame*2)*255).astype('uint8'))
        assert not s.flame.any()
        assert (crossings[0] is None)==(crossings[1] is None)
        direction='.' if crossings[0] is None else ('E' if crossings[0]<crossings[1] else 'W')
        rows.append([seed,dt,condition,skip,k,x,fuel,*crossings,direction,(before-s.q).sum()])
    if tape:
        np.savez(out/f'alt{condition}{skip}.npz',frames=tape,final=s.q)
    print(job,''.join(r[-2] for r in rows),flush=True)
    return rows


if __name__=='__main__':
    batch(run,[(s,d,c,k) for s,d in [(401,.005),(409,.005),(421,.0025)]
               for c in ('blank','trained','fixed') for k in (-1,0,4)],
          'alternate.csv','seed dt condition skip step x fuel t20 t60 direction written')
