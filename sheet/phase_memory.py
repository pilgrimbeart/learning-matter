from phase import *

def branch(seed):
    s=load('6000')
    s.rng=np.random.default_rng(seed)
    for i in range(600):
        if s.flame[20,20]==0 and s.energy[20,20]>=.48:
            assert s.q[20,20]==.22
            return i,s
        advance(s)
    raise AssertionError

def read(t,base,reset,tap):
    s=copy.deepcopy(base)
    if reset:s.q[20,20]=.30
    if tap:assert s.strike(centre).any()
    on=s.flame>s.q-.02
    z=np.zeros_like(X)
    film=[]
    for i in range(t+1,851):
        advance(s)
        new=s.flame>s.q-.02
        z[(z==0)&new&~on]=i
        on=new
        film.append(new)
    return z,film

if __name__=='__main__':
    with open('phase_memory.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed t tap centre_kept centre_reset far_kept far_reset earlier later missing added'.split())
        for seed in range(2701,2713):
            t,s=branch(seed)
            for tap in [0,1]:
                a,b=[read(t,s,r,tap)[0] for r in (0,1)]
                both=(a>0)&(b>0)&~centre
                w.writerow([seed,t,tap,a[20,20],b[20,20],a[20,30],b[20,30],((a<=b-10)&both).sum(),((a>=b+10)&both).sum(),((a==0)&(b>0)&~centre).sum(),((a>0)&(b==0)&~centre).sum()])
            f.flush()
