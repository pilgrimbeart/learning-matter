"""Balanced sets of four-tap lessons. All measurements passive."""
from replay_lab import np,hub,perform,Sheet,advance,csv,X,Y
from itertools import permutations
from collections import Counter
from pathlib import Path

out=Path('results/balance')
out.mkdir(exist_ok=True)
sets=[('ABCD','ACDB','ADBC'),('ABDC','ACBD','ADCB')]
tests=[(1201,.005),(1213,.005),(1217,.005),(1231,.0025)]


def schedule(seed):
    rng=np.random.default_rng(seed)
    idx=[int(i) for _ in range(3) for i in rng.permutation(3)]
    groups=[[s[i] for i in idx] for s in sets]
    assert set(sum(groups,[]))=={'A'+''.join(p) for p in permutations('BCD')}
    assert all(x[:2]==y[:2] and x[2:]==y[2:][::-1] for x,y in zip(*groups))
    for group in groups:
        for i in (1,2,3):
            assert Counter(w[i] for w in group)==dict(B=3,C=3,D=3)
    return groups+[groups[0][::-1]]


def train(words,seed,dt,mode):
    q=None
    for i,w in enumerate(words):
        omit=int(mode=='outer')
        s=seed+1000*(i if mode!='lock' else i//3)
        r=perform(hub,w[omit:],.6,s,dt,q,when=[0,.6,1.2,1.8][omit:])
        assert not r[-1] and r[1]==w[omit:]
        q=r[0]
    return q


def read(q,cue,seed,dt,film):
    s=Sheet(61,seed+90000,dt)
    s.q[:]=q
    a=np.full(q.shape,np.inf)
    frames=[]
    for i in range(round(9/dt)):
        for j,k in enumerate(cue):
            if i==round(j*.6/dt):
                x,y=hub[k]
                assert s.strike((X==x)&(Y==y)).any()
        advance(s)
        a[(s.flame>s.q-.02)&np.isinf(a)]=(i+1)*dt
        if film and (i+1)%round(.1/dt)==0:
            frames.append(np.stack((s.flame*450,(.30-s.q)*3000)).clip(0,255).astype('uint8'))
        if not s.flame.any():
            break
    assert np.isfinite(a).all()
    return np.round(a,5),np.array(frames)


def run(w,seed,dt,mode):
    for group,words in zip('XYR',schedule(seed)):
        q=train(words,seed,dt,mode)
        tag=f'{mode}_{seed}_{group}'
        np.save(out/(tag+'.npy'),q)
        for cue in ('A','AB','AC','AD'):
            a,frames=read(q,cue,seed,dt,seed==1201)
            np.save(out/f'{tag}_{cue}.npy',a)
            if frames.size:
                np.save(out/f'{tag}_{cue}_film.npy',frames)
            times={k:a[y,x] for k,(x,y) in hub.items()}
            target=next(z for z in words if z.startswith(cue)) if len(cue)==2 else ''
            win=int(times[target[2]]<times[target[3]]) if target else ''
            w.writerow([mode,seed,dt,group,' '.join(words),cue,target,win,*times.values()])
        print(tag,flush=True)


def writer(f):
    w=csv.writer(f,lineterminator='\n')
    w.writerow('mode seed dt group lessons cue target correct A B C D'.split())
    return w


if __name__=='__main__':
    for s,_ in tests:
        schedule(s)
    with open('balance.csv','w',newline='') as f:
        w=writer(f)
        for s,dt in tests:
            run(w,s,dt,'hub')
            f.flush()
