"""Look for frequency division locally and compare omission with timing noise."""
from train_beats import tests,gaps,out,np,core,vertical,horizontal


def data(s,m,g,o):
    return np.load(out/f'{s}_{m}_{g}_{o}.npz')


def report():
    for s,m in tests:
        for g in gaps:
            if not (out/f'{s}_{m}_{g}_15.npz').exists():
                continue
            p,b=[data(s,m,g,k) for k in (0,15)]
            a=p['hits']
            assert np.array_equal(a[:14],b['hits'][:14])
            assert np.array_equal(p['q'][:14],b['q'][:14])
            assert (np.diff(p['q'],axis=0)<=0).all()
            count=a[:,core].sum(1)
            large=count>220
            changes=large[1:]!=large[:-1]
            print(s,m,g,'centre',a[:,20,20].sum(),'large',large.sum(),
                  'flips',changes[5:].sum(),'vertical',a[:,14,20].sum(),'side',a[:,20,26].sum(),
                  'tail',int(p['tail']),'delta',round(abs(p['q'][-1]-b['q'][-1]).mean(),6))
            for z in (a,b['hits']):
                print(' '.join(''.join(map(str,v)) for v in
                       [z[:,14,20],z[:,20,26],(z[:,core].sum(1)>220).astype(int)]))


if __name__=='__main__':
    report()
