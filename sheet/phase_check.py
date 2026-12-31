from phase_flash import critical
import csv
def rows(file):
    with open('phase'+file+'.csv') as f:return [dict(r) for r in csv.DictReader(f)]
def span(v):return (min(v),max(v))
def delta(a,b,k):return int(a[k])-int(b[k])
if __name__=='__main__':
    phase=rows('')+rows('_noise')
    for r in phase:
        if int(r['accepted']):
            hits=list(map(int,r['ignitions'].split()))
            assert (float(r['fuel'])>=critical(.22,.01))==(0<int(r['emit'])<hits[1]),r
    print('first burn',sum(int(r['accepted']) for r in phase))
    local=rows('_local')
    ref={a['seed']:a for a in local if a['level']=='0'}
    assert len(ref)==12
    for level in ['0.4','0.42','0.48']:
        a=[r for r in local if r['level']==level]
        print(level,'advance',None if level=='0.4' else span([delta(ref[r['seed']],r,'emit') for r in a]),'next',span([delta(ref[r['seed']],r,'next_emit') for r in a]),*[span([int(r[k]) for r in a]) for k in ['t','earlier','later','missing','added']])
    tr=rows('_transfer')+rows('_early')
    ref={(r['seed'],r['ms']):r for r in tr if r['lead']=='0'}
    for l in ['3000','2500','2000','1000','500','100']:
        a=[r for r in tr if r['lead']==l]
        assert len(a)==8
        for r in a:
            assert (float(r['fuel'])>=critical(.3,int(r['ms'])/1000))==(int(r['second_emit'])>0),r
        print(l,sum(int(r['second_emit'])>0 for r in a),*[span([delta(ref[r['seed'],r['ms']],r,k) for r in a if int(r[k])]) if any(int(r[k]) for r in a) else '-' for k in ['second_emit','downstream']])
    for r in rows('_patch'):
        if r['r'] in ('-1','0','3'):assert r['active']=='1'
    for r in local:
        assert (r['emit']=='0')==(r['level']=='0.4')
    for r in rows('_memory'):
        d=int(r['far_kept'])-int(r['far_reset'])
        assert (16<=d<=56) if int(r['tap']) else d==0
    p={(r['seed'],r['reset'],r['blocked']):int(r['far_emit']) for r in rows('_path')}
    for r in rows('_sides'):
        s=r['seed']
        d=p[s,'0','0']-int(r['far_emit'])
        assert p[s,'1','1']==p[s,'1','0']
        if r['mask']=='toward':assert 8<=d<=43 and int(r['far_emit'])==p[s,'0','1']
        elif r['mask']=='away':assert d==0
        else:assert d>0
    for r in rows('_write'):
        if r['end']=='2000':assert (27<=int(r['remote'])<=57) if int(r['tap']) else int(r['remote'])<=5
    k=rows('_swap')
    print('swap',span([int(r['kept3'])-int(r['reset3']) for r in k if r['swap']=='1']))
    assert max(abs(delta(a,b,c)) for a,b in zip(k[::2],k[1::2]) for c in ['kept2','kept3','reset2','reset3'])<=5
    a=rows('_long')
    assert len(a)==120 and all(r['active']=='1' for r in a)
    for reset in ['0','1']:
        v=[list(map(int,r['times'].split())) for r in a if r['reset']==reset and r['x']=='30']
        print('light counts',reset,[sum(any(i<=t<i+600 for t in times) for times in v) for i in range(450,5850,600)])
        burns=[r for r in rows('_burn') if r['reset']==reset and 450<=int(r['ignition'])<5850]
        print('burns',len(burns),sum(r['emit']=='0' for r in burns))
        for r in burns:assert (float(r['fuel'])>=float(r['critical']))==(int(r['emit'])>0),r
    for m,total in zip(['none','tick','episode','always'],[93,93,98,103]):
        matches=[r for r in rows('_veto') if r['mode']==m]
        counts=[sum(450<=int(t)<5850 for t in r['times'].split()) for r in matches]
        print(m,sum(counts))
        assert len(matches)==12 and sum(counts)==total and max(counts)<=9
    for radius,n in zip([0,3,5,6,8,10],[0,0,3,6,8,9]):
        assert sum(r['active']=='0' for r in rows('_patch') if int(r['r'])==radius)==n
    for cut,count in enumerate([8,3,0]):
        a=[r for r in rows('_edge') if r['seed']!='0' and r['r']=='6' and int(r['cut'])==cut]
        print('edge',cut,sum(r['active']=='0' for r in a))
        assert len(a)==8 and sum(r['active']=='0' for r in a)==count
    a=rows('_untapped')
    assert len(a)==24 and all(r['active']=='1' for r in a)
    for r in a:
        times=list(map(int,r['times'].split()))
        assert all(sum(i<=t<i+600 for t in times)==1 for i in range(450,5850,600)),r
