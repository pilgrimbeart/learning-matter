from offspring import *
strip=abs(X-20)<=1
remote=abs(X-20)>8

def isolate(seed,ms,gap):
    tag=f'{seed}_{ms}_{gap}'
    maps=np.load(out/(tag+'.npz'))['maps']
    sheets=[Sheet(41,seed,ms/1000) for _ in range(2)]
    sheets[0].q[strip]=maps[0,0][strip]
    hist=[]
    for n in range(33):
        if n:
            for j,s in enumerate(sheets):
                s.rng=np.random.default_rng(seed*1000+n+j*100)
                pulse(s,source,True,gap)
        hist.append(np.stack([s.q for s in sheets]))
    np.save(out/('iso'+tag),hist)
    return hist,maps

if __name__=='__main__':
    with open('offspring_isolate.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms gap wave arm region sites changed signed absolute peak'.split())
        for test in tests:
            hist,maps=isolate(*test)
            for n,pair in enumerate(hist):
                for arm,q in zip(['line','noise'],pair):
                    d=maps[n,2]-q
                    for name,m in [('outside',~strip),('remote',remote),('east',X>28),('west',X<12)]:
                        w.writerow([*test,n,arm,name,m.sum(),(abs(d[m])>=.001).sum(),d[m].mean(),abs(d[m]).mean(),abs(d[m]).max()])
            f.flush()
            print(test,flush=True)
