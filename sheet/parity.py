"""Matched pairwise slot distributions and a single central read."""
from replay_lab import np,hub,perform,Sheet,advance,csv,X,Y
from itertools import permutations,combinations
from collections import Counter
from pathlib import Path

out=Path('results/parity')
out.mkdir(exist_ok=True)
pos=dict(hub,E=(5,30))
labels='BCDE'
sets=[[],[]]
for w in permutations(labels):
    sets[sum(x>y for x,y in combinations(w,2))%2].append(''.join(w))
for x,y in combinations(labels,2):
    for group in sets:
        assert Counter((w.index(x),w.index(y)) for w in group)==Counter(permutations(range(4),2))
tests=[(1409,.005),(1423,.005),(1427,.005),(1429,.005),(1433,.0025)]
d1=(X+Y==60)&(X!=30)
d2=(X==Y)&(X!=30)


def probe(q,seed,dt,film):
    s=Sheet(61,seed,dt)
    s.q[:]=q
    a=np.full(q.shape,np.inf)
    s.strike((X==30)&(Y==30))
    frames=[]
    for i in range(round(10/dt)):
        advance(s)
        a[(s.flame>s.q-.02)&np.isinf(a)]=(i+1)*dt
        if film and (i+1)%round(.1/dt)==0:
            frames.append(np.stack((s.flame*450,(.30-s.q)*3000)).clip(0,255).astype('uint8'))
        if not s.flame.any():
            break
    assert np.isfinite(a).all() and not s.flame.any()
    return a,frames


def run(seed,dt,k):
    name=['even1','odd1','even2','odd2'][k]
    stream=seed+100000*(k//2 if seed==1409 else k)
    words=np.random.default_rng(seed+k*100).permutation(sets[k%2])
    q=None
    for j,w in enumerate(words):
        q,hits,_,a,_,active=perform(pos,w,.6,stream+j*1000,dt,q,film=seed==1409 and k<2)
        assert not active and hits==w
        if len(a):
            np.save(out/f'{name}_{j}.npy',a)
    t,frames=probe(q,stream+50000,dt,seed==1409)
    np.savez(out/f'{name}_{seed}.npz',q=q,t=t,frames=frames)
    vals=[t[d1].mean(),t[d2].mean(),q[d1].mean(),q[d2].mean()]
    print(seed,name,np.round(vals,5),flush=True)
    return [seed,dt,name,stream,' '.join(words),*vals]


if __name__=='__main__':
    with open('parity.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('seed dt history stream schedule ne_sw nw_se q_ne_sw q_nw_se'.split())
        for s,dt in tests:
            for k in range(4):
                writer.writerow(run(s,dt,k))
                f.flush()
