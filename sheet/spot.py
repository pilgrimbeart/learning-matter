from shadow_lab import *


def prepare(seed,ms,mode,n):
    s=Sheet(41,seed,ms/1000)
    masks=[]
    for dx,dy in [(10,0),(0,10),(7,7),(7,-7)]:
        masks.append(((X==20+dx)&(Y==20+dy))|((X==20-dx)&(Y==20-dy)))
    for i in range(n):
        mask={'rotate':masks[i%4],'ring':np.logical_or.reduce(masks),'pair':masks[0]}[mode]
        s.strike(mask)
        step(s,14000//ms)
    assert s.energy.min()==1 and not s.flame.any()
    return s


def launch(a,ms,gap):
    a.strike(centre)
    step(a,gap//ms)
    assert not a.flame.any()


if __name__=='__main__':
    for mode in ('rotate','ring'):
        for n in (4,6,8):
            s=prepare(2101,10,mode,n)
            for gap in (4200,4400,4600,4800,5000):
                a=copy.deepcopy(s)
                launch(a,10,gap)
                l,h=pulse(a,10,centre,9000)
                print(mode,n,round(s.q[20,20],3),gap,(l>0).sum(),h.sum(),flush=True)
