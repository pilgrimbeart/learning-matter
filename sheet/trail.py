from shadow import *
import copy


def train(seed,ms,n):
    s=Sheet(41,seed,ms/1000)
    for _ in range(n):
        s.strike(((X==10)|(X==30))&(Y==20))
        step(s,14000//ms)
    assert s.energy.min()==1 and not s.flame.any()
    return s


def scan(s,ms):
    print('q',s.q[20,20],s.q[:,20].mean(),flush=True)
    s.strike(centre)
    step(s,4000//ms)
    for gap in range(4000,5801,100):
        a=copy.deepcopy(s)
        a.strike(centre)
        hit=np.zeros_like(centre)
        lit=hit.copy()
        for j in range(7000//ms):
            hit|=advance(a)
            lit|=a.flame>a.q-.02
            if not a.flame.any():
                break
        print(gap,lit.sum(),(hit&~lit).sum(),a.flame.any(),flush=True)
        step(s,100//ms)


if __name__=='__main__':
    s=train(2101,10,10)
    scan(s,10)
