"""Film the raw sheet and time-stamp actual emission at the contacts."""
from replay_lab import csv,np,out,hub,square
from PIL import Image,ImageDraw,ImageFont
from itertools import permutations

navy='#102339'
white='#f3f7fa'
fonts={n:ImageFont.truetype('DejaVuSans-Bold.ttf',n) for n in range(10,23)}


def label(x,y,msg,n=14,col=navy,anchor='mm'):
    d.text((x,y),msg,font=fonts[n],fill=col,anchor=anchor)


def tile(f,size):
    v,q=f.astype(float)/255
    rgb=np.array([9,23,41])+v[:,:,None]*[350,202,48]+q[:,:,None]*[67,220,345]
    return Image.fromarray(rgb.clip(0,255).astype('uint8')).resize((size,size),0)


def data(file,seed):
    with open(file+'.csv') as f:
        return {r['tag']:r for r in csv.DictReader(f) if r['seed']==str(seed)}


def events(r):
    return [(e[0],float(e[1:])) for e in r['light'].split()]


def frame(w,h):
    global d
    pic=Image.new('RGB',(w,h),white)
    d=ImageDraw.Draw(pic)
    return pic


def save(name,frames,times):
    times[-1]=1700
    frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],duration=times,loop=0)


def play(file,seed,stages,names,positions,title):
    rows=data(file,seed)
    frames=[]
    times=[]
    for head,tags,length in stages:
        runs=[np.load(out/f'{k}_{seed}.npy') for k in tags]
        for j in range(length):
            t=(j+1)/10
            h=46+250*(len(tags)//3)+38
            pic=frame(744,h)
            label(14,22,head,19,anchor='lm')
            label(730,22,f'{t:.1f} s',16,anchor='rm')
            for k,tag in enumerate(tags):
                r=rows[tag]
                run=runs[k]
                x=12+244*(k%3)
                y=74+250*(k//3)
                label(x+116,y-16,names[k],15)
                pic.paste(tile(run[min(j,len(run)-1)],180),(x,y))
                ev=events(r)
                order=[]
                for p,tt in ev:
                    if tt<=t:
                        order.append(p)
                for idx,(p,(u,v)) in enumerate(positions.items()):
                    xx=x+(u+.5)*180/61
                    yy=y+(v+.5)*180/61
                    tapped=any(l==p and 0<t-i*float(r['beat'])<=.31 for i,l in enumerate(r['word']))
                    col='#ff8066' if tapped else (white if p in order else navy)
                    shape=d.rectangle if tapped else d.ellipse
                    shape((xx-6,yy-6,xx+6,yy+6),fill=col,outline=white)
                    label(xx,yy,p,10,navy if col!=navy else white)
                    label(x+209,y+20+idx*41,p,13)
                    tm=next((tt for l,tt in ev if p==l and tt<=t),None)
                    label(x+209,y+36+idx*41,f'{tm:.3f}' if tm else '–',12)
                tied=len({tt for l,tt in ev if tt<=t})<len(order)
                label(x+116,y+198,'Tie' if tied else '  '.join(order) or '…',16)
            label(372,h-17,'Square = tap    /    Gold = flame    /    Blue = change in q    /    Times = first light (s)',13)
            frames.append(pic.quantize(96))
            times.append(1400 if j==length-1 else (180 if 20<=j<27 else 65))
    save(title,frames,times)


if __name__=='__main__':
    words=['A'+''.join(p) for p in permutations('BCD')]
    play('practice',307,[(name,[w+suffix for w in words],n) for name,suffix,n in [
        ('Before practice   /   Tap A only','read0',32),
        ('Ninth lesson   /   Four taps, 0.6 seconds apart','teach9',36),
        ('After full recovery   /   Tap A only','read9',38)]],
        ['Lesson   '+' '.join(w) for w in words],hub,'six_orders')
    play('replay_lab',211,[('Same start   /   Tap A then B',[ 'ABblank','AB_ABCD','AB_ABDC'],60)],
        ['Untrained','Taught A B C D','Taught A B D C'],square,'false_replay')
