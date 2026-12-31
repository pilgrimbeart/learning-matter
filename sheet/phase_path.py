from phase_memory import *
def path(t,base,reset,block=None,film=None):
    s=copy.deepcopy(base)
    if reset:s.q[20,20]=.30
    s.strike(centre)
    on=s.flame>s.q-.02
    z=np.zeros_like(X)
    h=z.copy()
    h[centre]=t

    for i in range(t+1,851):
        if block is not None and i<=570:
            # Sheet.step calls strike exactly once, with the incident-light mask.
            normal=s.strike
            s.strike=lambda mask:normal(mask&~block)
        fired=advance(s)
        if block is not None and i<=570:del s.strike
        h[(h==0)&fired]=i
        new=s.flame>s.q-.02
        z[(z==0)&new&~on]=i
        on=new
        if film is not None:film.append((new,(h>0)&(z==0)))
    return h,z

if __name__=='__main__':
    with open('phase_path.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed reset blocked sites far_hit far_emit hits lights'.split())
        for seed in range(2701,2713):
            t,s=branch(seed)
            a,b=[path(t,s,r) for r in (0,1)]
            block=(a[0]>0)&(a[0]<=570)&((b[0]==0)|(b[0]>570))&((a[1]==0)|(a[1]>570))&~centre
            for reset,normal in enumerate([a,b]):
                for blocked,(h,z) in enumerate([normal,path(t,s,reset,block)]):
                    w.writerow([seed,reset,blocked,block.sum(),h[20,30],z[20,30],*[' '.join(map(str,v[20,20:31])) for v in [h,z]]])
            f.flush()
