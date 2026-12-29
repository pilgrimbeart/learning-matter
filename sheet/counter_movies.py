"""Instrumented replay from recorded trials. No feedback."""
from replay_movies import data,events,frame,tile,white,navy,ImageDraw,out,np,label,save,hub
from replay_check import orders
import sys


def movie(file,seed,tags,headers,heading,name,listen=None):
    rows=data(file,seed)
    runs=[np.load(out/f'{k}_{seed}.npy') for k in tags]
    side=188 if len(tags)==4 else 212
    width=(side+12)*len(tags)+12
    frames=[]
    times=[]
    for i in range(40):
        t=(i+1)/10
        pic=frame(width,side+184)
        draw=ImageDraw.Draw(pic)
        label(12,21,heading,17,anchor='lm')
        label(width-12,21,f'{t:.1f} s',15,anchor='rm')
        for n,k in enumerate(tags):
            x=12+n*(side+12)
            y=76
            c=x+side/2
            label(c,53,headers[n],14)
            pic.paste(tile(runs[n][i],side),(x,y))
            r=rows[k]
            ev=events(r)
            tm=dict(ev)
            key=listen[n] if listen else ''
            for p,(u,v) in hub.items():
                a=x+(u+.5)*side/61
                b=y+(v+.5)*side/61
                on=t>=tm[p]
                shape=draw.rectangle if p==r['word'] and t<=.4 else draw.ellipse
                shape((a-8,b-8,a+8,b+8),fill=white if on else navy,outline=white)
                if p in key:
                    draw.ellipse((a-12,b-12,a+12,b+12),outline='#ff796f',width=2)
                label(a,b,p,12,navy if on else white)
            if listen:
                s='    '.join(p+' '+(f'{tm[p]:.3f}' if t>=tm[p] else '…') for p in key)
                label(c,y+side+24,s,12 if len(key)>1 else 15)
            else:
                letters='  '.join(k for k,at in ev if t>=at)
                label(c,y+side+24,letters or '…',15)
            label(c,y+side+52,' '.join(f'{p} {at:.3f}' for p,at in ev[1:] if t>=at),11)
        label(width/2,side+160,'Gold = flame   /   Blue = change in q   /   Times in seconds' if len(tags)==2 else 'Gold = flame    /    Blue = change in q    /    White = first light    /    Times in seconds',12)
        frames.append(pic.quantize(96))
        times.append(250 if 20<=i<=26 else 80)
    save(name,frames,times)


if __name__=='__main__':
    if 'pairs' in sys.argv:
        movie('counterplay',80817,['ABCD','B1','C2','D3'],
              ['A B C D','A + B at 0.6 s','A + C at 1.2 s','A + D at 1.8 s'],
              'Four different lessons   /   Tap only A','pair_prediction',['BCD','B','C','D'])
        movie('counterplay',80817,['ABCD','BCD','ADCB','DCB'],
              ['A B C D','B C D','A D C B','D C B'],
              'Leave A out of training   /   Still tap A at test','absent_cue')
    if 'slots' in sys.argv:
        movie('fixed_slot',80839,['ABCD1','ABCD2','ABCD3'],
              ['A B D C   /   B fixed','A D C B   /   C fixed','A C B D   /   D fixed'],
              'After A B C D, change two beats   /   Tap A','steady_slot')
    if 'split' in sys.argv:
        movie('split_lessons',80907,['ABCD','ADCB'],
              ['B early, D late','D early, B late'],
              'Shuffled pairs   /   Tap A','shuffled_pairs')
    if 'middle' in sys.argv:
        movie('middle_start',1103,['blankC','ACBDC','ACDBC'],
              ['Untrained','A C B D','A C D B'],
              'Start from C instead of A','from_c')
