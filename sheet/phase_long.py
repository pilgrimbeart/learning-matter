from phase_memory import *
sites=[(30,20),(20,20),(10,20),(20,10),(20,30)]
from phase_flash import critical
from functools import lru_cache
threshold=lru_cache(None)(critical)
with open('phase_long.csv','w',newline='') as f, open('phase_burn.csv','w',newline='') as g:
    burn=csv.writer(g,lineterminator='\n')
    burn.writerow('seed reset ignition fuel q critical emit'.split())
    w=csv.writer(f,lineterminator='\n')
    w.writerow('seed reset x y end active times'.split())
    for seed in range(2701,2713):
        t,base=branch(seed)
        for reset in [0,1]:
            s=copy.deepcopy(base)
            if reset:s.q[20,20]=.30
            s.strike(centre)
            hits=[[] for _ in sites]
            on=s.flame>s.q-.02
            frames=[]
            events=[]
            for i in range(t+1,6001):
                fuel=s.energy[20,30]
                q=s.q[20,30]
                if advance(s)[20,30]:
                    events.append([i,fuel,q,threshold(q,s.dt),0])
                new=s.flame>s.q-.02
                for j,(x,y) in enumerate(sites):
                    if new[y,x] and not on[y,x]:hits[j].append(i)
                if new[20,30] and not on[20,30]:
                    events[-1][-1]=i
                on=new
                if seed==2701 and i%10==0:frames.append(new)
                if not s.flame.any():break
            for (x,y),times in zip(sites,hits):
                w.writerow([seed,reset,x,y,i,int(s.flame.any()),' '.join(map(str,times))])
            for event in events:burn.writerow([seed,reset,*event])
            if frames:np.save(out/f'phase_long{reset}',frames)
            f.flush()
