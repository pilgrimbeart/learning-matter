"""Summarise paired effects, weighting histories equally. Verify erased regions."""
from generations_long import *

def fetch(name):
    with open('generations'+name+'.csv') as f:
        return list(csv.DictReader(f))

def summary(group,rows,reads):
    def select(records,g):
        return [r for r in records if tuple(int(r[k]) for k in ['seed','ms','waves']) in group and int(r['generation'])==g]
    for g in range(6):
        s=select(rows,g)
        r=select(reads,g)
        assert len(s)==len(group)
        assert len(r)==3*len(group)
        def stat(data,k):
            return np.mean([float(v[k]) for v in data])
        v=np.array([stat([a for a in r if a['seed']==str(seed)],'saved_ms') for seed,ms,n in group])
        print(g,round(stat(s,'changed'),2),round(stat(s,'absolute')*1000,5),round(stat(s,'signed')*1000,5),
              round(stat(r,'mean_abs_ms'),3),round(v.mean(),2),v.round(1))
        yield [g,stat(s,'changed'),stat(s,'absolute'),stat(s,'signed'),stat(r,'mean_abs_ms'),v.mean(),(v>0).sum(),(v==0).sum(),(v<0).sum()]

def validate(tags,rows,reads,checker):
    assert len(rows)==6*len(tags) and len(reads)==18*len(tags)
    for tag in tags:
        name='%s_%s_%s'%tag
        a=np.load(out/(name+'.npy')) if checker else np.load(out/(name+'.npz'))['maps']
        assert a.shape==(6,2,41,41)
        if not checker:
            parent,end=setup(*tag[:2])
            assert np.array_equal(parent,a[0]) and np.array_equal(erase(parent,end)[0],a[1])
        for g,pair in enumerate(a):
            if g:
                prior=(a[g-1]<.30).any(axis=0)
                assert (pair[:,prior]==.30).all()
            if checker:assert (pair[:,(X+Y)%2!=g%2]==.30).all()
            row,=[r for r in rows if tuple(int(r[k]) for k in ['seed','ms','waves','generation'])==(*tag,g)]
            assert (abs(pair[1]-pair[0])>=.001).sum()==int(row['changed'])
            if g and not checker:assert int(row['erased'])==prior.sum()
    for r in reads:
        assert int(r['blank_ms'])-int(r['collision_ms'])==int(r['saved_ms'])

if __name__=='__main__':
    with open('generations_summary.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('regime ms histories generation changed absolute signed map_abs_ms saved_ms earlier tied later'.split())
        for name,tags in [('',cases+extra),('_fixed',fixed+extra_fixed)]:
            rows=fetch(name)
            reads=fetch(name+'_read')
            validate(tags,rows,reads,bool(name))
            for ms,n in sorted(set(t[1:] for t in tags)):
                group=[t for t in tags if t[1:]==(ms,n)]
                regime='fixed'+str(n) if name else ('long' if n==32 else 'short')
                print(regime,ms)
                for line in summary(group,rows,reads):w.writerow([regime,ms,len(group),*line])
