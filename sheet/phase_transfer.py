"""One crossing front followed by another on independent fresh sheets."""
from phase import X,Y,centre,advance,np,csv,copy
from medium import Sheet

def trial(seed,ms,lead=0,target=None,film=False):
    s=Sheet(41,seed,ms/1000)
    hits=[]
    times=[]
    far=[]
    frames=[]
    on=s.flame>0
    fuel=q=-1
    for t in range(0,12500,ms):
        if t in (0,7000):s.strike((X==0)&(Y==20))
        if lead and t==target-lead:
            fuel=s.energy[20,20]
            q=s.q[20,20]
            if s.strike(centre).any():hits.append(t)
        fired=advance(s)
        new=s.flame>s.q-.02
        if fired[20,20]:hits.append(t+ms)
        if new[20,20] and not on[20,20]:times.append(t+ms)
        if new[20,30] and not on[20,30]:far.append(t+ms)
        if film and (t+ms)%50==0:frames.append(new)
        on=new
    return hits,times,far,fuel,q,frames

def sweep(name,leads):
    with open(name+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms lead fuel q first_ignition second_ignition second_emit downstream extra_ignitions'.split())
        for ms in (10,5):
            for seed in range(2501,2505):
                baseline=trial(seed,ms)
                assert len(baseline[0])==len(baseline[1])==2
                for lead in leads:
                    h,l,d,e,q,_=trial(seed,ms,lead,baseline[0][1]) if lead else baseline
                    w.writerow([seed,ms,lead,e,q,*h[:2],l[1] if len(l)>1 else 0,d[1] if len(d)>1 else 0,' '.join(map(str,h[2:]))])
                f.flush()

if __name__=='__main__':
    sweep('phase_transfer',(0,2000,1000,500,100))
    sweep('phase_early',(2500,3000))
