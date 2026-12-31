from reversal_confirm import maps
from reversal import np,csv,Sheet,v,h,fronts,left,X,Y,Path
out=Path('results/selective')
out.mkdir(exist_ok=True,parents=True)
def observe(q,ms,seed,stim,delay=0):
    s=Sheet(41,seed,ms/1000)
    s.q[:]=q
    a,b=stim
    s.strike(a)
    if not delay:s.strike(b)
    trace=[]
    hit=np.zeros_like(X)
    end=hit.copy()
    lit=hit.copy()
    for i in range(6000//ms):
        if i and i*ms==delay:s.strike(b)
        prev=s.flame.copy()
        _,L=s.step()
        z=(prev<.3)&(s.flame>=.3)
        hit[z]=i+1
        end[(prev>0)&(s.flame==0)]=i+1
        lit[(s.flame>s.q-.02)&(lit==0)]=i+1
        trace.append(L)
    assert hit.min()>0 and end.min()>0 and not s.flame.any()
    return np.array(trace),hit,end,lit

def test(t,delay,w):
    seed,ms,first=t
    q=maps(*t,'adaptive')[12]
    a=left.T if first==0 else left
    b=fronts[1-first]&~a
    near=(Y if first==0 else X)<=20
    empty=np.zeros_like(a)
    draws=seed*1000+13
    L,hit,end,lit=observe(q,ms,draws,(a,b),delay)
    la,ha,ea,_=observe(q,ms,draws,(a,empty))
    lb,hb,eb,_=observe(q,ms,draws,(empty,b),delay)
    single=np.where(near,la,lb)
    single_hit=np.where(near,ha,hb)
    d=L!=single
    onset=np.where(d.any(0),d.argmax(0)+1,9999)
    diff=L[hit-1,Y,X]-single[single_hit-1,Y,X]
    old,new=(v,h) if first==0 else (h,v)
    for name,m in [('old',old),('strong',old&(q<=.28)),('new',new),('centre',(abs(X-20)<=1)&(abs(Y-20)<=1)),('all',X>=0)]:
        w.writerow([*t,delay,name,m.sum(),((onset>hit)&m).sum(),((diff==0)&m).sum(),
                    ((onset>end)&m).sum(),((onset==9999)&m).sum(),((abs(diff)>.1)&m).sum(),abs(diff[m]).mean()])
    if t==(3102,10,0) and delay==0:
        np.savez(out/'evidence',pair=L[9::10].astype('f'),single=single[9::10].astype('f'),hit=hit,onset=onset,q=q,old=old)
tests=[(s,10,s%2) for s in range(3102,3106)]+[(s,5,s%2) for s in (3102,3103)]
if __name__=='__main__':
    with open('evidence.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first delay region n identical_until_sample identical_sample identical_until_out identical_6s over_point1 mean_abs'.split())
        for t in tests:
            for delay in (0,100):
                test(t,delay,w)
                f.flush()
