"""One continuous sheet. Only external actions are strikes."""
from seed import X,Y,Sheet,advance,Path,np,csv
out=Path('results/quiet')
out.mkdir(parents=True,exist_ok=True)
top=Y==1


def trial(seed,ms,mask,touch=5000,read=6000,record=False,omit=False,state=None):
    s=Sheet(41,seed,ms/1000) if state is None else state
    old=np.zeros_like(top)
    times=np.zeros_like(X)
    first=np.zeros_like(X)
    frames=[]
    silent=0
    accepted=0
    for i in range((read+10000)//ms):
        t=i*ms
        if t==0 or (t==read and not omit):
            s.strike(top)
        if t==touch:
            accepted=s.strike(mask).sum()
        if t==read:
            energy=s.energy.copy()
            q=s.q.copy()
            ongoing=(s.flame>0).sum()
        advance(s)
        new=s.flame>s.q-.02
        start=new&~old
        if t<read:
            first[start&(first==0)]=t+ms
            if t>=touch:
                silent+=(new&mask).sum()
        else:
            times[start&(times==0)]=t+ms-read
        old=new
        if record and (t+ms)%50==0:
            frames.append(np.stack([s.flame*450,s.energy*255,new*255]).clip(0,255).astype('uint8'))
        if t>read and not s.flame.any() and (not record or t>=read+5500):
            break
    assert first.min()>0 and not s.flame.any()
    return times,energy,q,np.array(frames),[accepted,silent,ongoing]


if __name__=='__main__':
    for t in (4000,5000):
        for width in (0,1,3,5,7,9):
            a,e,q,_,info=trial(2001,10,abs(Y-20)<width/2,t)
            print(t,width,info,round(e[20].mean(),2),(a[[8,14,20,26,34]]>0).sum(1),a[34,20],flush=True)
