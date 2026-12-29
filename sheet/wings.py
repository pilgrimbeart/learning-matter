"""Train with one opposing pair, then use only one point."""
from spot import prepare,centre,advance,np,X,Y,copy,out,csv


def run(s,ms,gap,omit=-1,n=5,record=False):
    films=[]
    ts=[]
    hs=[]
    energies=[]
    for k in range(n):
        energies.append(s.energy.copy())
        if k!=omit:
            s.strike(centre)
        t=np.zeros_like(X)
        hit=np.zeros_like(centre)
        for i in range(gap//ms):
            hit|=advance(s)
            new=s.flame>s.q-.02
            t[new&(t==0)]=(i+1)*ms
            if record and (i+1)%(50//ms)==0:
                films.append(np.stack([new,hit&(t==0)]).astype('uint8'))
        ts.append(t)
        hs.append(hit&(t==0))
    return np.array(ts),np.array(hs),np.array(energies),np.array(films)


if __name__=='__main__':
    for seed in (2101,2111,2121):
        a=prepare(seed,10,'pair',10)
        for gap in (4500,4800,5200):
            t,h,e,f=run(copy.deepcopy(a),10,gap,record=True)
            np.savez(out/f'wings_{seed}_{gap}',t=t,h=h,e=e,f=f)
            print(seed,gap,(t>0).sum((1,2)),h.sum((1,2)),flush=True)
