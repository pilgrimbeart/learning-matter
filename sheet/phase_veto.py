"""Suppress incoming ignition only at the far detector on diagnostic copies."""
from phase_memory import *
from phase_check import rows

def replay(seed,at,w):
    t,s=branch(seed)
    s.strike(centre)
    ref=next(r for r in rows('_long') if int(r['seed'])==seed and r['reset']=='0' and r['x']=='30')
    if at is None:
        for mode in ('none','tick','episode','always'):
            w.writerow([seed,mode,0,0,len(ref['times'].split()),ref['times']])
        return
    for _ in range(t+1,at):advance(s)
    for mode,duration in [('none',0),('tick',1),('episode',100),('always',6001)]:
        a=copy.deepcopy(s)
        veto=[]
        hits=[int(x) for x in ref['times'].split() if int(x)<at]
        on=a.flame[20,30]>a.q[20,30]-.02
        film=[]
        def intercept(mask):
            if mask[20,30] and a.flame[20,30]==0 and .12<=a.energy[20,30]<.2:
                veto.append(i)
                mask[20,30]=False
            return normal(mask)
        normal=a.strike
        for i in range(at,6001):
            if i<at+duration:a.strike=intercept
            fuel=a.energy[20,30]
            fired=advance(a)
            if i<at+duration:del a.strike
            new=a.flame>a.q-.02
            if new[20,30] and not on:hits.append(i)
            on=new[20,30]
            if seed==2701:film.append((new,fuel,fired[20,30],veto[-1:]==[i]))
        if not duration:assert hits==list(map(int,ref['times'].split()))
        else:assert veto[0]==at
        w.writerow([seed,mode,at,len(veto),len(hits),' '.join(map(str,hits))])
        if film:
            z,e,h,v=zip(*film)
            np.savez(out/f'veto_{mode}',z=z,e=e,h=h,v=v)

if __name__=='__main__':
    with open('phase_veto.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed mode first refused count times'.split())
        for seed in range(2701,2713):
            at=next((int(r['ignition']) for r in rows('_burn') if int(r['seed'])==seed and r['reset']=='0' and float(r['fuel'])<.2),None)
            replay(seed,at,w)
            f.flush()
