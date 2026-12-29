from echoes import np,mid,X,Y,out,batch,training
from chain import advance,Sheet
from rhythm import positions
conditions=['intact','frozen','one','hole','short','jitter','reset']
seeds=[(73,.005),(97,.0025),(301,.005),(313,.005),(331,.005),(347,.005)]


def replay(job):
    seed,dt,mode=job
    q=np.load(out/f'q{seed}.npy')
    s=Sheet(seed=seed+50000,dt=dt)
    if mode=='one':
        s.q[mid]=q[mid]
    elif mode=='hole':
        s.q[~mid]=q[~mid]
    elif mode!='reset':
        s.q[:]=q
    before=s.q.copy()
    times=np.arange(4 if mode=='short' else 8)*5.6
    if mode=='jitter':
        times[1:7]+=[-.1,.1,.1,-.1,.1,-.1]
    drive=set(np.rint(times/dt).astype(int))
    last=max(drive)
    limit=last+round(45/dt)
    frames=[]
    counts=np.zeros_like(X)
    after=np.zeros_like(X)
    above=np.zeros_like(mid)
    for i in range(limit):
        if i in drive:
            s.strike(mid)
        if mode=='frozen':
            s.step()
        else:
            advance(s)
        new=s.flame>s.q-.02
        counts+=new&~above
        if i>=last+round(10/dt):
            after+=new&~above
        above=new
        if (i+1)%round(.2/dt)==0:
            frames.append((np.minimum(1,2*s.flame)*255).astype('uint8'))
        if i>=last and not s.flame.any():
            break
    np.savez(out/f'after{seed}_{mode}.npz',frames=frames,count=counts,before=before,final=s.q)
    row=[seed,dt,mode,(i+1-last)*dt,int(s.flame.any()),counts[40,40],after[40,40],
         int((after>0).sum()),float((before-s.q).sum())]
    print(seed,mode,row[3:7],flush=True)
    return [row]


def prepare(job):
    s,d=job
    np.save(out/f'q{s}.npy',training(s,d))


if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(prepare,seeds[2:]))
    batch(replay,[(s,d,m) for s,d in seeds for m in conditions],
          'after.csv','seed dt mode tail active centre after_centre after_area written')
