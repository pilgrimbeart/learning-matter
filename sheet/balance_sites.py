"""Export four points and whole-sheet errors, including the discovery seed."""
from local_balance import fresh,sample,out,np,csv
from balance import tests


def measurements():
    with open('balance_sites.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('mode seed group top1 bottom1 top2 bottom2 delta1 delta2'.split())
        for mode in ('hub','outer','fresh'):
            seeds=fresh if mode=='fresh' else [s for s,_ in tests]
            for s in seeds:
                for g in ('XY' if mode=='fresh' else 'XYR'):
                    a=sample(np.load(out/f'{mode}_{s}_{g}_A.npy'))
                    d,e=round(a[0]-a[1],5),round(a[2]-a[3],5)
                    w.writerow([mode,s,g,*a,d,e])
                    print(mode,s,g,d,e)


if __name__=='__main__':
    measurements()
