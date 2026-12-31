"""Persistent field through each handoff and the frozen probe on copies."""
from generations_fixed import *
from offspring_movies import tile,frame,label,ImageDraw,save,cells

def panel(pair,g,title,note,mask=None):
    p=frame(760,391)
    label(380,22,title,18)
    label(380,51,note,13)
    for j,text in enumerate(['Collision lineage','No collision','Absolute difference']):
        label(128+252*j,85,text,15)
        v=(.30-pair[j]) if j<2 else abs(pair[0]-pair[1])
        p.paste(tile(v/.008,2 if j<2 else 0,k=5),(26+252*j,104))
    count=(abs(pair[0]-pair[1])>=.001).sum()
    label(380,333,f'{count} sites differ by at least 0.001 in q',16)
    label(380,366,'Left and middle show 0.30 − q    /    All panels saturate at 0.008    /    Fully recovered',12)
    return p.quantize(48)

def movie():
    data=np.load(out/'2801_10_8.npz')
    maps=data['maps']
    first=np.load(previous/'2801_10_15.npz')['maps'][:,[0,2]]
    pics=[panel(maps[0],0,'Generation 0    /    One collision','Two simultaneous taps at (8,20) and (32,20) on the left only')]
    delays=[1450]
    for g in range(1,6):
        steps=first[1:] if g==1 else data[f'g{g}']
        for i,pair in enumerate(steps,1):
            pics.append(panel(pair,g,f'Writing generation {g}    /    Wave {i} of {len(steps)}','One tap at (8,8) every 15 seconds    /    Matched noise'))
            delays.append(900 if i==len(steps) else 95 if g==1 else 165)
        mask=(maps[g-1]<.30).any(axis=0)
        assert np.array_equal(erase(maps[g-1],steps[-1])[0],maps[g])
        pics.append(panel(maps[g],g,f'Generation {g}    /    Parent erased',f'Restored the same {mask.sum()} parent sites to q = 0.30 on both sheets'))
        delays.append(1550)
    save('generations',pics,delays)

def compare():
    pairs=[np.load(out/'2801_10_8.npz')['maps'],np.load(out/'2801_10_32.npz')['maps'],np.load(out/'2901_10_8.npy')]
    pics=[];delays=[]
    for g in range(6):
        p=frame(780,398)
        label(390,23,f'What survives erasure?    /    Generation {g}',19)
        label(390,52,'Absolute difference in stored thresholds after full recovery and erasure',14)
        for j,name in enumerate(['32 then 8 waves','32 waves each time','Alternating halves']):
            x=27+260*j
            label(x+102,86,name,15)
            d=abs(pairs[j][g,0]-pairs[j][g,1])
            p.paste(tile(d/.004,2,k=5),(x,108))
            label(x+102,335,'%d sites ≥ 0.001'%((d>=.001).sum()),14)
        label(390,371,'White at 0.004   /   Same seed on left and middle   /   Right uses 8 waves per generation',12)
        pics.append(p.quantize(48));delays.append(1350)
    save('generations_compare',pics,delays)

def probe_movie():
    maps=np.load(out/'2801_10_8.npz')['maps']
    pics=[];delays=[]
    for g in [1,2,5]:
        films=[[],[]]
        arrivals=[read(q,2801500,10,20,film)[37,20] for q,film in zip(maps[g],films)]
        for i in range(0,41):
            p=frame(706,490)
            label(353,20,f'Frozen read after erasure    /    Generation {g}    /    {(i+1)/10:.1f} s',18)
            label(353,48,'Tap at (20,3)    /    Square at (20,37)    /    Learning off',13)
            for k,name in enumerate(['Flame','Fuel','Stored change']):
                label(251+179*k,78,name,14)
            for j,name in enumerate(['Collision','No collision']):
                y=98+j*180
                label(84,y+52,name,15)
                label(84,y+83,f'{arrivals[j]} ms' if arrivals[j]<=(i+1)*100 else 'Waiting',14)
                cells(p,169,y,films[j][i])
                ImageDraw.Draw(p).rectangle((246,y+145,256,y+155),outline='white')
            label(353,465,'Brightness limits    /    Flame 0.45    /    Fuel 1    /    0.30 − q  0.025',13)
            pics.append(p.quantize(48));delays.append(1100 if i in (0,40) else 65)
    save('generations_probe',pics,delays)

if __name__=='__main__':
    movie()
    compare()
    probe_movie()
