"""Matched silent stimulation and omissions."""
from quiet import trial,X,Y,np,out,csv

tests=[(2001,10),(2017,10),(2027,10),(2001,5)]
strip=abs(Y-20)<=1
masks={'none':X<0,'one':Y==20,'two':(Y==19)|(Y==20),'three':strip,
       'pixel':strip&~((X==20)&(Y==20)),'slit':strip&~((X>=20)&(X<=21))}
rows=[8,14,19,20,21,26,34]


def run(w,seed,ms):
    for touch,read in [(4000,6000),(5000,6000),(4000,9000),(4000,12000)]:
        for name in (list(masks)+['no_read'] if read==6000 else ['none','three']):
            mask=masks['three' if name=='no_read' else name]
            film=seed==2001 and ms==10
            a,e,q,f,info=trial(seed,ms,mask,touch,read,film,name=='no_read')
            if name=='none':
                base=a,e,q
            elif name!='no_read':
                assert np.array_equal(a[:9],base[0][:9])
                assert np.array_equal(e[~mask],base[1][~mask])
                assert np.array_equal(q,base[2])
            if film:
                np.savez(out/f'{name}_{touch}_{read}',frames=f,t=a)
            w.writerow([seed,ms,touch,read,name,*info,e[20,20],e[20].mean(),
                        *[(a[y]>0).sum() for y in rows],a[34,20],
                        a[34,a[34]>0].min() if a[34].any() else 0])
            print(seed,ms,touch,read,name,*info[:2],(a[20]>0).sum(),(a[34]>0).sum(),flush=True)


if __name__=='__main__':
    with open('quiet.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms touch read mask accepted lit_samples residual_flames centre_fuel row_fuel y8 y14 y19 y20 y21 y26 y34 centre_ms first_ms'.split())
        for test in tests:
            run(w,*test)
            f.flush()
