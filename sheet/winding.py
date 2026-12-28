from turning import np,out
import csv


def analyse(d,s):
    a=np.load(out/f'spiral{d}_{s}.npy').astype(float)[99:]
    # Unwrapped angular centroid fails if the tip leaves the ring.
    # Measure winding of each pixel's local cycle on the outer perimeter.
    border=np.concatenate([a[:,0,:-1],a[:,:-1,-1],a[:,-1,:0:-1],a[:,:0:-1,0]],axis=1)
    ws=[]
    for j in range(10):
        z=np.exp(2j*np.pi*np.arange(30)/30)@border[30*j:30*j+30]
        ws.append(round(np.angle(np.roll(z,-1)*z.conj()).sum()/(2*np.pi)))
    times=20+.2*(np.flatnonzero(np.diff((a[:,60,60]>0).astype(int))>0)+1)
    print(d,s,ws,times)
    return [d,s,*ws,len(times),np.mean(np.diff(times))]


if __name__=='__main__':
    with open('winding.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['delay','seed',*[f'from_{t}s' for t in range(20,80,6)],'passes','period'])
        for d,s in [(9,23),(-9,23),(9,47)]:
            w.writerow(analyse(d,s))
