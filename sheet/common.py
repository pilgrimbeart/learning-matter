from selective_reads import fresh,load,Sheet,X,Y,csv,np

def run(q,ms,seed,dx=0,dy=0,film=None,light=None):
    s=Sheet(41,seed,ms/1000)
    s.q[:]=q
    s.strike((X==20+dx)&(Y==20+dy))
    hit=np.zeros_like(X)
    for i in range(8000//ms):
        low=s.flame<.30
        _,L=s.step()
        up=low&(s.flame>=.30)
        d=L[up]-4.5
        s.q[up]=.30-np.clip(np.where(d>=0,.75,.95)*(.30-s.q[up])+.01*np.maximum(d,0),0,.08)
        t=(i+1)*ms
        hit[(hit==0)&(s.flame>s.q-.02)]=t
        if light is not None:light.append(ends(s.flame>s.q-.02,14))
        if film is not None and t%50==0:film.append((s.flame.copy(),s.q.copy(),hit.copy()))
        if not s.flame.any():break
    assert not s.flame.any()
    return hit,t

def maps(t):
    m=load(t,'gentle','pair')
    return dict(initial=m[0],turned=m[0].T,pairs=m[12],apart=load(t,'gentle','alternating')[24],blank=np.full_like(m[0],.30))

def ends(hit,r):
    return [hit[20-r,20],hit[20+r,20],hit[20,20-r],hit[20,20+r]]

if __name__=='__main__':
    with open('common.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first condition dx dy noise radius cells extinction N S W E target lead strict exclusive'.split())
        for t in fresh:
            seed,ms,a=t
            for name,q in maps(t).items():
                axis=a^int(name in ('pairs','turned'))
                for dx,dy in [(0,0)]+([(1,0),(0,1)] if name in ('initial','pairs') else []):
                    for noise in range(seed*1000+701,seed*1000+704):
                        hit,end=run(q,ms,noise,dx,dy)
                        for r in (8,14,18):
                            e=ends(hit,r)
                            best,other=(e[2:],e[:2]) if axis else (e[:2],e[2:])
                            lead=(sum(other)-sum(best))/2 if min(e) else ''
                            w.writerow([*t,name,dx,dy,noise,r,np.count_nonzero(hit),end,*e,axis,lead,int(min(e)>0 and max(best)<min(other)),int(min(best)>0 and max(other)==0)])
            f.flush()
