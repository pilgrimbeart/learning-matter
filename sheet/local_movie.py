"""Show the four timing measurements on an independent trial."""
from balance_movies import frame,label,ImageDraw,tile,out,np,save,white,navy
from local_balance import fresh,sites,sample


def movie():
    runs=[]
    for group in 'XY':
        tag=f'fresh_{fresh[0]}_{group}_A'
        runs.append((np.load(out/(tag+'_film.npy')),sample(np.load(out/(tag+'.npy')))))
    frames=[]
    times=[]
    for i in range(41):
        t=(i+1)/10
        pic=frame(734,564)
        label(13,24,'Tap A once   /   Listen between the trained points',19,anchor='lm')
        label(719,24,f'{t:.1f} s',16,anchor='rm')
        d=ImageDraw.Draw(pic)
        for k,(a,arrivals) in enumerate(runs):
            x=14+k*360
            y=84
            size=346
            label(x+173,59,['Set X     BCD    CDB    DBC','Set Y     BDC    CBD    DCB'][k],16)
            pic.paste(tile(a[min(i,len(a)-1)],size),(x,y))
            for letter,(u,v) in zip('ABCD',[(30,30),(30,5),(55,30),(30,55)]):
                p=x+(u+.5)*size/61
                q=y+(v+.5)*size/61
                shape=d.rectangle if letter=='A' and t<.4 else d.ellipse
                shape((p-9,q-9,p+9,q+9),fill=navy,outline=white)
                label(p,q,letter,12,white)
            for j,(u,v) in enumerate(sites):
                p=x+(u+.5)*size/61
                q=y+(v+.5)*size/61
                filled=t>=arrivals[j]
                d.ellipse((p-11,q-11,p+11,q+11),fill=white if filled else navy,outline='#ff8072',width=2)
                label(p,q,str(1+j//2),14,navy if filled else white)
            for j in (0,1):
                top,bottom=arrivals[2*j:2*j+2]
                line='Pair '+str(j+1)+'     '
                if t>=min(top,bottom):
                    line+=('Top' if top<bottom else 'Bottom')+' first'
                    if t>=max(top,bottom):
                        line+=f' by {abs(top-bottom):.3f} s'
                else:
                    line+='…'
                label(x+173,455+j*27,line,15)
        label(367,517,'All four numbered points are 25 cells from A. White marks first light.',14)
        label(367,543,'Gold = flame    /    Blue = change in q    /    No B, C or D taps during the test',13)
        frames.append(pic.quantize(108))
        times.append(210 if 13<=i<28 else 85)
    save('balance_listen',frames,times)


if __name__=='__main__':
    movie()
