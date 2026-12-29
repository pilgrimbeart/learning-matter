"""Track which cells ignite under light but never emit during a particular wave."""
from trail import train
from shadow import advance,centre,step,X,Y,np,out,Sheet,csv
import copy


def pulse(a,ms,mask,period,film=None):
    a.strike(mask)
    hit=np.zeros_like(centre)
    lit=np.zeros_like(X)
    for i in range(period//ms):
        hit|=advance(a)
        new=a.flame>a.q-.02
        lit[new&(lit==0)]=(i+1)*ms
        if film is not None and (i+1)%(50//ms)==0:
            film.append(np.stack((new*255,a.energy*255,hit&(lit==0))).astype('uint8'))
        if not a.flame.any() and film is None:
            break
    return lit,hit&(lit==0)


def look(seed,ms):
    s=Sheet(41,seed,ms/1000)
    for n in range(1,11):
        s.strike(((X==10)|(X==30))&(Y==20))
        step(s,14000//ms)
        a=copy.deepcopy(s)
        a.strike(centre)
        step(a,4000//ms)
        for gap in range(4000,5701,50):
            b=copy.deepcopy(a)
            l,h=pulse(b,ms,centre,9000)
            if l.astype(bool).sum()>1 or h.any():
                print(seed,n,round(s.q[20,20],3),gap,(l>0).sum(),h.sum(),flush=True)
                np.savez(out/f'pilot_{seed}_{n}',l=l,h=h,q=s.q)
                break
            step(a,50//ms)


if __name__=='__main__':
    for seed in (2101,2111,2121):
        look(seed,10)
