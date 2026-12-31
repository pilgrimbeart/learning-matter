from phase import *

def play(s,t,r,x=6,y=23,end=2000,film=False,cut=0):
    a=copy.deepcopy(s)
    mask=(X-x)**2+(Y-y)**2<=r*r if r>=0 else np.zeros_like(X,bool)
    struck=a.strike(mask & (X>=cut))
    on=a.flame>a.q-.02
    times=[]
    frames=[]
    ever=np.zeros_like(on)
    for i in range(t+1,end+1):
        advance(a)
        new=a.flame>a.q-.02
        if new[20,20] and not on[20,20]:times.append(i)
        if i<=t+100:ever|=new
        on=new
        if film and i%10==0:frames.append(new)
        if not a.flame.any():break
    return [struck.sum(),(struck&ever).sum(),i,int(a.flame.any()),len(times),' '.join(map(str,times))],frames

def test(file,times,radii,seeds,end=2000,x=6,y=23):
    with open(file+'.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed t r x y accepted emitting end active returns times'.split())
        for t,s in states(load('6000'),times):
            for seed in seeds:
                a=copy.deepcopy(s)
                if seed:a.rng=np.random.default_rng(seed)
                for r in radii:
                    data,_=play(a,t,r,x,y,end)
                    w.writerow([seed,t,r,x,y,*data])
                    if not data[3]:print(seed,t,r,data,flush=True)
                f.flush()
if __name__=='__main__':
    test('phase_patch',range(0,600,50),[-1,0,3,5,6,8,10],[0])
