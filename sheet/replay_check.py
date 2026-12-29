"""Count strict orders, including failures and ties."""
from replay_movies import data,events,np,csv,permutations

orders=['A'+''.join(p) for p in permutations('BCD')]


def score(r,w):
    ev=events(r)
    assert len(ev)==4 and len(set(k for k,t in ev))==4
    a=dict(ev)
    times=np.array([a[k] for k in w])
    first=times[1]<min(times[2:])
    strict=all(np.diff(times)>0)
    rhythm=all(abs(times-times[0]-np.arange(4)*.6)<=.15)
    return int(first),int(strict),int(rhythm),float(np.ptp(times[1:]))


def report(rows):
    a=np.array([score(r,w) for r,w in rows])
    print(len(a),a.sum(0)[:3],np.round(np.percentile(a[:,3],[0,50,100]),5))


if __name__=='__main__':
    report([(data('ranks',s)[w],w) for s in (223,229,233) for w in orders])
    for n in [0,1,3,9]:
        report([(data('practice',s)[w+'read'+str(n)],w) for s in (307,311) for w in orders])
    for name in ['blank','chord','trained']:
        rows=[]
        for s in (1103,1109,1117,1123):
            a=data('blind_order',s)
            group=[(a[w if name=='trained' else name],w) for w in orders]
            rows+=group
            print(name,s,[''.join(k for k,t in events(r)) for r,w in group])
        report(rows)
    for name in ['lighthouse','free_turn']:
        for r in csv.DictReader(open(name+'.csv')):
            end=(len(r['word'])-1)*float(r['beat'])
            print(r['seed'],r['tag'],r['tail'],''.join(k for k,t in events(r) if t>end+.9))
    for n in (0,9,18):
        group=[(data('backwards',s)[w+'read'+str(n)],w) for s in (601,607) for w in orders]
        report(group)
    report([(r,'A'+w[:0:-1]) for r,w in group])
    print('middle first',sum(dict(events(r))[w[2]]<min(dict(events(r))[w[1]],dict(events(r))[w[3]]) for r,w in group))
    for label in ('keep','remove'):
        report([(data('annulus',1103)[w+label],w) for w in orders])

    def tally(group):
        return tuple(np.sum([score(r,w)[:3] for r,w in group],axis=0))
    assert tally([(data('ranks',s)[w],w) for s in (223,229,233) for w in orders])==(14,9,0)
    for n,total in zip((0,1,3,9),(4,5,8,10)):
        assert tally([(data('practice',s)[w+'read'+str(n)],w) for s in (307,311) for w in orders])[1]==total
    for h,total in [('blank',3),('chord',3),('',24)]:
        reads=[(data('blind_order',s)[h or w],w) for s in (1103,1109,1117,1123) for w in orders]
        assert tally(reads)[1:]==(total,0)
    assert tally(group)==(0,0,0)
    assert tally([(r,'A'+w[:0:-1]) for r,w in group])==(1,1,0)
    assert sum(dict(events(r))[w[2]]<min(dict(events(r))[w[1]],dict(events(r))[w[3]]) for r,w in group)==10
    for n,total in [(0,2),(9,10)]:
        assert tally([(data('backwards',s)[w+'read'+str(n)],w) for s in (601,607) for w in orders])[1:]==(total,0)
    for label,total in [('keep',5),('remove',1)]:
        assert tally([(data('annulus',1103)[w+label],w) for w in orders])[1]==total
    for file in ['lighthouse','free_turn']:
        for r in csv.DictReader(open(file+'.csv')):
            if float(r['beat'])!=2.1:
                assert float(r['tail'])<=2.63
                continue
            end=(len(r['word'])-1)*2.1
            seq=''.join(k for k,t in events(r) if t>end+.9)
            assert seq==('BDC' if not end else 'ABCD'*3+'ACBDA' if r['word'][1]=='B' else 'ADCB'*4+'AD')
    import re
    from PIL import Image
    gifs=re.findall(r'!\[.*?\]\((.*?\.gif)\)',open('REPLAY.md').read())
    assert len(set(gifs))==11
    for p in gifs:
        with Image.open(p) as im:
            assert im.n_frames>=30 and im.info['loop']==0
    print('Verified replay scores, continuation strings and eleven animations.')
