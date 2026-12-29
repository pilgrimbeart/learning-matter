from night_movies import draw,out,np


def flame(name):
    return np.load(out/f'{name}.npz')['frames']/510


def after():
    m=['intact','frozen','one','hole','short','jitter']
    names=['Intact','Stop writing','Centre only','Centre reset','Only 4 inputs','Jittered']
    films=[(n,flame('after73_'+c)) for n,c in zip(names,m)]
    draw('after',m[:3],[films[:3],films[3:]],range(1,421,2),'Flame · centre driven until 39.2 s or earlier',
         'Seed 73   /   Same learned field before each intervention',.2,175,65)
    a=[73,331,313]
    movies=[(f'Seed {s} · flame',flame(f'after{s}_intact')) for s in a]
    marks=[]
    for s in a:
        q=np.load(out/f'changes{s}.npy')
        if len(q)<421:
            q=np.concatenate([q,np.repeat(q[-1:],421-len(q),0)])
        marks.append(('Stored change in q',(.30-q)*.45/.08))
    draw('growth',a,[movies,marks],range(1,421,2),'Eight centre strikes   /   Last input at 39.2 s',
         'Brighter marks mean earlier emission. No input after the eighth strike.',.2,191,70)


def branches():
    panels=[]
    for seed in [331,73]:
        data=[np.load(out/f'branch{seed}_{stage}.npz') for stage in ['early','final','band']]
        panels.append([(f'{seed} · '+title,(.30-d['q'])*.45/.08) for d,title in zip(data,['10 s later','45 s later','Band only¹'])])
        panels.append([('Probe · flame',d['frames']/510) for d in data])
    draw('branches',[1,2,3],panels,range(1,62),'Fresh probe on stored copies',
         '¹ Keep late changes only near y=40',.1,151,88)


def travel():
    cols=['reset','along','across']
    films=[(t,flame('front11_6.0_'+c)) for t,c in zip(['Blank','Along','Across'],cols)]
    marks=[('Before the test',(.30-np.load(out/f'front11_6.0_{c}.npz')['q'])*.45/.08) for c in cols]
    draw('travel',cols,[marks,films],range(1,280,2),'Plane waves from the left every 6 s',
         'Upper · stored q change   /   Lower · flame, eight edge strikes',.2,175,55)


def back():
    cols=['blank','along','across']
    rows=[]
    for gap in (11.4,12.1,12.9):
        rows.append([(f'{c.title()} · {gap} s',flame(f'back{gap}_{c}')) for c in cols])
    draw('return_wave',cols,rows,range(1,213,2),'Flame   /   Strike left, then right after the stated gap',
         'q reset within nine columns of each edge. No other inputs.',.1,175,62)


if __name__=='__main__':
    after()
    branches()
    travel()
    back()
