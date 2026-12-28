from relay_stats import summary,csv
import numpy as np


def report(path,mode):
    rows=[r for r in csv.DictReader(open(path)) if r.get('mode','fresh')==mode]
    for key in ['shift','lead']:
        signed=np.array([float(r[key])*(1 if (int(r['probe'])-int(r['left_axis']))%180 else -1)*(-1 if mode=='swap' else 1) for r in rows if r[key]])
        print(mode,key,len(rows),sum(signed>0),sum(signed==0),sum(signed<0),np.round([signed.min(),signed.mean(),signed.max()],4))


if __name__=='__main__':
    summary('relay.csv')
    for mode in ('paired','swap','same'):
        report('race.csv',mode)
    report('race_fresh.csv','fresh')
