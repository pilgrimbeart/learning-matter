from phase import *
import math

def critical(q,dt):
    lo,hi=.12,1.
    h=dt/.8
    for _ in range(45):
        e=(lo+hi)/2
        f=.12
        while e>0 and f>=.06 and f<=q-.02:
            f+=(e-f)*(-math.expm1(-h))
            e-=3*h*f
            if e<=0:break
            e=min(e,1-.144*h)+.144*h
        if f>q-.02:hi=(lo+hi)/2
        else:lo=(lo+hi)/2
    return hi

def trace(t,seed=0):
    s=load('6000')
    if seed:s.rng=np.random.default_rng(seed)
    on=s.flame>s.q-.02
    first=np.zeros_like(X)
    lights=[]
    burning=False
    flash=[]
    for i in range(851):
        if i==t:
            burning=bool(s.strike(centre).any())
        light=np.clip((s.flame[20,20]-s.q[20,20]+.02)/.04,0,1)
        if burning:
            flash.append(light)
        if i>=390:lights.append((on,s.flame[20,20],light))
        newhit=advance(s)
        if not s.flame[20,20] or newhit[20,20]:burning=False
        new=s.flame>s.q-.02
        if 390<=i<850:first[new&~on&(first==0)]=i+1
        on=new
    return lights,first,flash

if __name__=='__main__':
    print(critical(.22,.01),critical(.30,.01),critical(.30,.005))
    with open('phase_flash.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed t peak_fraction equivalent_full_ms centre changed_other earlier_other later_other missing_other added_other'.split())
        for seed in [0,*range(2401,2409)]:
            for t in [-1,404,405,450,575]:
                _,z,a=trace(t,seed)
                if t==-1:ref=z
                both=(z>0)&(ref>0)&~centre
                w.writerow([seed,t,max(a,default=0),sum(a)*10,z[20,20],((z!=ref)&~centre).sum(),((z<ref)&both).sum(),((z>ref)&both).sum(),((z==0)&(ref>0)&~centre).sum(),((z>0)&(ref==0)&~centre).sum()])
