"""All stimuli are single points. Observe silent fuel consumption."""
from seed import Sheet,advance,np,X,Y,csv,Path
out=Path('results/shadow')
out.mkdir(exist_ok=True,parents=True)
centre=(X==20)&(Y==20)


def step(s,n):
    for _ in range(n):
        advance(s)


def screen(seed,ms,origin):
    s=Sheet(41,seed,ms/1000)
    s.strike((X==origin)&(Y==20))
    start=None
    for i in range(10000//ms):
        advance(s)
        if start is None and s.flame[20,20]>0:
            start=(i+1)*ms
        if start is not None and (i+1)*ms>=start+5200:
            break
    import copy
    for gap in range(5200,5901,25 if ms==5 else 30):
        a=copy.deepcopy(s)
        end=start+gap
        step(a,(gap-5200)//ms)
        a.strike(centre)
        hit=np.zeros_like(centre)
        lit=hit.copy()
        for j in range(2400//ms):
            hit|=advance(a)
            lit|=a.flame>a.q-.02
            if not a.flame.any() or lit.sum()>100:
                break
        print(seed,origin,gap,end,lit.sum(),(hit&~lit).sum(),a.flame.any(),flush=True)


if __name__=='__main__':
    for origin in (20,3):
        screen(2101,10,origin)
