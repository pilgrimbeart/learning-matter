"""Rested restart and continuous play. Time in simulated seconds."""
from chain import advance, Sheet, np
from pathlib import Path
import csv

out=Path('results/replay')
out.mkdir(exist_ok=True)
hub=dict(A=(30,30),B=(30,5),C=(55,30),D=(30,55))
square=dict(A=(10,10),B=(50,10),C=(50,50),D=(10,50))
Y,X=np.indices((61,61))


def perform(pos,word,beat,seed,dt=.005,q=None,live=True,tail=12,film=False,when=None,fine=False):
    s=Sheet(61,seed,dt)
    if q is not None:
        s.q[:]=q
    frames=[]
    stamps=[]
    hits=''
    mask={k:(X==x)&(Y==y) for k,(x,y) in pos.items()}
    last=np.zeros(s.q.shape,bool)
    interval=round(beat/dt)
    schedule={}
    for j,k in enumerate(word):
        tick=j*interval if when is None else round(when[j]/dt)
        schedule.setdefault(tick,[]).append(k)
    end=max(schedule)
    for i in range(end+round(tail/dt)):
        for k in schedule.get(i,()):
            hits+=k if s.strike(mask[k]).any() else '-'
        if live:
            advance(s)
        else:
            s.step()
        glow=s.flame>s.q-.02
        for k,(x,y) in pos.items():
            if glow[y,x] and not last[y,x]:
                stamps.append((round((i+1)*dt,5),k))
        last=glow
        if film and ((i+1)%round(.1/dt)==0 or (fine and 2.2 < (i+1)*dt < 2.6)):
            frames.append(np.stack((s.flame*450,(.30-s.q)*3000)).clip(0,255).astype('uint8'))
        if i>=end and not s.flame.any():
            break
    return s.q, hits, stamps, np.array(frames),round((i+1-end)*dt,5),bool(s.flame.any())


def row(w,tag,seed,dt,word,beat,res):
    q,hits,stamps,frames,tail,on=res
    ev=' '.join(k+str(t) for t,k in stamps)
    w.writerow([tag,seed,dt,word,beat,hits,ev,tail,int(on)])
    if len(frames):
        np.save(out/f'{tag}_{seed}.npy',frames)
    print(tag,hits,ev,tail,flush=True)


def log(f):
    w=csv.writer(f,lineterminator='\n')
    w.writerow('tag seed dt word beat accepted light tail active'.split())
    return w


def lesson(w,pos,word,beat,seed,dt,cue,tag,n=3):
    q=None
    for j in range(n):
        run=perform(pos,word,beat,seed+j*1000,dt,q,film=seed==211 and j==n-1)
        assert not run[-1]
        q=run[0]
        row(w,tag+str(j),seed,dt,word,beat,run)
    row(w,tag,seed,dt,cue,beat,perform(pos,cue,beat,seed+9000,dt,q,film=seed==211))


if __name__=='__main__':
    with open('replay_lab.csv','w',newline='') as f:
        w=log(f)
        for pos,cue,beat,names in [(hub,'A',.6,['ABCD','ADCB']),(square,'AB',1.4,['ABCD','ABDC'])]:
            row(w,cue+'blank',211,.005,cue,beat,perform(pos,cue,beat,9211,film=True))
            for word in names:
                lesson(w,pos,word,beat,211,.005,cue,cue+'_'+word)
        for beat in (1.4,2.4,3.4):
            for live in (True,False):
                word='ABCD'*5
                row(w,f'spin{beat}_{int(live)}',211,.005,word,beat,
                    perform(square,word,beat,211,live=live,tail=30,film=True))
