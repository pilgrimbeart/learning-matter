"""One delayed collision followed by isolated point waves."""
from seed import Sheet,X,Y,wave,np,advance,Path
out=Path('results/curve')
out.mkdir(exist_ok=True,parents=True)
tests=[(1801,10),(1817,10),(1801,5)]
left=(X==10)&(Y==20)
right=(X==30)&(Y==20)


def initial(seed,ms,kind):
    s=Sheet(41,seed,ms/1000)
    film=[]
    if kind=='apart':
        wave(s,left)
        wave(s,right)
    else:
        s.strike(left)
        for i in range(6000//ms):
            if i==1100//ms:
                assert s.strike(right).any()
            advance(s)
            if (i+1)%(50//ms)==0:
                film.append((450*s.flame).clip(0,255).astype('uint8'))
        assert not s.flame.any()
        np.save(out/f'collision_{seed}_{ms}.npy',film)
    return s.q.copy()


def run(seed,ms):
    for kind in ('met','apart'):
        q=initial(seed,ms,kind)
        for x in (3,37):
            s=Sheet(41,seed,ms/1000)
            s.q[:]=q
            maps=[q]
            for i in range(32):
                s.rng=np.random.default_rng(seed+10000+i)
                wave(s,(X==x)&(Y==20))
                maps.append(s.q.copy())
            np.save(out/f'{seed}_{ms}_{kind}_{x}.npy',maps)
            print(seed,ms,kind,x,round(s.q.mean(),5),flush=True)


if __name__=='__main__':
    for test in tests:
        run(*test)
