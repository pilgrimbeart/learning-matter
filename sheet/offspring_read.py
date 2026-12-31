"""Frozen reads. Match future draws across all maps for each probe."""
from offspring_isolate import *

def fields(tag):
    maps=np.load(out/(tag+'.npz'))['maps']
    a,b,c=maps[-1]
    virgin=np.full_like(c,.30)
    keep=b==.30
    assert np.array_equal(maps[0,0],b)
    iso,noise=np.load(out/('iso'+tag+'.npy'))[-1]
    return dict(A=a,B=b,C=c,blank=virgin,
                Ae=np.where(keep,a,.30),Ce=np.where(keep,c,.30),
                line=np.where(strip,.30,iso),base=np.where(strip,.30,c),
                distant=np.where(remote,iso,.30),control=np.where(remote,c,.30),
                noise=np.where(remote,noise,.30))

def read(q,seed,ms,x,film=None):
    s=Sheet(41,seed,ms/1000)
    s.q[:]=q
    z=pulse(s,(X==x)&(Y==3),False,15,film)
    assert np.array_equal(q,s.q) and (z>0).all()
    return z

def trials(test,w):
    seed,ms,gap=test
    tag=f'{seed}_{ms}_{gap}'
    qs=fields(tag)
    pairs=[('A','C'),('B','blank'),('Ae','Ce'),('line','base'),('distant','control'),('noise','control')]
    for x in [20,32]:
        for rep in range(3):
            draws=seed*1000+500+rep
            data={}
            for arm,q in qs.items():
                if x==32 and arm in ['A','B','C','blank','Ae','Ce']:continue
                data[arm]=read(q,draws,ms,x)
            for name,base in pairs:
                if name not in data:continue
                d=data[base]-data[name]
                w.writerow([*test,x,draws,name,base,data[name][37,x],data[base][37,x],d[37,x],(d!=0).sum(),(abs(d)>=20).sum(),d.mean(),abs(d).mean(),abs(d).max()])
            np.savez_compressed(out/f'read{tag}_{x}_{rep}',**data)
if __name__=='__main__':
    with open('offspring_read.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms gap x draws case base arrival reference saved changed at_least_20 mean_saved mean_abs max_abs'.split())
        for test in tests:
            trials(test,w)
            f.flush()
            print(test,flush=True)
