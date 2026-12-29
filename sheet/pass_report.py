"""Count successful entries and exits without treating pixels as replicates."""
import csv
import numpy as np
from collections import Counter


def data(name):
    with open(name+'.csv') as f:
        return [{k:int(v) if v.isdigit() else v for k,v in r.items()} for r in csv.DictReader(f)]


def main():
    a=data('passage')
    assert len(a)==720
    b=[r for r in a if r['row']==34 and r['pulse']==1 and r['gap']==5200]
    diff=[f['centre']-t['centre'] for f,t in zip(b[::2],b[1::2])]
    print('first advance',diff,np.mean(diff))
    for gap in (5200,5400,5600,6000):
        z=[r for r in a if r['pulse']==2 and r['gap']==gap]
        print(gap,Counter((r['row'],r['count']) for r in z if r['history']=='trained' and r['row'] in (8,34)))
        assert all(f['count']==t['count'] for f,t in zip(z[::10],z[5::10]))
        assert all(len({v['count'] for v in z[i:i+10] if v['row'] in (8,34)})==1 for i in range(0,len(z),10))
    a=data('recovery')
    assert len(a)==900
    for d in (4000,4500,5000,6000):
        for m in ['rest','memory','fuel','both','intact']:
            z=[r for r in a if r['mode']==m and r['delay']==d]
            print(d,m,Counter((r['count'],s['count']) for r,s in zip(z[::5],z[4::5])))
    a=data('transition')
    assert len(a)==198
    assert all(r['entry']==41 for r in a)
    print(Counter((f['exit'],t['exit']) for f,t in zip(a[::2],a[1::2])))
    for i in range(0,198,66):
        print(a[i]['seed'],a[i]['ms'],[(r['delay'],r['mode'],r['exit']) for r in a[i:i+66] if r['rep']==3])


    a=data('sequence_pass')
    assert len(a)==48
    for m in ['both','intact']:
        print(m,Counter((r['history'],r['entry'],r['exit']) for r in a if r['mode']==m))


if __name__=="__main__":
    main()
