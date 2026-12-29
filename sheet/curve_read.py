"""Read on independent rested copies, measuring first emission everywhere."""
from curve import out,tests,Sheet,X,Y,np
import csv


def read(seed,ms,q,probe,rep,record):
    s=Sheet(41,seed+20000+rep,ms/1000)
    s.q[:]=q
    s.strike((X==2) if probe=='flat' else ((X==31)&(Y==3)))
    times=np.zeros_like(X)
    film=[]
    # Same writing rule as chain.advance. Keep incident light for the observer.
    peak=np.zeros_like(q)
    for i in range(6000//ms):
        low=s.flame<.30
        _,light=s.step()
        up=low&(s.flame>=.30)
        s.q[up]=np.maximum(.22,s.q[up]-.01*np.maximum(0,light[up]-4.5))
        times[(times==0)&(s.flame>s.q-.02)]=(i+1)*ms
        peak=np.maximum(peak,light)
        if record and (i+1)%(50//ms)==0:
            film.append((450*s.flame).clip(0,255).astype('uint8'))
        if not s.flame.any():
            break
    assert times.min()>0 and not s.flame.any()
    return times,peak,film


def run(w,seed,ms):
    for x in (0,3,37):
        for kind in ('met','apart'):
            q=np.load(out/f'{seed}_{ms}_{kind}_{x or 3}.npy')[-1 if x else 0]
            for probe in ('down','flat'):
                for rep in range(6):
                    record=(seed,ms,rep)==(1801,10,0)
                    t,p,film=read(seed,ms,q,probe,rep,record)
                    if record:
                        np.savez(out/f'{kind}_{x}_{probe}.npz',frames=film,t=t,q=q)
                    centre=t[18:23,35:39].mean()
                    shoulders=t[[*range(6,11),*range(30,35)],35:39].mean()
                    w.writerow([seed,ms,x,kind,probe,rep,t[37,31],centre,shoulders,
                                p[18:23,35:39].mean(),t.min(),t.max()])
    print(seed,ms,flush=True)


if __name__=='__main__':
    with open('curve_read.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms source history probe rep bottom centre shoulders peak min_ms max_ms'.split())
        for test in tests:
            run(w,*test)
            f.flush()
