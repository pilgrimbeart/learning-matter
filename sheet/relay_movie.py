from relay import np,out
from render import panel, INK, FONTS, Image, ImageDraw


def label(d,x,y,s,size=16):
    d.text((x,y),s,font=FONTS[size],anchor='mm',fill=INK)


def save(frames,path,delay):
    frames=[im.quantize(96) for im in frames]
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=delay,loop=0)


def relay():
    frames=[]
    for w in [1,3]:
        data=[dict(np.load(out/f'11_{axis}_180_{w}.npz')) for axis in [-1,0,90]]
        for i in range(50):
            im=Image.new('RGB',(765,610),'#f4f7f9')
            d=ImageDraw.Draw(im)
            label(d,382,20,f'West probe    /    {w} × {w} contact    /    {(i+1)*.08:.2f} s',20)
            for k,name in enumerate(['Reset','East–west training','North–south training']):
                x=9+252*k
                label(d,x+121,52,name)
                im.paste(panel(data[k]['source'][i]),(x,70))
                b=w*1.5+1
                d.rectangle((x+121-b,191-b,x+121+b,191+b),outline='white')
                label(d,x+121,335,'↓   Receiving sheet')
                im.paste(panel(data[k]['receiver'][i]),(x,353))
            frames.append(im)
    save(frames,'relay.gif',([70]*49+[900])*2)


def race_movie():
    data={(a,m):np.load(out/f'race{a}_{m}.npy') for a in [180,90] for m in ['paired','same']}
    frames=[]
    delays=[]
    for i in range(20,60):
        im=Image.new('RGB',(640,542),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,320,19,f'Flame in the receiving sheet    /    {(i+1)*.08:.2f} s',20)
        for k,a in enumerate([180,90]):
            x=10+k*315
            label(d,x+152,50,['Probe from west','Probe from south'][k])
            for j,m in enumerate(['paired','same']):
                y=94+226*j
                label(d,x+152,y-17,'Left E–W    /    Right '+('N–S' if j==0 else 'E–W'),14)
                f=data[a,m][i]
                img=panel(f).resize((305,305),Image.Resampling.NEAREST)
                im.paste(img.crop((0,60,305,245)),(x,y))
                for cx in (77,227):
                    d.rectangle((x+cx-7,y+85,x+cx+7,y+99),outline='white')
                for t in range(0,185,10):
                    d.line((x+152,y+t,x+152,y+t+4),fill='#b5c3c9')
                # Observer strip retains the first illuminated frame of each centre-line cell.
                t=np.argmax(data[a,m][:i+1,30,15:46]>0,axis=0)
                hit=(data[a,m][:i+1,30,15:46]>0).any(0)
                if hit.all():
                    peak=np.where(t==t.max())[0].mean()
                    p=x+77+5*peak
                    d.polygon([(p,y+101),(p-5,y+111),(p+5,y+111)],fill='white',outline='black')
        label(d,320,524,'Boxes · contacts      Dashed · centre      Triangle · last arrival (sampled)',14)
        frames.append(im)
        delays.append(135 if 38<=i<=48 else 70)
    delays[-1]=950
    save(frames,'race.gif',delays)


if __name__=='__main__':
    relay()
    race_movie()
