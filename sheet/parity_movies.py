"""Show actual lesson frames, readout and the isolated-lesson control."""
from parity_stats import out,np,fields,names,sites,csv
from parity import pos,sets
from replay_movies import ImageDraw,frame,label,white,navy,save,tile,Image


def maps(v,scale,size):
    rgb=np.array([9,23,41])+np.clip(v/scale,0,1)[:,:,None]*[85,175,207]
    return Image.fromarray(rgb.astype('uint8')).resize((size,size),0)


def mark(d,x,y,size,letter,on=False):
    u,v=pos[letter]
    a=x+(u+.5)*size/61
    b=y+(v+.5)*size/61
    shape=d.rectangle if on else d.ellipse
    shape((a-8,b-8,a+8,b+8),fill='#ff8567' if on else navy,outline=white)
    label(a,b,letter,11,white)


def training():
    with open('parity.csv') as f:
        words=[r['schedule'].split() for r in list(csv.DictReader(f))[:2]]
    frames=[]
    times=[]
    for j in range(12):
        runs=[np.load(out/f'{k}_{j}.npy') for k in names[:2]]
        for i in range(1,60,3):
            pic=frame(600,415)
            d=ImageDraw.Draw(pic)
            label(15,21,f'Lesson {j+1} of 12',18,anchor='lm')
            label(585,21,f'{(i+1)/10:.1f} s',16,anchor='rm')
            for k,run in enumerate(runs):
                word=words[k][j]
                x=12+294*k
                label(x+141,55,['Even','Odd'][k]+'     '+'  '.join(word),16)
                pic.paste(tile(run[min(i,len(run)-1)],282),(x,75))
                for z,l in enumerate(word):
                    mark(d,x,75,282,l,0<=i-z*6<4)
            label(300,375,'Red = tap     /     Gold = flame     /     Blue = change in q',13)
            label(300,397,'Full recovery between lessons. Only q carries over.',13)
            frames.append(pic.quantize(80))
            times.append(280 if i==58 else 60)
    save('parity_training',frames,times)


def reads():
    stacks=[np.load(out/f'{k}_1409.npz') for k in names]
    frames=[]
    times=[]
    u,v=sites()
    for i in range(43):
        pic=frame(820,387)
        d=ImageDraw.Draw(pic)
        t=(i+1)/10
        label(12,21,'One central tap on four rested sheets',19,anchor='lm')
        label(808,21,f'{t:.1f} s',16,anchor='rm')
        for k,r in enumerate(stacks):
            x=10+203*k
            label(x+96,55,['Even','Odd','Even, reshuffled','Odd, reshuffled'][k],15)
            f=r['frames']
            pic.paste(tile(f[min(i,len(f)-1)],192),(x,74))
            if i<4:
                mark(d,x,74,192,'A',True)
            for j,(p,q) in enumerate([(u,v),(60-v,u)]):
                a=x+(p+.5)*192/61
                b=74+(q+.5)*192/61
                tm=r['t'][q,p]
                d.ellipse((a-8,b-8,a+8,b+8),fill=white if t>=tm else navy,outline='#ff846a',width=2)
                label(a,b,str(j+1),11,navy if t>=tm else white)
                label(x+96,290+22*j,'Point '+str(j+1)+'    '+(f'{tm:.3f} s' if t>=tm else '…'),14)
        label(410,345,'Gold = flame    /    Blue = change in q    /    White = first light',14)
        label(410,369,'Exploratory run. Points chosen after seeing these sheets.',13)
        frames.append(pic.quantize(88))
        times.append(180 if 14<=i<=30 else 85)
    save('parity_read',frames,times)


if __name__=='__main__':
    reads()
    training()
