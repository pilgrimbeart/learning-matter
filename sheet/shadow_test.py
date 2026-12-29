"""Test the causal role of a shadow without using interventions in the main run."""
from wings import run
from spot import prepare,centre,advance,np,X,Y,copy,out,csv
tests=[(2101,10),(2111,10),(2121,10),(2131,10),(2141,10),(2101,5),(2131,5)]
core=(abs(X-20)<=12)&(abs(Y-20)<=12)
sensors=[(20,10),(20,30),(10,20),(30,20)]  # row, column


def third(s,ms,record):
    film=[]
    t=np.zeros_like(X)
    old=s.flame>s.q-.02
    accepted=s.strike(centre).any()
    for i in range(10000//ms):
        advance(s)
        new=s.flame>s.q-.02
        t[new&~old&(t==0)]=(i+1)*ms
        old=new
        if record and (i+1)%(50//ms)==0:
            film.append(new.copy())
        if not s.flame.any():
            break
    return t,film,accepted


def test(w,seed,ms,gap,base):
    s=copy.deepcopy(base)
    skip=copy.deepcopy(base)
    record=seed==2101 and ms==10
    t,h,energy,f=run(s,ms,gap,n=2,record=record)
    run(skip,ms,gap,omit=1,n=2)
    assert t[0].min()>0 and not skip.flame.any()
    shadow=h[1]&core&(s.flame==0)
    assert not shadow[20,20]
    fixed=copy.deepcopy(s)
    fixed.energy[shadow]=skip.energy[shadow]
    active=(s.flame[core]>0).sum()
    print(seed,ms,gap,shadow.sum(),active,end=' ')
    results={}
    for tag,state in [('intact',s),('refuel',fixed),('omit',skip)]:
        a,b,ok=third(state,ms,record)
        values=[a[y,x] for y,x in sensors]
        print(tag,values[0].item(),values[1].item(),(a[core]>0).sum(),end=' ')
        w.writerow([seed,ms,gap,tag,shadow.sum(),active,int(ok),a[20,20],*values,
                    (a[core]>0).sum(),(a[shadow]>0).sum()])
        results[tag]=np.array(b)
    print(flush=True)
    if record:
        np.savez(out/f'test_{gap}',before=f,shadow=shadow,**results)


if __name__=='__main__':
    with open('shadow.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms gap mode shadow residual accepted source west east north south reached relit'.split())
        for seed,ms in tests:
            base=prepare(seed,ms,'pair',10)
            for gap in (4500,4800):
                test(w,seed,ms,gap,base)
            f.flush()
