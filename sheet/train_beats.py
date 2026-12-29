"""One point on a trained or fresh sheet. Record emission onsets in fixed time windows."""
from spot import prepare,advance,centre,copy,np,X,Y,csv
from pathlib import Path
out=Path('results/beats')
out.mkdir(parents=True,exist_ok=True)
tests=[(2101,10),(2203,10),(2101,5)]
gaps=[3200,4500,4800,5600]
core=(X-20)**2+(Y-20)**2<=12**2
vertical=core&(abs(Y-20)>abs(X-20))
horizontal=core&(abs(Y-20)<abs(X-20))


def train_run(base,seed,ms,gap,omit,w,record=False):
    a=copy.deepcopy(base)
    on=np.zeros_like(core)
    history=[]
    movie=[]
    q=[]
    for beat in range(1,31):
        accepted=beat!=omit and a.strike(centre).any()
        hits=np.zeros_like(X)
        for i in range(gap//ms):
            advance(a)
            new=a.flame>a.q-.02
            hits+=new&~on
            on=new
            if record and (i+1)%(100//ms)==0:
                movie.append(new)
        history.append(hits)
        q.append(a.q.copy())
        w.writerow([seed,ms,gap,omit,beat,int(accepted),hits[20,20],hits.sum(),
                    hits[core].sum(),hits[vertical].sum(),hits[horizontal].sum(),
                    hits[Y==3].sum(),a.q.mean()])
    tail=[]
    times=[]
    for i in range(120000//ms):
        if not a.flame.any():
            break
        advance(a)
        if (i+1)%(100//ms)==0:
            lit=a.flame>a.q-.02
            tail.append(lit)
            times.append([lit.sum(),lit[20,20],lit[14,20],lit[20,26],a.q.mean()])
    elapsed=len(tail)*100
    np.savez(out/f'{seed}_{ms}_{gap}_{omit}',hits=history,q=q,movie=movie,tail=elapsed,after=tail,trace=times,active=a.flame.any())
    print(seed,ms,gap,omit,'tail',elapsed,'core',*[x[core].sum() for x in history],flush=True)


def header(w):
    w.writerow('seed ms gap omitted beat accepted centre total core vertical horizontal row3 mean_q'.split())


if __name__=='__main__':
    with open('train_beats.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        header(w)
        for seed,ms in tests:
            base=prepare(seed,ms,'pair',10)
            for gap in gaps:
                for omit in (0,15):
                    train_run(base,seed,ms,gap,omit,w,ms==10)
                f.flush()
