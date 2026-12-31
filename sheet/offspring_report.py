"""Checks on the paired treatments. Summaries give equal weight to sheets."""
from offspring_read import *
def rows(name):
    with open('offspring'+name+'.csv') as f:return list(csv.DictReader(f))

def report():
    raw=rows('')
    assert len(raw)==len(tests)*33*3
    for test in tests:
        tag='%s_%s_%s'%test
        maps=np.load(out/(tag+'.npz'))['maps']
        a,b,c=maps.transpose(1,0,2,3)
        iso=np.load(out/('iso'+tag+'.npy'))
        assert (a[0]==b[0]).all() and (b==b[0]).all() and (c[0]==.30).all()
        assert (a[0]<.3).any() and np.all(np.diff(maps,axis=0)<=0)
        assert np.all(np.diff(iso,axis=0)<=0)
        assert np.array_equal(a[0][strip],iso[0,0][strip])
        assert (iso[0,0][~strip]==.3).all()
        qs=fields(tag)
        assert (qs['Ae'][b[0]<.30]==.3).all() and (qs['Ce'][b[0]<.30]==.3).all()
        assert (qs['distant'][~remote]==qs['control'][~remote]).all()
        print(tag,'original sites',int((b[0]<.3).sum()),'new',int(((abs(a[-1]-c[-1])>=.001)&(b[0]==.30)).sum()))
    for prefix in ['','iso']:
        def fetch(g):
            path=out/(prefix+f'2801_10_{g}'+('.npy' if prefix else '.npz'))
            return np.load(path) if prefix else np.load(path)['maps']
        assert np.array_equal(fetch(15),fetch(19))
    results=rows('_read')
    assert len(results)==len(tests)*3*9
    for x in ('20','32'):
        for case in ['A','B','Ae','line','distant','noise']:
            for ms in ['10','5']:
                rr=[r for r in results if r['case']==case and r['x']==x and r['ms']==ms and r['gap']=='15']
                if not rr:continue
                means=np.array([np.mean([float(r['saved']) for r in rr if r['seed']==s]) for s in sorted(set(r['seed'] for r in rr))])
                print(x,case,ms,'saved',means.round(1),'mean',round(means.mean(),2),'map abs',round(np.mean([float(r['mean_abs']) for r in rr]),2),'changed',round(np.mean([int(r['changed']) for r in rr])))
if __name__=='__main__':report()

if __name__=='__main__':
    reverse=rows('_reverse')
    assert len(reverse)==198
    for r in reverse:
        if r['wave']=='32':
            left_count,right_count=int(r['left']),int(r['right'])
            assert min(left_count,right_count)<=2 and max(left_count,right_count)>=112
            assert (left_count>right_count)==(r['x']=='32')
    col=rows('_column')
    assert len(col)==60
    for k in ['18','22']:
        for group in ['original','held','fine']:
            subset=[int(r['saved_ms']) for r in col if r['x']==k and
                    ('fine' if r['ms']=='5' else 'held' if int(r['seed'])>2806 else 'original')==group]
            print(k,group,np.mean(subset))
    for r in rows('_read'):
        assert int(r['reference'])-int(r['arrival'])==int(r['saved'])
