"""Check paired histories and report descriptive totals."""
import csv
import numpy as np


def read(name):
    with open(name+'.csv') as f:
        return [{k:int(v) if v.isdigit() else v for k,v in r.items()} for r in csv.DictReader(f)]


rows=[r for r in read('shadow') if r['gap']==4800]
controls=read('shadow_controls')
assert len(rows)==21 and len(controls)==14
for i in range(7):
    a,b,c=rows[3*i:3*i+3]
    d,e=controls[2*i:2*i+2]
    assert len({(r['seed'],r['ms']) for r in [a,b,c,d,e]})==1
    assert d['shadow']==a['shadow'] and d['second_lit']+d['shadow']==625
    assert a['source']==b['source']>0 and a['residual']==0
    assert d['later_lit']==e['later_lit']==e['second_lit']==0
    assert c['reached']==625
    assert b['relit']==a['shadow']
for j in range(3):
    z=rows[j::3]
    print(z[0]['mode'],sum(r['relit'] for r in z),sum(r['shadow'] for r in z))
angles=read('shadow_angle')
assert len(angles)==9
ratio=[np.sqrt(float(r['l_across'])/float(r['l_along'])) for r in angles]
print('RMS spread ratio',min(ratio),max(ratio))
