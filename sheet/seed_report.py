"""Matched comparisons, units of q and milliseconds."""
from seed import tests,sources,csv,np,out


def data():
    with open('seed.csv') as f:
        rows=list(csv.DictReader(f))
    result={}
    for seed,ms in tests:
        for d in sources:
            for h in ('together','apart','fresh'):
                a=[r for r in rows if (int(r['seed']),int(r['ms']),r['direction'],r['history'])==(seed,ms,d,h)]
                if len(a)!=33:
                    continue
                q=np.load(out/f'{seed}_{ms}_{h}_{d}.npz')['maps']
                assert (np.diff(q,axis=0)<=0).all() and q.min()>=.22
                assert [int(r['wave']) for r in a]==list(range(33))
                result[seed,ms,d,h]={k:np.array([float(r[k] or 'nan') for r in a])
                                    for k in ('line','near','far','whole','arrival_s')}
    return result


if __name__=='__main__':
    runs=data()
    for seed,ms in tests:
        for d in sources:
            if (seed,ms,d,'fresh') not in runs:
                continue
            t,a,f=[runs[seed,ms,d,h] for h in ('together','apart','fresh')]
            diff=lambda k:1000*(t[k]-a[k])
            print(seed,ms,d,'line at 0,16,32',diff('line')[[0,16,32]].round(2),
                  'near far whole at 32',np.round([diff(k)[32] for k in ('near','far','whole')],2),
                  'advance ms first/last 8',np.round([-diff('arrival_s')[j:j+8].mean() for j in (1,25)],1),
                  'contrast',round(1000*(t['line'][-1]-t['far'][-1]),2))
    assert len(runs)==27
    with open('seed_read.csv') as f:
        reads=list(csv.DictReader(f))
    assert len(reads)==192
    for seed,ms in tests:
        for d in ['initial',*sources]:
            samples=np.array([int(r['arrival_ms']) for r in reads
                              if (int(r['seed']),int(r['ms']),r['prior'])==(seed,ms,d)]).reshape(2,8)
            gain=samples[1]-samples[0]
            print(seed,ms,d,'mean ms',gain.mean(),'wins',(gain>0).sum(),'paired',gain)
