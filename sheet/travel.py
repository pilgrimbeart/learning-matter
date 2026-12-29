from echoes import np,Sheet,X,Y,out,batch
from chain import advance


def run(job):
    seed,dt,gap,mode=job
    q=np.load(out/f'q{seed}.npy')
    s=Sheet(seed=seed+60000,dt=dt)
    if mode!='reset':
        s.q[:]=q if mode=='along' else q.T
    s.q[X<=8]=.30
    mask=X==0
    assert (s.q[:,:9]==.30).all()
    above=np.zeros_like(mask)
    hits=np.zeros_like(X)
    events=[[] for _ in range(3)]
    frames=[]
    last=7*round(gap/dt)
    for i in range(last+round(27/dt)):
        if i<=last and i%round(gap/dt)==0:
            s.strike(mask)
        s.step()
        glow=s.flame>s.q-.02
        rise=glow&~above
        hits+=rise
        above=glow
        for j,x in enumerate((0,40,72)):
            if rise[40,x]:
                events[j].append(round((i+1)*dt,4))
        if (i+1)%round(.2/dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        if i>=last and not s.flame.any():
            break
    np.savez(out/f'front{seed}_{gap}_{mode}.npz',frames=frames,q=s.q,hits=hits)
    row=[seed,dt,gap,mode,(i+1-last)*dt,int(s.flame.any()),*map(len,events),
         hits[:,72].min(),hits[:,72].max(),*[ ' '.join(map(str,t)) for t in events]]
    print(row[:11],flush=True)
    return [row]


if __name__=='__main__':
    batch(run,[(s,d,g,m) for s,d in [(11,.005),(73,.005),(97,.0025)]
               for g in (5.6,6.0) for m in ('reset','along','across')],'travel.csv',
          'seed dt gap mode tail active input centre far min_far max_far input_t centre_t far_t')
