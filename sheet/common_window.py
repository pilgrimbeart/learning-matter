from common import *
def windows(t,k,dx,dy,i):
    q=maps(t)[k]
    seed,ms,a=t
    light=[]
    run(q,ms,seed*1000+i,dx,dy,light=light)
    z=np.array(light)[10//ms-1::10//ms]
    v=z[:,:2]
    h=z[:,2:]
    if a^(k=='pairs'):v,h=h,v
    return set(10*(np.where(v.all(1)&~h.any(1))[0]+1))

if __name__=='__main__':
    with open('common_window.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first condition dx dy stream sample_ms success valid_ms'.split())
        common=None
        for t in fresh:
            for i in range(701,704):
                z=windows(t,'initial',0,0,i)
                common=z if common is None else common&z
                w.writerow([*t,'initial',0,0,i,'','',' '.join(map(str,sorted(z)))])
        print(sorted(common),flush=True)
        if common:
            sample=sorted(common)[len(common)//2]
            for t in fresh:
                for i in range(801,806):
                    for k,dx,dy in [('initial',0,0),('initial',1,0),('initial',0,1),('pairs',0,0),('blank',0,0)]:
                        z=windows(t,k,dx,dy,i)
                        w.writerow([*t,k,dx,dy,i,sample,int(sample in z),' '.join(map(str,sorted(z)))])
