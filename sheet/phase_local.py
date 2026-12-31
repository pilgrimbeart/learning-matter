from phase import *

def local(seed,level,film=False):
    s=load('6000')
    s.rng=np.random.default_rng(seed)
    on=s.flame>s.q-.02
    z=np.zeros_like(X)
    times=[]
    frames=[]
    t=-1
    e=-1
    for i in range(1300):
        if level and t<0 and s.flame[20,20]==0 and s.energy[20,20]>=level:
            t=i
            e=s.energy[20,20]
            assert s.strike(centre).any()
        advance(s)
        new=s.flame>s.q-.02
        if 350<=i<850:z[new&~on&(z==0)]=i+1
        if i>=350 and new[20,20] and not on[20,20]:times.append(i+1)
        if film and (i+1)%10==0:frames.append(new)
        on=new
    return [t,e,z[20,20],next((u for u in times if u>850),0)],z,frames

if __name__=='__main__':
    with open('phase_local.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed level t fuel emit next_emit earlier later missing added'.split())
        for seed in range(2601,2613):
            for level in [0,.40,.42,.48]:
                row,z,_=local(seed,level)
                if not level:ref=z
                both=(z>0)&(ref>0)&~centre
                w.writerow([seed,level,*row,((z<=ref-10)&both).sum(),((z>=ref+10)&both).sum(),((z==0)&(ref>0)&~centre).sum(),((z>0)&(ref==0)&~centre).sum()])
            f.flush()
