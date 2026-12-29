"""Rotate the two training points only. All distances use the same central disc."""
from shadow_test import run,advance,np,out,X,Y,csv,centre
from shadow import step,Sheet


def rotation(seed,ms,dx,dy):
    a=Sheet(41,seed,ms/1000)
    for _ in range(10):
        a.strike(((X==20-dx)&(Y==20-dy))|((X==20+dx)&(Y==20+dy)))
        step(a,14000//ms)
    t,h,e,f=run(a,ms,4800,n=2,record=True)
    disc=(X-20)**2+(Y-20)**2<=144
    silent=h[1]&disc&(a.flame==0)
    a.strike(centre)
    lit=np.zeros_like(centre)
    after=[]
    for i in range(6000//ms):
        advance(a)
        new=a.flame>a.q-.02
        if (i+1)*ms<=2500:
            lit|=new
        if (i+1)%(50//ms)==0:
            after.append(new)
    if seed==2153 and ms==10:
        np.savez(out/f'rotate_{dx}_{dy}',before=f,after=after,silent=silent)
    along=((X-20)*dx+(Y-20)*dy)**2/(dx*dx+dy*dy)
    across=((X-20)*dy-(Y-20)*dx)**2/(dx*dx+dy*dy)
    def stats(m):
        return [m.sum(),along[m].mean() if m.any() else '',across[m].mean() if m.any() else '']
    return [seed,ms,dx,dy,*stats(silent),*stats(lit&disc)]


if __name__=='__main__':
    with open('shadow_angle.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms dx dy silent s_along s_across lit l_along l_across'.split())
        for seed,ms in [(2153,10),(2161,10),(2153,5)]:
            for dx,dy in [(10,0),(7,7),(0,10)]:
                w.writerow(rotation(seed,ms,dx,dy))
                f.flush()
