"""Recalculate the comparisons and verify raw and rendered study outputs."""
from parity import tests,sets,csv,np,out
from parity_stats import fields,dist,names
from PIL import Image

with open('parity.csv') as f:
    rows=list(csv.DictReader(f))
assert len(rows)==20
for r in rows:
    assert sorted(r['schedule'].split())==sorted(sets[int(r['history'].startswith('odd'))])
print('All 20 schedules checked against both balanced sets.')
for measure in ['ne_sw','q_ne_sw']:
    other=measure.replace('ne_sw','nw_se')
    for s,dt in tests:
        a=[float(r[measure])-float(r[other]) for r in rows if int(r['seed'])==s]
        direction=1 if measure=='ne_sw' else -1
        print(measure,s,np.round(a,4),sum(v*direction*(-1)**k>0 for k,v in enumerate(a)))
with open('parity_maps.csv') as f:
    stats=list(csv.DictReader(f))
for key in ('t','q'):
    a=[r for r in stats if r['measure']==key and int(r['seed'])!=1409]
    assert len(a)==16
    hit=sum(r['history'].startswith(r['prediction']) for r in a)
    print(key,'maps',hit,'of 16')
    assert hit=={'q':16,'t':14}[key]
    if key=='t':
        local=[r for r in a if int(r['seed'])!=1423]
        score=sum((float(r['site'])-float(r['quarter_turn']))*(1 if r['history'].startswith('even') else -1)>0 for r in local)
        print('two sites',score,'of',len(local))
with open('parity_single.csv') as f:
    singles=list(csv.DictReader(f))
assert len(singles)==2
for r in singles:
    x,y=np.load(out/f"sums_{r['seed']}.npy")
    assert (abs(x-y)>1e-12).sum()==int(r['cells'])
    print('single',r['seed'],r['cells'],r['largest'])
for k,group in enumerate(sets):
    total=sum(np.load(out/f'change_{w}.npy') for w in group)
    assert np.allclose(total,np.load(out/'sums_1501.npy')[k])
for name in ['training','read','atlas','single']:
    with Image.open(f'parity_{name}.gif') as im:
        assert im.is_animated and im.info['loop']==0
held=[r for r in rows if int(r['seed'])!=1409]
assert sum((float(r['q_ne_sw'])<float(r['q_nw_se']))==r['history'].startswith('even') for r in held)==16
assert sum((float(r['ne_sw'])>float(r['nw_se']))==r['history'].startswith('even') for r in held)==6
assert score==9
m=[np.subtract(*np.load(out/f'sums_{s}.npy')).ravel() for s in (1501,1511)]
print('Correlation of single-lesson contrasts',np.corrcoef(*m)[0,1])
