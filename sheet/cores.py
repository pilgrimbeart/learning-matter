"""Look for signed phase winding in 6 s of recorded flame. Observer only."""
from echoes import np,out,csv
from scipy.ndimage import gaussian_filter


def wind(a):
    # Approximate first harmonic over thirty frames with positive phase for later passage.
    field=np.einsum('t,tyx->yx',np.exp(2j*np.pi*np.arange(30)/30),a)/30
    z=gaussian_filter(field,1)
    right=np.angle(z[:,1:]*np.conj(z[:,:-1]))
    down=np.angle(z[1:,:]*np.conj(z[:-1,:]))
    return np.rint((right[:-1]+down[:,1:]-right[1:]-down[:,:-1])/(2*np.pi)).astype(int)


def rings(a,r):
    # Check winding on larger contours, excluding true boundaries.
    from scipy.ndimage import uniform_filter
    w=wind(a)
    k=2*r+1
    bigger=np.rint(uniform_filter(w.astype(float),k,mode='constant')*(k*k)).astype(int)
    valid=np.zeros_like(w,dtype=bool)
    valid[r:-r,r:-r]=True
    return np.where((w==bigger)&valid,w,0)


if __name__=='__main__':
    with open('cores.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['trial','end_s','positive','negative','xy_sign'])
        for p in sorted(out.glob('after*.npz')):
            a=np.load(p)['frames']
            if len(a)<410 or p.stem.endswith('short'):
                continue
            for i in range(270,421,30):
                w=rings(a[i-30:i],5)
                points=' '.join(f'{x},{y},{w[y,x]}' for y,x in zip(*np.where(w)))
                writer.writerow([p.stem,i*.2,(w>0).sum(),(w<0).sum(),points])
