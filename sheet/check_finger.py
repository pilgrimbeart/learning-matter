"""Check the comparisons against the point-by-point records."""
import csv
from PIL import Image


def read(name,n):
    with open(name+'.csv') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==n*400
    return rows


def select(rows,name,seed=41,live=1,dt=.005):
    a=[r for r in rows if r['path']==name and int(r['seed'])==seed
       and int(r['learning'])==live and float(r['dt'])==dt]
    assert [float(r['time']) for r in a]==[j/10 for j in range(400)]
    return a


def peak(a):
    return max(int(r['peak_emitters']) for r in a[80:360])


laps=read('laps',18)
repeat=read('repeat_hand',5)
omissions=read('omission',6)
drift=read('wobble',9)
assert all(peak(drift[i:i+400])>1000 for i in range(0,len(drift),400))
for live,target in [(1,[0,1515,1937]),(0,[0,1485,1911])]:
    base=select(laps,'continuous',live=live)
    assert all(int(r['accepted']) for r in base[80:360])
    skips=[select(omissions,'skip'+str(j),live=live) for j in (35,36)]
    assert [peak(a) for a in [base]+skips]==target
    for j,a in zip((35,36),skips):
        assert [i for i in range(360) if a[i]['offered']=='0']==[j]
        assert float(a[j+40]['fuel_before'])>float(base[j+40]['fuel_before'])
for a,b in zip(select(laps,'continuous',53),select(omissions,'skip35',53)):
    assert all(a[k]==b[k] for k in a if k not in ('path','offered'))
assert sorted([peak(select(laps,'continuous'))]+
              [peak(repeat[i:i+400]) for i in range(0,len(repeat),400)])==[0,1,1759,1794,1815,1918]
for name in ['gestures','pause','noise','drift','omission']:
    with Image.open(name+'.gif') as im:
        assert im.n_frames>=95 and im.info['loop']==0
print('Gesture records, matched replays and five animations verified.')
