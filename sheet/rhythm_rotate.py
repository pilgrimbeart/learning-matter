"""Time individual pulses at two equidistant sites, with and without training."""
from train_beats import X,Y,centre,advance,np,csv,copy
from seed import Sheet

tests=[(2213,10),(2221,10),(2213,5)]
sites=[(20,20),(14,20),(20,26)]
names=['centre','north','east']


def run(w,seed,ms,axis):
    s=Sheet(41,seed,ms/1000)
    if axis!='none':
        pair=((abs(X-20)==10)&(Y==20)) if axis=='EW' else ((abs(Y-20)==10)&(X==20))
        for _ in range(10):
            s.strike(pair)
            for _ in range(14000//ms):
                advance(s)
        assert not s.flame.any() and s.energy.min()==1
    for jitter in (0,100):
        a=copy.deepcopy(s)
        a.rng=np.random.default_rng(seed+10000)
        rng=np.random.default_rng(seed+20000)
        t=0
        old=np.zeros(3,bool)
        for k in range(1,31):
            a.strike(centre)
            gap=4500+10*rng.integers(-jitter//10,jitter//10+1)
            w.writerow([seed,ms,axis,jitter,k,'tap',t])
            for i in range(gap//ms):
                advance(a)
                t+=ms
                new=np.array([a.flame[y,x]>a.q[y,x]-.02 for y,x in sites])
                for j in np.flatnonzero(new&~old):
                    w.writerow([seed,ms,axis,jitter,k,names[j],t])
                old=new


if __name__=='__main__':
    with open('rhythm_rotate.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms axis jitter beat site time'.split())
        for test in tests:
            for axis in ('EW','NS','none'):
                run(w,*test,axis)
                f.flush()
