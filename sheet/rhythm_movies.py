"""Film the raw emission field and matched detector histories."""
from rhythm_check import data,np
from replay_movies import frame,label,ImageDraw,save,navy,Image

gold='#ffbc43'
blue='#49c9ec'


def field(z,scale):
    rgb=np.zeros((41,41,3),dtype='uint8')
    rgb[:]=[9,23,41]
    rgb[z]=[255,186,55]
    return Image.fromarray(rgb).resize((41*scale,)*2,0)


def after():
    files=[data(2203,10,5600,o) for o in (0,15)]
    films=[np.concatenate((a['movie'][-56:],a['after'])) for a in files]
    returns=[np.cumsum(np.diff(a[:,20,20].astype(int),prepend=1)==1) for a in films]
    pics=[]
    delays=[]
    for i in [*range(0,356,2),*range(1096,1256,2)]:
        t=(i+1)/10
        p=frame(548,394)
        label(274,22,'%.1f s since the last tap'%t,19)
        label(274,48,'Earlier interval = 5.6 s     /     Square = centre detector',13)
        for k,name in enumerate(('All 30 taps','Tap 15 omitted')):
            x=18+266*k
            label(x+123,77,name,15)
            a=films[k]
            z=a[i] if i<len(a) else np.zeros((41,41),bool)
            p.paste(field(z,6),(x,96))
            d=ImageDraw.Draw(p)
            d.rectangle((x+117,213,x+129,225),outline='white',width=2)
            n=returns[k][min(i,len(a)-1)]-returns[k][55]
            label(x+123,366,'Returns after 5.6 s   %d'%max(n,0),14)
        pics.append(p.quantize(48))
        delays.append(850 if i in (0,354,1096) else 60)
    save('rhythm_after',pics,delays)


def divider():
    a=data(2101,10,4500,0)
    z=a['movie']
    h=a['hits']
    pics=[]
    delays=[]
    for i in range(0,len(z),5):
        k=i//45
        p=frame(634,436)
        label(317,22,'One tap every 4.5 s    /    Beat %d of 30'%(k+1),19)
        p.paste(field(z[i:i+5].any(0),7),(18,53))
        d=ImageDraw.Draw(p)
        for j,(y,x,name) in enumerate([(14,20,'Above'),(20,26,'Right')]):
            px,py=18+7*x+3,53+7*y+3
            if j:
                d.rectangle((px-6,py-6,px+6,py+6),outline=blue,width=2)
            else:
                d.ellipse((px-6,py-6,px+6,py+6),outline='white',width=2)
            label(467,121+j*112,name+'   '+str(h[:k,y,x].sum()+int(z[k*45:i+5,y,x].any())),19)
            label(467,148+j*112,'Circle   /   6 cells up' if j==0 else 'Square   /   6 cells right',13)
            for l in range(30):
                cx=130+l*16
                cy=365+j*26
                if l<=k:
                    if h[l,y,x] and (l<k or z[l*45:i+5,y,x].any()):
                        d.rectangle((cx,cy,cx+11,cy+15),fill=navy)
                    else:
                        d.line((cx,cy+8,cx+11,cy+8),fill='#8495a4')
                if l==k:
                    d.rectangle((cx-2,cy-2,cx+13,cy+17),outline='#be5816')
            label(72,372+j*26,name,13)
        label(467,298,'Beats with light so far',12)
        label(317,423,'Each block marks a beat with an emission at the detector',12)
        pics.append(p.quantize(64))
        delays.append(55)
    save('rhythm_divide',pics,delays)


if __name__=='__main__':
    after()
    divider()


def pause():
    files=[data(2101,10,3200,o) for o in (0,15)]
    pics=[]
    delays=[]
    for i in [*range(0,64,2),*range(32*13,32*18,2)]:
        k=i//32
        p=frame(540,406)
        label(270,21,'One tap every 3.2 s    /    Beat %d'%(k+1),18)
        for j,a in enumerate(files):
            x=16+262*j
            label(x+123,54,['All taps','Skip beat 15'][j],15)
            p.paste(field(a['movie'][i:i+2].any(0),6),(x,78))
            d=ImageDraw.Draw(p)
            if i%32<4 and not (j==1 and k==14):
                d.ellipse((x+115,193,x+131,209),outline='white',width=2)
            label(x+123,350,'No tap' if j and k==14 else 'Tap at %.1f s'%(k*3.2),14)
        label(270,385,'White ring = tap    /    Gold = emitting     /    Beats 3–13 omitted from film',12)
        pics.append(p.quantize(32))
        delays.append(850 if i in (62,448,480) else 70)
    save('rhythm_pause',pics,delays)


if __name__=='__main__':
    pause()


def clocks():
    from rhythm_events import groups
    g=groups()
    panels=[g['2213','10',a,'0'] for a in ('EW','NS','none')]
    pics=[]
    delays=[]
    for beat in range(1,31):
        p=frame(658,430)
        label(329,22,'Identical 4.5 s taps    /    %d of 30'%beat,18)
        label(329,49,'Each mark is one measured emission. The vertical grid is the input rhythm.',13)
        d=ImageDraw.Draw(p)
        for k,title in enumerate(['Training pair left and right','Training pair above and below','No training']):
            y=84+111*k
            label(329,y,title,15)
            for i in range(beat+1):
                d.line((105+16*i,y+16,105+16*i,y+76),fill='#c0d0db')
            for j,site in enumerate(['north','east']):
                row=y+31+31*j
                label(54,row,['Above','Right'][j],13)
                d.line((105,row,585,row),fill='#c0d0db')
                v=[t for t in panels[k][site] if t<beat*4500]
                for t in v:
                    x=105+16*t/4500
                    d.rectangle((x-2,row-10,x+2,row+10),fill=navy if not j else '#a7430a')
                label(620,row,str(len(v)),14)
        pics.append(p.quantize(48))
        delays.append(210)
    save('rhythm_clocks',pics,delays)


if __name__=='__main__':
    clocks()
