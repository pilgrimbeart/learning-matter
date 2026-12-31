"""Frozen read comparisons and a cut to isolate the new line."""
from selective_confirm import *
def load(t,r,k,d=0):
    return np.load(out/(tag(t,r,k,d)+'.npy'))
def probe(w,t,rule,kind,d,n,q,mode,reps=3):
    s,ms,a=t
    for i in range(reps):
        seed=s*1000+501+i
        u,b=compare(q,a,seed,ms)
        w.writerow([*t,rule,kind,d,n,mode,seed,u,b,b-u])
def write_header(f):
    w=csv.writer(f,lineterminator='\n')
    w.writerow('seed ms first rule kind delay n mode draws old_ms new_ms lead'.split())
    return w
if __name__=='__main__':
    with open('selective_reads.csv','w',newline='') as f:
        w=write_header(f)
        for t in fresh:
            for k,d,n in main:
                m=load(t,'gentle',k,d)
                probe(w,t,'gentle',k,d,12,m[12],'full')
                if n>12:probe(w,t,'gentle',k,d,n,m[n],'full')
            f.flush()
            print(t,flush=True)
        for t in controls:
            for r in ['discount','gate']:
                for k in ['pair','alternating']:
                    probe(w,t,r,k,0,12,load(t,r,k)[12],'full')
            f.flush()
