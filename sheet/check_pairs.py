import csv
from statistics import mean
from PIL import Image


def read(name,n):
    with open(name+'.csv') as f:
        rows=list(csv.DictReader(f))
    out={(r['seed'],r['history'],r['probe']):r for r in rows}
    assert len(out)==len(rows)==n
    return out


if __name__=='__main__':
    data=read('pairs',30)
    side=read('other_pair',24)
    fresh=read('untouched',9)
    seeds=['101','127','163']
    for seed in seeds:
        for i,h in enumerate(['rows','columns','diagonals']):
            r=data[seed,h,'M']
            times=[mean(float(r[k]) for k in g) for g in [('N','S'),('E','W'),('NE','SE','SW','NW')]]
            assert min(times)==times[i]
        for src,dst in [('A','D'),('B','C')]:
            same=src+dst
            other='BC' if same=='AD' else 'AD'
            saved=float(side[seed,same,src][dst])-float(side[seed,other,src][dst])
            print(seed,same,'opposite pairing advantage',round(saved,5))
            assert saved>0
        ts=[float(fresh[seed,h,'A']['D']) for h in ('apart','once','together')]
        print(seed,'A to D',ts)
        assert ts[0]>ts[2]
    for name in ['pair_training','pairs','other_pair','untouched']:
        with Image.open(name+'.gif') as im:
            assert im.n_frames>=45 and im.info['loop']==0
