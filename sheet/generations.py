"""Carry only q to each generation. No learned site survives two generations."""
from offspring import Sheet,source,probe,pulse,np,csv,Path,X,Y,out as previous
from offspring_read import read
out=Path('results/generations')
out.mkdir(parents=True,exist_ok=True)
cases=[(s,10,8) for s in range(2801,2807)]+[(s,5,8) for s in (2801,2802)]+[(s,10,32) for s in (2801,2802)]

def setup(seed,ms):
    maps=np.load(previous/f'{seed}_{ms}_15.npz')['maps']
    parent=maps[0,[0,2]]
    end=maps[-1,[0,2]]
    return parent,end

def erase(parent,end):
    mask=(parent<.30).any(axis=0)
    child=end.copy()
    child[:,mask]=.30
    assert np.all(child[:,mask]==.30) and (end<=parent).all()
    return child,mask

def block(parent,seed,ms,n,g,record=False):
    sheets=[Sheet(41,seed,ms/1000) for _ in range(2)]
    for s,q in zip(sheets,parent):s.q[:]=q
    trace=[]
    for j in range(1,n+1):
        for s in sheets:
            s.rng=np.random.default_rng(seed*1000+1000_000+g*50+j)
            pulse(s,source)
        if record:trace.append(np.stack([s.q for s in sheets]))
    return np.stack([s.q for s in sheets]),trace

def save_stats(w,tag,g,child,mask):
    d=child[1]-child[0]
    w.writerow([*tag,g,mask.sum(),*(child<.3).sum(axis=(1,2)),(d!=0).sum(),(abs(d)>=.001).sum(),
                d.mean(),abs(d).mean(),abs(d).max()])

def experiment(tag,w):
    seed,ms,n=tag
    parent,end=setup(seed,ms)
    maps=[parent]
    traces={}
    save_stats(w,tag,0,parent,np.zeros_like(X))
    for g in range(1,6):
        if g>1:
            end,trace=block(parent,seed,ms,n,g,tag==(2801,10,8))
            if trace:traces[f'g{g}']=trace
        child,mask=erase(parent,end)
        maps.append(child)
        save_stats(w,tag,g,child,mask)
        parent=child
    np.savez_compressed(out/('%s_%s_%s'%tag),maps=maps,**traces)

if __name__=='__main__':
    with open('generations.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms waves generation erased marked_a marked_c unequal changed signed absolute peak'.split())
        for tag in cases:
            experiment(tag,w)
            f.flush()
            print(tag,flush=True)
