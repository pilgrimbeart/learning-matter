"""Recompute the summary statistics from the time series and simulation archives."""
from weather_probe import edge,tests,np,out
from weather import events,xy,csv
from pathlib import Path
from scipy.ndimage import distance_transform_edt


def report(seed,writer):
    a,b=[events(seed,flag) for flag in (False,True)]
    for k in range(len(xy)):
        def gaps(stream):
            ts=[t for t,j in stream if j==k]
            assert len(ts)==200
            return sorted(np.diff(ts+[ts[0]+120000]))
        assert gaps(a)==gaps(b)
    fields=[]
    for mode in ('mixed','shift'):
        tag=f'{mode}_{seed}'
        data=np.genfromtxt('weather_'+tag+'.csv',names=True,delimiter=',')
        assert len(data)>=1200 and data[1199]['offered']==2400
        assert np.all(np.diff(data['mean_q'])<=0)
        f=np.load(out/f'{tag}.npz')
        q=f['snaps'][19]
        fields.append(f['snaps'][:20])
        inner=edge>=3
        assert np.all((q<=.30)&(q>=.22))
        writer.writerow([seed,mode,int(data[1199]['accepted']),int((q==.22).sum()),
                         (q[inner]>.22).sum(),(q[edge==0]==.30).sum(),(q==.30).sum(),
                         f['onsets'][edge==0].mean(),float(f['tail']),bool(f['active'])])
        print(tag,'accepted, floor at 300,600,1200, inner above floor, rim unchanged, total unchanged, mean rim onsets to end, tail, active')
        print(int(data[1199]['accepted']),data['at_floor'][[299,599,1199]].astype(int),
              (q[inner]>.22).sum(),(q[edge==0]==.30).sum(),(q==.30).sum(),
              round(f['onsets'][edge==0].mean(),2),float(f['tail']),bool(f['active']))
    delta=np.abs(fields[0]-fields[1]).mean(axis=(1,2))
    print('peak mean absolute difference, seconds, final',delta.max(),(delta.argmax()+1)*60,delta[-1])
    if Path('weather_probe.csv').exists():
        for mode in ('blank','intact','shuffled'):
            d=np.genfromtxt('weather_probe.csv',names=True,dtype=None,encoding='utf8',delimiter=',')
            d=d[(d['seed']==seed)&(d['mode']==mode)]
            print(mode,'mean q loss, corner arrivals waves 1 and 40',
                  d[0]['before']-d[-1]['after'],np.mean([d[c][[0,39]] for c in ('NW','NE','SW','SE')],axis=0))

            times=np.array([d[c] for c in ('NW','NE','SW','SE')])
            print('corner range first and last, final floor',np.ptp(times,axis=0)[[0,-1]],d[-1]['at_floor'])
            maps=np.load(out/f'probe_{mode}_{seed}.npz')['maps']
            assert np.all(np.diff(maps,axis=0)<=0)
            assert np.allclose(maps[1:].mean(axis=(1,2)),d['after'])
            if mode=='intact':
                distance=distance_transform_edt(maps[0]>.26)
                fresh=(maps[0]==.30)&(edge>=3)
                for region in (fresh&(distance<=2),fresh&(distance>2)):
                    print('fresh sites, changed on first, changed by 40',
                          region.sum(),(maps[1][region]<.30).sum(),(maps[-1][region]<.30).sum())


if __name__=='__main__':
    with open('weather_summary.csv','w',newline='') as summary:
        writer=csv.writer(summary,lineterminator='\n')
        writer.writerow('seed mode accepted floor inner_above_floor rim_unchanged unchanged rim_mean_onsets tail_s still_burning'.split())
        for seed,dt in tests:
            report(seed,writer)
    weights=np.exp(-.5*(np.arange(-6,7)/1.5)**2)
    weights/=weights.sum()
    rim=8*(weights[6:].sum()-weights[6]**2)
    corner=8*(weights[6:].sum()**2-weights[6]**2)
    print('rim max, rim with noise, corner with noise',rim,1.01*rim,1.01*corner)
    def snapshot(mode,seed):
        return np.load(out/f'{mode}_{seed}.npz')['snaps'][3]
    for mode in ('mixed','shift'):
        print(mode,'between seeds at 240 s',
              abs(snapshot(mode,1601)-snapshot(mode,1607)).mean())
