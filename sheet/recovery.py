"""One horizontal encounter. Isolate remaining fuel and q, then read vertically."""
from passage import tests,X,Y,Sheet,advance,band,launch,np,csv,out,rows

delays=(4000,4500,5000,6000)
modes=('rest','memory','fuel','both','intact')


def history(seed,ms,schedule=delays,prior=None):
    s=Sheet(41,seed+20000,ms/1000)
    if prior is not None:
        s.q[:]=prior
    s.strike(((X==3)|(X==37))&(Y==20))
    film=[]
    for i in range(6000//ms):
        advance(s)
        if (i+1)%(50//ms)==0:
            film.append((450*s.flame).clip(0,255).astype('uint8'))
        t=(i+1)*ms
        if t in schedule:
            assert not s.flame.any(),(seed,ms,t)
            yield t,s.q.copy(),s.energy.copy(),np.array(film)


def read(seed,ms,rep,q,e,mode,record):
    s=Sheet(41,seed+30000+rep,ms/1000)
    if mode=='intact':
        s.energy[:]=e
        s.q[:]=q
    if mode in ('fuel','both'):
        s.energy[band]=e[band]
    if mode in ('memory','both'):
        s.q[band]=q[band]
    accepted=s.strike(launch).sum()
    times=np.zeros_like(X)
    film=[]
    for i in range(10000//ms):
        advance(s)
        times[(times==0)&(s.flame>s.q-.02)]=(i+1)*ms
        if record and (i+1)%(50//ms)==0:
            film.append((450*s.flame).clip(0,255).astype('uint8'))
        if not s.flame.any():
            break
    assert not s.flame.any()
    return accepted,times,film


def run(w,seed,ms):
    for delay,q,e,prep in history(seed,ms):
        for rep in range(3):
            rec=(seed,ms,rep)==(1901,10,0)
            for mode in modes:
                accepted,t,frames=read(seed,ms,rep,q,e,mode,rec)
                if mode=='rest':
                    ref=t
                elif mode!='intact':
                    assert np.array_equal(ref[:9],t[:9])
                if rec:
                    np.savez(out/f'r_{delay}_{mode}',t=t,frames=frames,prep=prep,e=e)
                for y in rows:
                    v=t[y]
                    w.writerow([seed,ms,delay,rep,mode,accepted,y,(v>0).sum(),v[20],
                                v[v>0].min() if v.any() else 0,v.max(),np.flatnonzero(v).tolist()])
                if rep==0:
                    print(seed,ms,delay,mode,(t[rows]>0).sum(1),t[34,20],flush=True)


if __name__=='__main__':
    with open('recovery.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms delay rep mode accepted row count centre first last columns'.split())
        for test in tests:
            run(w,*test)
            f.flush()
