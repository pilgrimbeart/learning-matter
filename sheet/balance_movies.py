"""True-time frames with labels from the stimulus and first-light logs."""
from balance import sets,hub,out,np,csv
from replay_movies import frame,label,ImageDraw,tile,save,navy,white


def show(pic,x,y,a,active='',seen='',size=210):
    d=ImageDraw.Draw(pic)
    pic.paste(tile(a,size),(x,y))
    for k,(u,v) in hub.items():
        h=x+(u+.5)*size/61
        j=y+(v+.5)*size/61
        shape=d.rectangle if k in active else d.ellipse
        col='#fb8866' if k in active else white if k in seen else navy
        shape((h-8,j-8,h+8,j+8),fill=col,outline=white)
        label(h,j,k,12,white if col==navy else navy)


def readout():
    frames=[]
    times=[]
    runs=[]
    for mode in ('hub','outer'):
        for g in 'XY':
            name=f'{mode}_1201_{g}_A'
            runs.append((np.load(out/(name+'_film.npy')),np.load(out/(name+'.npy'))))
    for j in range(45):
        t=(j+1)/10
        pic=frame(714,575)
        label(14,22,'One tap at A after full recovery',19,anchor='lm')
        label(699,22,f'{t:.1f} s',16,anchor='rm')
        for k,(film,arr) in enumerate(runs):
            x=236+237*(k%2)
            y=76+237*(k//2)
            if k<2:
                label(x+105,53,'Set '+'XY'[k]+'    '+'   '.join(w[1:] for w in sets[k]),13)
            if k%2==0:
                label(112,y+70,'With A' if k==0 else 'Without A',18)
                label(112,y+97,'during training',14)
                label(112,y+133,'Same timing' if k==0 else 'Same test tap',13)
            show(pic,x,y,film[min(j,len(film)-1)],'A' if j<3 else '',
                 ''.join(p for p,(u,v) in hub.items() if arr[v,u]<=t))
        label(357,548,'Gold = flame    /    Blue = change in q    /    White = contact has emitted',14)
        frames.append(pic.quantize(88))
        times.append(170 if 12<=j<32 else 80)
    save('balance_read',frames,times)


def endings():
    frames=[]
    times=[]
    with open('balance.csv') as f:
        rows={(r['group'],r['cue']):r for r in csv.DictReader(f) if r['seed']=='1201'}
    for cue in ('AB','AC','AD'):
        runs=[np.load(out/f'hub_1201_{g}_{cue}_film.npy') for g in 'XY']
        for j in range(34):
            pic=frame(560,424)
            t=(j+1)/10
            label(15,21,'Play '+' then '.join(cue)+' and stop',19,anchor='lm')
            label(544,21,f'{t:.1f} s',15,anchor='rm')
            for k,g in enumerate('XY'):
                r=rows[g,cue]
                x=14+k*272
                label(x+130,56,f"Set {g}     Taught "+' '.join(r['target']),15)
                active='A' if j<3 else cue[1] if 6<=j<9 else ''
                show(pic,x,76,runs[k][j],active,''.join(p for p in hub if float(r[p])<=t),260)
                resp='     '.join(f'{p} {float(r[p]):.3f} s' for p in sorted(r['target'][2:],key=lambda p:float(r[p])) if float(r[p])<=t)
                label(x+130,363,resp or '…',15)
            label(280,400,'Squares = taps     /     Gold = flame     /     Times = first light',13)
            frames.append(pic.quantize(96))
            times.append(1300 if j==33 else 80)
    save('balance_endings',frames,times)


def first_lesson():
    frames=[]
    times=[]
    for word in sets[0]:
        alt=next(w for w in sets[1] if w[1]==word[1])
        runs=[np.load(out/f'{mode}_{w}.npy') for mode in ['hub','outer'] for w in (word,alt)]
        for j in range(43):
            t=(j+1)/10
            pic=frame(732,557)
            label(15,20,'First lessons on fresh sheets',18,anchor='lm')
            label(717,20,f'{t:.1f} s',16,anchor='rm')
            for k,a in enumerate(runs):
                x=248+235*(k%2)
                y=68+225*(k//2)
                w=(word,alt)[k%2]
                if k<2:label(x+105,49,'Set '+'XY'[k]+'     '+' '.join(w[1:]),14)
                if k%2==0:
                    label(124,y+72,'Tap A first' if k==0 else 'No A tap',17)
                    for m in range(3):
                        label(124,y+107+22*m,f'{(m+1)*.6:.1f} s     {word[m+1]}   /   {alt[m+1]}',13)
                active=''.join(p for i,p in enumerate(w) if (k<2 or i) and 6*i<=j<6*i+3)
                show(pic,x,y,a[min(len(a)-1,j)],active)
            label(366,532,'Squares = taps      /      Gold = flame      /      Blue = change in q',14)
            frames.append(pic.quantize(88))
            times.append(650 if j==42 else 70)
    save('balance_lessons',frames,times)


if __name__=='__main__':
    endings()
    readout()
    first_lesson()
