"""A four-stroke pinwheel. Uniform sheet. No obstacles or pacemaker."""
from replay_lab import Sheet,advance,csv,np,out,row,log
Y,X=np.indices((81,81))-40
hands=dict(A=(-Y,X),B=(X,Y),C=(Y,X),D=(-X,Y))
masks={k:(u>=5)&(u<=36)&(v==0) for k,(u,v) in hands.items()}
tips={k:(u==25)&(v==0) for k,(u,v) in hands.items()}


def turn(seed,dt,word,beat,live,q=None,tail=40,film=False):
    s=Sheet(len(X),seed,dt)
    if q is not None:
        s.q[:]=q
    frames=[]
    stamps=[]
    hits=''
    last=np.zeros_like(X,bool)
    interval=round(beat/dt)
    end=(len(word)-1)*interval
    coords=[np.where(a) for a in tips.values()]
    for i in range(end+round(tail/dt)):
        if i<=end and i%interval==0:
            k=word[i//interval]
            hits+=k if s.strike(masks[k]).any() else '-'
        if live:
            advance(s)
        else:
            s.step()
        glow=s.flame>s.q-.02
        for k,xy in zip(tips,coords):
            if glow[xy].item() and not last[xy].item():
                stamps.append((round((i+1)*dt,5),k))
        last=glow
        if film and (i+1)%round(.1/dt)==0:
            frames.append(np.stack((s.flame*450,(.30-s.q)*3000)).clip(0,255).astype('uint8'))
        if i>=end and not s.flame.any():
            break
    return s.q,hits,stamps,np.array(frames),round((i+1-end)*dt,5),bool(s.flame.any())


def experiment(w,seed,dt,beat=1.6):
    for pattern in ['ABCD','ADCB']:
        for live in (True,False):
            tag=pattern+str(int(live))
            word=pattern*3
            a=turn(seed,dt,word,beat,live,film=seed==251)
            row(w,tag,seed,dt,word,beat,a)
            if live or pattern=='ABCD':
                r=turn(seed+9000,dt,'A',beat,True,a[0],film=seed==251)
                row(w,tag+'reset',seed,dt,'A',beat,r)


if __name__=='__main__':
    with open('dial.csv','w',newline='') as f:
        experiment(log(f),251,.005)
