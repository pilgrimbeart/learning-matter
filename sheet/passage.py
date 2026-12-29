"""Cross a band of stored q with identical launches on an open sheet."""
from seed import X,Y,Sheet,advance,wave,np,Path,csv
out=Path('results/pass')
out.mkdir(parents=True,exist_ok=True)
tests=[(1901,10),(1913,10),(1901,5)]
band=abs(Y-20)<=5
launch=Y==1
rows=[8,14,20,26,34]


def train(seed,ms):
    s=Sheet(41,seed,ms/1000)
    for i in range(32):
        wave(s,(X==3)&(Y==20))
    return s.q.copy()


def probe(s,ms,gap,film=False):
    on=np.zeros_like(X,bool)
    times=np.zeros((2,41,41),int)
    frames=[]
    for i in range((gap+10000)//ms):
        if i*ms in (0,gap):
            s.strike(launch)
        advance(s)
        new=s.flame>s.q-.02
        start=new&~on
        times[1][start&(times[0]>0)&(times[1]==0)]=(i+1)*ms
        times[0][start&(times[0]==0)]=(i+1)*ms
        on=new
        if film and (i+1)%(50//ms)==0:
            frames.append((450*s.flame).clip(0,255).astype('uint8'))
        if i*ms>gap and not s.flame.any():
            break
    assert not s.flame.any()
    return times,frames


def log(w,tag,t):
    for k,a in enumerate(t):
        for y in rows:
            v=a[y]
            w.writerow([*tag,k+1,y,(v>0).sum(),v[20],v[v>0].min() if v.any() else 0,v.max()])


def run(w,seed,ms):
    q=train(seed,ms)
    np.save(out/f'q_{seed}_{ms}',q)
    print(seed,ms,q[band].mean(),flush=True)
    for rep in range(3):
        for gap in (5200,5400,5600,6000):
            for h in ('fresh','trained'):
                s=Sheet(41,seed+10000+rep,ms/1000)
                if h=='trained':
                    s.q[band]=q[band]
                rec=(seed,ms,rep)==(1901,10,0)
                t,frames=probe(s,ms,gap,rec)
                assert t[0].min()>0 and t[0].max()<gap
                if h=='fresh':
                    ref=t
                else:
                    assert np.array_equal(ref[:,:9],t[:,:9])
                if rec:
                    np.savez(out/f'{gap}_{h}',t=t,frames=frames)
                log(w,[seed,ms,rep,gap,h],t)
                print(gap,h,t[0,34,20],(t[1,rows]>0).sum(1),flush=True)


if __name__=='__main__':
    with open('passage.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms rep gap history pulse row count centre first last'.split())
        for test in tests:
            run(w,*test)
            f.flush()
