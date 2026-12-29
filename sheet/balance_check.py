from balance import tests,sets,np,out,csv,schedule,hub


def check(mode):
    source='balance.csv' if mode=='hub' else 'outer_balance.csv'
    with open(source) as f:
        rows={(int(r['seed']),r['group'],r['cue']):r for r in csv.DictReader(f)}
    print(mode,'records',len(rows))
    changes=[]
    paired=[]
    wins=[]
    for seed,dt in tests:
        if (seed,'R','AD') not in rows:
            continue
        for g,words in zip('XYR',schedule(seed)):
            base=rows[seed,g,'A']
            assert base['lessons'].split()==words
            for cue in ('AB','AC','AD'):
                r=rows[seed,g,cue]
                if g!='R':
                    wins.append(int(r['correct']))
                    changes.extend([float(r[k])-float(base[k]) for k in 'BCD' if k not in cue])
                if g=='X':
                    paired.append(int(r['correct'])+int(rows[seed,'Y',cue]['correct']))
    assert len(rows)==48 and changes==[0]*48
    assert sum(wins)==(9 if mode=='hub' else 11)
    print('strict',sum(wins),len(wins),'paired',paired,'changes',np.count_nonzero(changes),len(changes))
    for suffix in ('','_A'):
        def field(s,g):
            return np.load(out/f'{mode}_{s}_{g}{suffix}.npy')
        def dist(a,b):
            return np.abs(a-b).mean()
        print('Field',suffix or 'q')
        x,y=field(1201,'X'),field(1201,'Y')
        correct=[]
        for seed,dt in tests:
            if (seed,'R','AD') not in rows:continue
            u,v,r=[field(seed,g) for g in 'XYR']
            pred=''.join('X' if dist(m,x)<dist(m,y) else 'Y' if dist(m,x)>dist(m,y) else '-' for m in (u,v,r))
            if seed!=1201:correct.extend([a==b for a,b in zip(pred,'XYX')])
            print(seed,pred,round(dist(u,v),6),round(dist(u,r),6))
        print('correct',sum(correct),len(correct))


if __name__=='__main__':
    check('hub')
    check('outer')
    from local_balance import fresh
    from collections import Counter
    from PIL import Image
    logs=list(csv.DictReader(open('local_balance.csv')))
    assert len(logs)==54
    for s in fresh:
        counts=[]
        for group in 'XY':
            a=[r for r in logs if int(r['pair'])==s and r['group']==group]
            assert len(a)==9
            counts.append(Counter((k,r[j]) for r in a for k,j in zip(r['word'],('first','second','third'))))
        assert counts[0]==counts[1]
    measured=list(csv.DictReader(open('balance_sites.csv')))
    assert len(measured)==30
    gaps=[]
    for r in measured:
        if r['mode']=='hub':
            continue
        sign=-1 if r['group']=='Y' else 1
        g=[sign*float(r['delta1']),-sign*float(r['delta2'])]
        assert min(g)>0
        if r['mode']=='fresh':
            gaps.extend(g)
    assert (len(gaps),min(gaps),max(gaps))==(12,.4,.52)
    for n in ('read','endings','lessons','listen'):
        with Image.open(f'balance_{n}.gif') as im:
            assert im.n_frames>=40 and im.info['loop']==0
    print('Balanced times, contact outcomes, four listening points and films verified.')
