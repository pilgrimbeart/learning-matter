"""Recompute the summary from the two tables."""
import csv


def data(name):
    with open(name+'.csv') as f:
        return list(csv.DictReader(f))


a=data('quiet')
assert len(a)==72
for r in a:
    assert r['lit_samples']=='0'
    if r['mask']=='no_read':
        assert r['y8']==r['y34']=='0'
        continue
    assert r['y8']==r['y14']=='41'
    blocked=r['mask']=='three' and r['read']=='6000'
    assert int(r['y34'])==(0 if blocked else 41)
    if r['mask']=='pixel':
        assert [int(r[y]) for y in ('y19','y20','y21')]==[0,1,0]
    if r['mask']=='two':
        assert r['y19']==r['y20']=='0'
b=data('quiet_learning')
assert len(b)==78 and all(r['entry']=='41' and r['lit_samples']=='0' for r in b)
for i in range(0,len(b),26):
    z=b[i:i+26]
    for h in ('rest','trained'):
        print(z[0]['seed'],z[0]['ms'],h,[r['read'] for r in z if r['history']==h and r['exit']=='41'])
