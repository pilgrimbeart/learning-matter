from night_movies import draw,np,out


def fork():
    a=[dict(np.load(out/f'fork{k}.npz')) for k in ('empty','upper','both','clear')]
    names=['Blank','Upper only','Both orders','Middle reset']
    # The last row is a final map, labelled throughout, not a time series.
    rows=[[(n,(.30-f['q'])*.45/.08) for n,f in zip(names,a)],
          [('Single pulse',f['frames']/510) for f in a],
          [('Final new writing',f['w']*.45/.015) for f in a]]
    draw('fork',names,rows,range(1,86),'Can one wave meet itself?   /   Time since left strike',
         'Top · prior q change      Bottom · final q decrease, bright at 0.015',.1,162,88)


def paths():
    items=[(0,'intact'),(1,'intact'),(8,'intact'),(8,'restore')]
    names=['Before','One launch','Eight launches','Restore middle']
    a=[dict(np.load(out/f'pathboth_{n}_{k}.npz')) for n,k in items]
    rows=[[(n,(.30-f['q'])*.45/.08) for n,f in zip(names,a)],
          [('Probe · flame',f['frames']/510) for f in a]]
    draw('paths',names,rows,range(1,83),'How a single repeated input changes the path',
         'Top · stored q change      Last · restore rows 37–43 to their original values',.1,162,82)


if __name__=='__main__':
    fork()
    paths()


def third():
    names=['Upper only','Both orders','Reverse order']
    cols=['upper','both','reverse']
    rows=[]
    for n in (0,8):
        files=[np.load(out/f'third{k}{n}.npz') for k in cols]
        if n==0:
            rows.append([(title,(.30-f['q'])*.45/.08) for title,f in zip(names,files)])
        rows.append([('Before' if not n else 'After 8 pulses',f['frames']) for f in files])
    draw('third',names,rows,range(1,127,2),'Doublet · 5.4 s gap at (60,40)',
         'Top · prior q change      Below · flame before and after added experience',.1,181)


if __name__=='__main__':
    third()
