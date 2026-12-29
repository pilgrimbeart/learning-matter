"""The applied sectors disappear when the hand lifts."""
from replay_movies import out,np,frame,label,tile,save,events,data,navy,white,ImageDraw
import sys


def movie(mode):
    reverse=['ABCD','ADCB']
    if mode=='free':
        labels=['Clockwise','Anticlockwise']
        names=['wide'+p+'2.1_0' for p in reverse]
        seed=401
        file='lighthouse'
        title='The hand stops at 23.1 s    /    Writing off'
    elif mode=='tempo':
        labels=['1.2 s per stroke','1.6 s per stroke','2.1 s per stroke']
        names=[f'wideABCD{b}_0' for b in (1.2,1.6,2.1)]
        seed=401
        file='lighthouse'
        title='Same gesture, different tempos'
    elif mode=='restart':
        labels=['Trained clockwise','Trained anticlockwise']
        names=['wide'+p+'2.1_1reset' for p in reverse]
        seed=419
        file='free_turn'
        title='Keep q, clear activity, give one stroke'
    elif mode=='stroke':
        labels=['Clockwise','Anticlockwise']
        names=[p+'1' for p in reverse]
        seed=251
        file='dial'
        title='Narrow spokes    /    Writing on'
    else:
        labels=['Clockwise','Anticlockwise']
        names=['wide'+p+'2.1_1' for p in reverse]
        seed=419
        file='free_turn'
        title='The hand stops at 23.1 s    /    Writing on'
    rows=data(file,seed)
    runs=[np.load(out/f'{n}_{seed}.npy',mmap_mode='r') for n in names]
    frames=[]
    times=[]
    side=202 if len(names)==3 else 282
    width=(side+14)*len(names)+14
    step=1 if mode=='restart' else 2
    for j in range(step-1,max(map(len,runs))+step*3,step):
        t=(j+1)/10
        pic=frame(width,side+178)
        d=ImageDraw.Draw(pic)
        label(14,22,title,18,anchor='lm')
        label(width-14,22,f'{t:.1f} s',16,anchor='rm')
        for k,name in enumerate(names):
            r=rows[name]
            beat=float(r['beat'])
            word=r['word']
            end=(len(word)-1)*beat
            x=14+k*(side+14)
            y=76
            c=x+side/2
            label(c,54,labels[k],15)
            a=runs[k]
            pic.paste(tile(a[min(len(a)-1,j)],side),(x,y))
            n=int((t-.001)/beat)
            active=n<len(word) and t-n*beat<=.41
            for z,p in enumerate('ABCD'):
                theta=z*np.pi/2
                loc=np.array([np.sin(theta),-np.cos(theta)])
                pos=np.array([c,y+side/2])
                if active and word[n]==p:
                    if mode=='stroke':
                        d.line([tuple(pos+loc*side*.06),tuple(pos+loc*side*.445)],fill='#ff8171',width=3)
                    else:
                        d.pieslice((x+5,y+5,x+side-5,y+side-5),z*90-135,z*90-45,outline='#ff8171',width=2)
                u,v=pos+loc*side*.316
                on=any(l==p and 0<=t-tt<.45 for l,tt in events(r))
                d.ellipse((u-9,v-9,u+9,v+9),fill=white if on else navy,outline=white)
                label(u,v,p,12,navy if on else white)
            label(c,y+side+20,'Stroke '+word[n] if t<end+.41 else 'Hand lifted',14)
            seen=''.join(l for l,tt in events(r) if end+.9<tt<=t)
            label(c,y+side+44,'  '.join(seen[-10:]) or '–',13)
        label(width/2,side+148,'Red = input     /     Gold = flame     /     White = light at contact',12)
        label(width/2,side+166,'Letters show recent arrivals from 0.9 s after the last input.',12)
        frames.append(pic.quantize(64))
        times.append(60 if step==2 else 90)
    save('wheel_'+mode,frames,times)


if __name__=='__main__':
    for m in sys.argv[1:]:
        movie(m)
