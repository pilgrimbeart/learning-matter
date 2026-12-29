from render import FONTS
from night_movies import np,out,panel,label,Image,ImageDraw,INK
import csv


def save(name,frames,delays):
    frames[0].save(name+'.gif',save_all=True,append_images=frames[1:],loop=0,duration=delays)


def field(im,x,y,a,n):
    im.paste(panel(a).resize((n,n),Image.Resampling.NEAREST),(x,y))


def live():
    names=['vertical','horizontal','alternating','blank']
    data=[dict(np.load(out/f'live{m}.npz')) for m in names]
    frames=[]
    delays=[]
    for i in range(1,212,2):
        t=(i+1)/10
        im=Image.new('RGB',(712,458),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,356,19,f'Left strike at 0 s   /   Right strike at 12.1 s   /   {t:.1f} s',16)
        for k,title in enumerate(['Vertical pairs','Horizontal pairs','Separate strikes','Untrained']):
            x=10+176*k
            label(d,x+82,51,title)
            a=data[k]
            field(im,x,66,(.30-a['q'])*.45/.08,164)
            if k<3:
                for h in [-44,44]:
                    u,v=(x+82+h,148) if k==1 else (x+82,148+h)
                    d.ellipse((u-5,v-5,u+5,v+5),outline='white')
            tape=a['frames']
            field(im,x,254,tape[i]/510 if i<len(tape) else np.zeros((81,81)),164)
            for x0,t0 in [(x,0),(x+163,12.1)]:
                if t0<t<t0+1:
                    d.ellipse((x0-6,330,x0+6,342),outline='#eb8031',width=3)
        label(d,356,241,'↓      Identical test inputs      ↓')
        label(d,356,438,'Top · prior q change and training sites      Bottom · flame with learning active')
        frames.append(im.quantize(48))
        delays.append(135 if 11.9<=t<13 else 72)
    delays[-1]=800
    save('live_return',frames,delays)


def alternate():
    specs=[('fixed',-1,'No omission'),('fixed',4,'Omit fifth'),('fixed',0,'Omit first'),('trained',-1,'Trained · all')]
    data=[np.load(out/f'alt{mode}{skip}.npz')['frames'] for mode,skip,_ in specs]
    rows=list(csv.DictReader(open('alternate.csv')))
    logs=[[r for r in rows if int(r['seed'])==401 and r['condition']==mode and int(r['skip'])==skip] for mode,skip,_ in specs]
    frames=[]
    delays=[]
    for k in range(10):
        for j in (0,4,8,12,16,20,24,28,32,36,40,52):
            t=12.1*k+j*.2+.005
            im=Image.new('RGB',(700,314),'#f4f7f9')
            d=ImageDraw.Draw(im)
            side='left' if k%2==0 else 'right'
            label(d,350,18,f'Event {k+1} of 10    /    From {side}    /    {t:.1f} s',16)
            for u,(_,skip,title) in enumerate(specs):
                x=9+173*u
                label(d,x+80,48,title)
                field(im,x,62,data[u][k*61+j]/510,162)
                if skip==k:
                    d.text((x+81,143),'NO INPUT',anchor='mm',fill='white',font=FONTS[14])
                elif j<8:
                    x0=x if k%2==0 else x+161
                    d.ellipse((x0-5,138,x0+5,148),outline='#eb8031',width=3)
                for z in range(10):
                    xp=x+1+16*z
                    d.rectangle((xp,238,xp+14,258),fill='#e8a94b' if k==z else '#d3e1ea')
                    if z<k or (z==k and j>=32):
                        c=logs[u][z]['direction']
                        label(d,xp+7,248,('×' if z==skip else {'E':'→','W':'←','.':'·'}[c]))
            label(d,350,276,'Arrows · wave direction      Dot · failed launch      × · omitted input')
            label(d,350,298,'First three · uniform fixed q      Last · prior pairing and ongoing learning')
            frames.append(im.quantize(48))
            delays.append(160 if j==0 else 86)
    delays[-1]=1800
    save('alternate',frames,delays)




def switch():
    cases=['regular','once','twice']
    data=[np.load(out/f'switch{c}.npy') for c in cases]
    rows=list(csv.DictReader(open('switch.csv')))
    logs=[[r for r in rows if r['mode']==c and r['seed']=='509'] for c in cases]
    frames=[]
    delays=[]
    for i in range(1,len(data[0]),4):
        t=(i+1)*.2
        im=Image.new('RGB',(645,352),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,322,17,f'Same uniform sheet   /   Alternating inputs   /   {t:.1f} s',16)
        for k,title in enumerate(['Regular','Delay event 4','Delay events 4 & 9']):
            x=9+212*k
            label(d,x+101,47,title)
            field(im,x,62,data[k][i]/510,202)
            for j,r in enumerate(logs[k]):
                delta=t-float(r['time'])
                u=x+2+j*16.5
                shift=(j==3 and k>0) or (j==8 and k==2)
                d.rectangle((u,275,u+15,297),fill='#f2b644' if shift else '#d3e1ea')
                if 0<=delta<1.6:
                    cx=x if int(r['x'])==0 else x+201
                    d.ellipse((cx-6,157,cx+6,169),outline='#eb8031',width=3)
                if delta>6:
                    label(d,u+7,286,{'E':'→','W':'←','.':'·'}[r['direction']])
        label(d,322,315,'Gold · 0.9 s late      Arrow · wave direction      Dot · failed launch')
        label(d,322,337,'All other strikes occur at the same time. Learning is off.')
        frames.append(im.quantize(48))
        delays.append(135 if 36<=t<=39 or 96<=t<=99 else 80)
    delays[-1]=2000
    save('switch',frames,delays)


if __name__=='__main__':
    live()
    alternate()
    switch()
