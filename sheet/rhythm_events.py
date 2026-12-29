"""Measure intervals between actual onsets rather than inferring them from counts."""
import csv
from collections import defaultdict
import numpy as np


def groups():
    g=defaultdict(lambda:defaultdict(list))
    with open('rhythm_rotate.csv') as f:
        for r in csv.DictReader(f):
            key=tuple(r[k] for k in ('seed','ms','axis','jitter'))
            g[key][r['site']].append(int(r['time']))
    return g


if __name__=='__main__':
    for key,sites in groups().items():
        assert len(sites['tap'])==30
        print(*key,[(k,len(v),round(np.median(np.diff(v))) if len(v)>1 else '-') for k,v in sites.items() if k!='tap'])


def summarize():
    g=groups()
    assert len(g)==18
    for jitter in ('0','100'):
        fast=[]
        slow=[]
        for (s,m,axis,j),sites in g.items():
            if j!=jitter:
                continue
            if axis=='none':
                assert all(len(sites[x])==1 for x in ('north','east','centre'))
                continue
            for key,store in [('north',fast if axis=='EW' else slow),('east',slow if axis=='EW' else fast)]:
                v=sites[key]
                store.append([len(v),np.median(np.diff(v))])
        for v in (fast,slow):
            print(jitter,np.min(v,axis=0),np.max(v,axis=0))


if __name__=='__main__' and len(groups())==18:
    summarize()
