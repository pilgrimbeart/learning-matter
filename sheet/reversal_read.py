"""Probe both orientations with mirrored masks for the random stream."""
from reversal_confirm import *
from offspring_read import read

def compare(q,first,draws,ms,films=None):
    if films is None:films=[None,None]
    z=[read(a,draws,ms,20,f)[37,20] for a,f in zip((q,q.T),films)]
    return z[first],z[1-first]

def evaluate(w,t,rule,m):
    seed,ms,first=t
    for i in [12,13,24,25,36]:
        for rep in range(3 if rule=='adaptive' and i in (12,24,36) else 1):
            draws=seed*1000+501+rep
            a,b=compare(m[i],first,draws,ms)
            w.writerow([*t,rule,i,draws,a,b,(b-a)*(-1 if 12<i<=24 else 1)])
if __name__=='__main__':
    with open('reversal_read.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first rule lesson draws initial_ms other_ms latest_advantage_ms'.split())
        for t in tests:
            for rule in methods:
                evaluate(w,t,rule,maps(*t,rule))
                f.flush()
                print(t,rule,flush=True)
