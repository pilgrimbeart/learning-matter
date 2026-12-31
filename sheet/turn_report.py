"""Summarise early perturbations relative to the undisturbed continuation."""
import csv
from turn import np,out


def read(name):
    with open(name+'.csv') as f:
        return [{k:int(v) if v.lstrip('-').isdigit() else v for k,v in r.items()} for r in csv.DictReader(f)]


def events(row):
    return np.fromstring(str(row['times']),sep=' ',dtype=int)


def early():
    rows=read('turn_scan')
    for x in [9,11,7,1,20,35]:
        subset=[r for r in rows if r['x']==x]
        print(x,*[sum(r[k] for r in subset) for k in ['accepted','changed','active']])
    def frame(r):
        return np.load(out/f"{r['offset']}_{r['x']}_{r['y']}.npy")
    deviations=[]
    for r in rows:
        if r['x']==-1:
            ref=r
            continue
        a,b=frame(ref),frame(r)
        score=np.sum(a[:len(b)]!=b,axis=(1,2))
        t=events(r)
        u=events(ref)
        deviations.append([round(score.mean(),2),int(score.max()),r['offset'],r['x'],r['y']])
        if len(t)!=len(u) or np.any(abs(t-u)>15):
            print('timing',r['offset'],r['x'],u,t)
    print(sorted(deviations,reverse=True)[:5])


if __name__=='__main__':
    early()


def verify():
    scan=read('turn_scan')
    assert len(scan)==84 and min(r['plus'] for r in scan)==100
    assert all(r['active'] for r in scan)
    trials=[r for r in scan if r['x']>=0]
    print('attempts, accepted, different films',len(trials),sum(r['accepted'] for r in trials),sum(r['changed'] for r in trials))
    z=read('turn_noise')
    assert len(z)==48
    for a,b in zip(z[::2],z[1::2]):
        assert a['seed']==b['seed'] and b['accepted']==1
        if a['case']=='miss':
            assert a['returns']==2 and b['returns']==1
            assert abs(events(a)[-1]-events(b)[-1])<=1
        else:
            assert a['elapsed']==b['elapsed'] and not b['active']
    late=read('turn_late')
    assert len(late)==48 and sum(z['end']!=1549 for z in late)==1
    restart=read('turn_restart')
    assert len(restart)==30 and max(z['returns'] for z in restart)==1
    assert max(z['elapsed'] for z in restart)==607
    h=read('turn_history')
    assert len(h)==9 and sum(z['active'] for z in h)==1
    a,b=[np.load(out/('250_'+h+'.npy')) for h in ('-1_-1','20_20')]
    print('max simultaneous difference', (a!=b).sum((1,2)).max())


if __name__=='__main__':
    verify()
