"""Times in 10 ms ticks since Study 17's early checkpoint."""
from turn import load,advance,copy,np,csv,X,Y,centre,out

def run(base,t,r=0,xy=(20,20),end=1300,film=False,control=False):
    s=copy.deepcopy(base)
    x,y=xy
    mask=(X-x)**2+(Y-y)**2<=r*r
    on=s.flame>s.q-.02
    fuel=s.energy[y,x]
    accepted=s.strike(mask) if not control and t>=0 else np.zeros_like(mask)
    hits=[t] if accepted[y,x] else []
    light=[]
    frames=[]
    peak=0
    when=np.zeros_like(X)
    for i in range(max(t,0)+1,end+1):
        fired=advance(s)
        if fired[y,x]: hits.append(i)
        new=s.flame>s.q-.02
        if new[y,x] and not on[y,x]: light.append(i)
        if i<=850:
            when[new&~on&(when==0)]=i
            peak=max(peak,s.flame[y,x])
        on=new
        if film and i%5==0: frames.append((new,s.energy[y,x],s.flame[y,x],s.q[y,x]-.02))
        if not s.flame.any():break
    return [accepted.sum(),int(accepted[y,x]),fuel,peak,*[next((i for i in a if lo<i<=hi),0) for a in (hits,light) for lo,hi in [(190,850),(850,end)]],i,int(s.flame.any())," ".join(map(str,hits))],when,frames

def states(s,times):
    last=0
    for t in times:
        for _ in range(last,t):advance(s)
        yield t,s
        last=t

def scan(times,file,seeds):
    with open(file+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed t n accepted fuel peak ignite next_ignite emit next_emit end active ignitions'.split())
        for seed in seeds:
            base=load('6000')
            if seed:base.rng=np.random.default_rng(seed)
            w.writerow([seed,-1,*run(base,-1)[0]])
            for t,s in states(base,times):
                data,_,_=run(s,t)
                w.writerow([seed,t,*data])
                f.flush()

if __name__=='__main__':
    scan(sorted(set(range(200,601,5))|set(range(399,411))|set(range(574,584))),'phase',[0])
    scan([400,405,450,575],'phase_noise',range(2401,2409))
