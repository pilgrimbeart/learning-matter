"""Animations of measured flame, event counts and interventions."""
from render import panel,Image,ImageDraw,FONTS,INK
from echoes import np,out


def label(d,x,y,txt,size=14):
    d.text((x,y),txt,fill=INK,font=FONTS[size],anchor='mm')


def draw(path,columns,series,frame_numbers,title,caption,dt,height=189,speed=75):
    frames=[]
    for i in frame_numbers:
        w=(height+12)*len(columns)+12
        h=68+(height+31)*len(series)
        im=Image.new('RGB',(w,h),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,w//2,19,f'{title}   /   {(i+1)*dt:.1f} s',16)
        for k,col in enumerate(columns):
            for j,row in enumerate(series):
                x,y=12+k*(height+12),59+j*(height+31)
                name,arr=row[k]
                label(d,x+height//2,y-14,name or col)
                frame=arr if arr.ndim==2 else (arr[i] if i<len(arr) else np.zeros((81,81)))
                im.paste(panel(frame).resize((height,height),Image.Resampling.NEAREST),(x,y))
        label(d,w//2,h-15,caption)
        frames.append(im.quantize(48))
    frames[0].save(path+'.gif',save_all=True,append_images=frames[1:],duration=[speed]*(len(frames)-1)+[950],loop=0)


def echo():
    a=[np.load(out/f'echo11_{g}.npz')['frames'] for g in (4.8,5.6)]
    series=[]
    for gap,f in zip([4.8,5.6],a):
        counts=[np.maximum.accumulate(f[:,j,30:51,30:51],axis=0)*.15 for j in (1,2)]
        series.append([(f'{gap} s gap · flame',f[:,0])]+[(name,np.concatenate([c,np.repeat(c[-1:],10,0)]))
            for name,c in zip(['Ignitions · centre','Emissions · centre'],counts)])
    draw('echoes',['']*3,series,range(1,131,2),'Two strikes · can they make three waves?',
         'Count maps · central 21 × 21 cells   /   blue 1, yellow 2, white 3',.1)


def chain():
    rows=[]
    for n in [1,3]:
        rows.append([(f'{h} · {n} pair'+('s' if n>1 else ''),np.load(out/f'probe{cond}_{n}_39.npy')) for h,cond in
                     [('Empty','blank'),('Separate','apart'),('Paired','paired')]])
    draw('chain',['']*3,rows,range(1,131,2),'Flame at the shifted site · 5.6 s gap',
         'Earlier experience varies by column. Same probe at (39,30).',.1)


def check():
    rows=[]
    files=[dict(np.load(out/f'check{k}_39.npz')) for k in ('full','lane','cut')]
    rows.append([(h,(.30-f['before'])*.45/.08) for h,f in zip(['Intact history','Keep only lane','Remove lane'],files)])
    rows.append([('After three pairs',(.30-f['q'])*.45/.08) for f in files])
    rows.append([('Probe · flame',f['frames']) for f in files])
    draw('chain_check',['']*3,rows,range(1,131,2),'Which part of the old memory matters?',
         'Top two rows · stored decrease in q   /   Probe at (39,30)',.1)


def rhythm():
    rows=[]
    for field in ('blank','learned'):
        rows.append([(f'{field.title()} · {gap} s',np.load(out/f'beat11_{gap}_{field}.npz')['frames']/510)
                     for gap in (3.2,4.8,5.6,6.4)])
    draw('rhythm',['']*4,rows,range(1,270,2),'Flame · eight central strikes at four different intervals',
         'One interval per column. Each train ends after its eighth strike.',.2,157,60)


if __name__=='__main__':
    echo()
    chain()
    check()
    rhythm()
