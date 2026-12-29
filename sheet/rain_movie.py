from rain import np,out,amounts
from night_movies import draw


def storms():
    series=[]
    for j in (0,1,2):
        row=[]
        for n in amounts:
            a=np.load(out/f'rain901_{n}_{min(j,1)}.npz')
            if j<2:
                row.append((f'{n} · '+('fixed' if not j else 'learning'),a['frames']/510))
            else:
                q=a['grid']
                q=np.concatenate([q,np.repeat(q[-1:],max(0,512-len(q)),0)])
                row.append(('Stored q change',q*.45/240))
        series.append(row)
    draw('rain',amounts,series,range(1,512,4),'Random strikes over 96 s   /   Time since start',
         'Top two rows · flame under matched inputs    /    Seed 901',.2,165,90)


def patterns():
    a=[np.load(out/f'texture{n}.npz') for n in ('original','mirror','shuffle0','mean')]
    rows=[[(t,(.30-f['q'])*.45/.08) for t,f in zip(['Original','Transposed','Shuffled','Mean'],a)],
          [('Single pulse',f['frames']/510) for f in a]]
    draw('texture',a,rows,range(0,57),'Do the learned ridges affect propagation?',
         'Top · stored q change after 480 random inputs     Below · flame',.1,164,92)


if __name__=='__main__':
    storms()
    patterns()
