"""Film actual emission. White rings indicate imposed stimuli."""
from turn import np,out
from replay_movies import frame,label,ImageDraw,Image,save


def panel(z,size):
    rgb=np.zeros((41,41,3),dtype='uint8')
    rgb[:]=[9,23,41]
    rgb[z]=[255,186,55]
    return Image.fromarray(rgb).resize((41*size,)*2,0)


def missed():
    films=[np.load(out/f'250_{suffix}.npy') for suffix in ('-1_-1','20_20')]
    pics=[]
    delays=[]
    for i in range(110):
        p=frame(548,415)
        label(274,22,'One extra tap at the centre   /   +%.1f s'%((i+1)/10),18)
        for k,name in enumerate(['Undisturbed','Tapped']):
            x=18+266*k
            label(x+123,57,name,15)
            z=films[k][i]
            p.paste(panel(z,6),(x,78))
            d=ImageDraw.Draw(p)
            d.rectangle((x+118,196,x+128,206),outline='white',width=1)
            if k and i<6:
                d.ellipse((x+112,190,x+134,212),outline='white',width=2)
            label(x+123,346,'Centre light',13)
            for j in range(110):
                if j<=i:
                    col='#b54f0a' if films[k][j,20,20] else '#bccbd5'
                    d.rectangle((x+13+j*2,361,x+14+j*2,377),fill=col)
        label(274,396,'Square = centre detector     /     Dark bars = emission',12)
        pics.append(p.quantize(48))
        delays.append(850 if i in (0,37,96) else 70)
    save('turn_miss',pics,delays)


if __name__=='__main__':
    missed()


def extra():
    films=[np.load(out/f'late_400_{suffix}.npy') for suffix in ('-1_-1','8_20')]
    pics=[]
    delays=[]
    for i in range(182):
        p=frame(548,395)
        label(274,21,'The last turn    /    +%.1f s'%((i+1)/10),19)
        label(274,48,'Ring = one tap at (8,20)     /     Square = centre detector',13)
        for k,name in enumerate(['Undisturbed','Tapped']):
            x=18+266*k
            label(x+123,77,name,15)
            a=films[k]
            z=a[i] if i<len(a) else np.zeros((41,41),bool)
            p.paste(panel(z,6),(x,96))
            d=ImageDraw.Draw(p)
            d.rectangle((x+118,214,x+128,224),outline='white')
            if k and i<6:
                d.ellipse((x+41,209,x+61,229),outline='white',width=2)
            v=a[:i+1,20,20].astype(int)
            count=(np.diff(v,prepend=0)>0).sum()
            label(x+123,366,f'Centre pulses   {count}',14)
        pics.append(p.quantize(48))
        delays.append(850 if i in (0,124) else 60)
    save('turn_extra',pics,delays)


def restart():
    pics=[]
    times=[]
    movies=[np.load(out/f'restart_{d}_9.npy') for d in (0,200,1400)]
    for i in range(55):
        p=frame(658,340)
        label(329,22,'Can the same point restart the spiral?    /    +%.1f s'%((i+1)/10),17)
        label(329,48,'Time from extinction to the new tap',13)
        for k,name in enumerate(['Immediately','2 seconds','14 seconds']):
            x=9+218*k
            label(x+102,78,name,14)
            a=movies[k]
            p.paste(panel(a[i] if i<len(a) else np.zeros((41,41),bool),5),(x,97))
            if i<6:
                ImageDraw.Draw(p).ellipse((x+40,202,x+54,216),outline='white',width=2)
        label(329,321,'Ring = tap    /    Gold = emitting cells',13)
        pics.append(p.quantize(48))
        times.append(85)
    save('turn_restart',pics,times)


if __name__=='__main__':
    extra()
    restart()


def endings():
    films=[np.load(out/f'history_{k}_0.npy') for k in (18,22,26,30)]
    pics=[]
    delays=[]
    for i in range(0,200,2):
        p=frame(706,318)
        label(353,21,'When does the drive end?    /    +%.1f s'%((i+1)/10),18)
        label(353,49,'Clock starts one full interval after the last tap',13)
        for j,a in enumerate(films):
            x=10+j*174
            label(x+82,82,str(18+4*j)+' taps',15)
            z=a[i] if i<len(a) else np.zeros((41,41),bool)
            p.paste(panel(z,4),(x,103))
        label(353,292,'Same sheet and timing up to each stopping point. No further input.',13)
        pics.append(p.quantize(48))
        delays.append(75)
    save('turn_endings',pics,delays)


if __name__=='__main__':
    endings()
