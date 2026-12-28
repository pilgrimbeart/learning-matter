from turning import spiral, ProcessPoolExecutor, np, out
import csv
checks=[(9,23,.005,121,80),(-9,23,.005,121,80),(9,47,.0025,121,80),(11,23,.005,121,80),(0,23,.005,121,80)]

if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool:
        list(pool.map(spiral,checks))
    y,x=np.indices((121,121))-60
    ring=abs(np.hypot(x,y)-35)<=2
    unit=np.exp(1j*np.arctan2(y[ring],x[ring]))
    with open('spin.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['delay','seed','dt','last_frame_s','turns_20_to_80','min_coherence'])
        for d,s,dt,n,t in checks:
            a=np.load(out/f'spiral{d}_{s}.npy')
            row=[d,s,dt,len(a)/5]
            if len(a)==400:
                v=a[99:,ring]
                assert np.all(v.sum(1)>0)
                z=(v@unit)/v.sum(1)
                phase=np.unwrap(np.angle(z))
                row.extend([(phase[-1]-phase[0])/(2*np.pi),min(abs(z))])
            w.writerow(row)
            print(row)
