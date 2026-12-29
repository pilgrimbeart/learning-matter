"""Measure geometry separately from functional readout."""
from curve import out,np,tests,X,Y
import csv


def maps(seed,ms,x,h):
    return np.load(out/f'{seed}_{ms}_{h}_{x}.npy')


def shape():
    centre=np.rint(20+6.5*np.sqrt(1+(Y-20)**2/(100-6.5**2)))
    rows=(Y>=4)&(Y<=36)
    masks=[rows&(abs(X-centre)<=1),rows&(abs(X-27)<=1)]
    with open('curve_shape.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms x n history curved straight peak_middle peak_ends'.split())
        for s,m in tests:
            for x in (3,37):
                a,b=[maps(s,m,x,h) for h in ('met','apart')]
                assert np.all(np.diff(a,axis=0)<=0) and np.all(np.diff(b,axis=0)<=0)
                for h,v in [('met',.30-a),('apart',.30-b),('difference',b-a)]:
                    for n,z in enumerate(v):
                        peaks=[23+z[idx,23:37].mean(axis=0).argmax() for idx in
                               (slice(16,25),[4,5,6,7,8,32,33,34,35,36])]
                        w.writerow([s,m,x,n,h,*[z[k].mean() for k in masks],*peaks])
                print(s,m,x,'extra q x 1000 curved and straight, first and last',
                      np.round([[1000*(b[n]-a[n])[k].mean() for k in masks] for n in (0,-1)],2),peaks)


def report():
    data=np.genfromtxt('curve_read.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    for s,m in tests:
        for x in (0,3,37):
            a=data[(data['seed']==s)&(data['ms']==m)&(data['source']==x)]
            assert len(a)==24
            down=a[a['probe']=='down']['bottom'].reshape(2,6)
            flat=a[a['probe']=='flat']
            bend=(flat['centre']-flat['shoulders']).reshape(2,6)
            gain=down[1]-down[0]
            print(s,m,x,'down advantage',gain.mean().round(1),'wins',(gain>0).sum(),
                  'bend met/apart',bend.mean(1).round(1),'peak',flat['peak'].reshape(2,6).mean(1).round(3))


if __name__=='__main__':
    shape()
    report()
