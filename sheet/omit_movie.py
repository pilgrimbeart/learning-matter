"""Follow the cell at which a tap is withheld."""
from finger_movie import Image, ImageDraw, ImageFont, tile, np, point, out, csv


def movie():
    names=['continuous','skip35','skip36']
    runs=[np.load(out/f'{n}_41_0.005.npz')['frames'] for n in names]
    data={n:[] for n in names}
    for path in ['laps','omission']:
        with open(path+'.csv') as f:
            for r in csv.DictReader(f):
                if r['path'] in data and r['learning']=='1' and r['seed']=='41':
                    data[r['path']].append(r)
    title=ImageFont.truetype('DejaVuSans-Bold.ttf',20)
    body=ImageFont.truetype('DejaVuSans-Bold.ttf',14)
    frames=[]
    for j in range(190):
        pic=Image.new('RGB',(792,409),'#f2f6fa')
        d=ImageDraw.Draw(pic)
        d.text((14,19),'Take away one tap',font=title,fill='#142942',anchor='lm')
        d.text((778,19),f'{(j+1)/10:.1f} s',font=title,fill='#142942',anchor='rm')
        for k,run in enumerate(runs):
            x=12+260*k
            r=data[names[k]][j]
            def label(y,s):
                d.text((x+124,y),s,font=body,fill='#142942',anchor='mm')
            label(56,['All taps','Omit at 3.5 s','Omit at 3.6 s'][k])
            pic.paste(tile(run[j,0],248),(x,75))
            u,v=point('quick',j/10)
            a,b=x+(u+.5)*248/81,75+(v+.5)*248/81
            if r['offered']=='1':
                d.ellipse((a-5,b-5,a+5,b+5),outline='white',width=2)
            else:
                for s in [-1,1]:
                    d.line((a-9,b-9*s,a+9,b+9*s),fill='#f07586',width=3)
            label(344,'Peak emitting cells   '+r['peak_emitters'])
            label(370,'Fuel before tap   '+format(float(r['fuel_before']),'.3f') if r['offered']=='1' else 'Tap omitted')
        d.text((396,395),'Gold = flame    /    ○ = tap    /    × = omission    /    One lap takes 4 s',font=body,fill='#31455c',anchor='mm')
        frames.append(pic.quantize(96))
    times=[70]*190
    for j in (35,36,75,76,189):
        times[j]=850
    frames[0].save('omission.gif',save_all=True,append_images=frames[1:],duration=times,loop=0)


if __name__=='__main__':
    movie()
