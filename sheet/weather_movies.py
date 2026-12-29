"""Time-lapse of the persistent field and real-time details of individual waves."""
from replay_movies import frame,label,ImageDraw,tile,save,white,navy
from weather import np,out,xy,duration


def panel(title,subtitle,names,size=244):
    pitch=size+14
    w=pitch*len(names)+14
    pic=frame(w,130+size)
    label(w//2,20,title,18)
    label(w//2,44,subtitle,12)
    for k,name in enumerate(names):
        label(14+pitch*k+size//2,71,name,15)
    return pic


def field(q):
    return np.stack((np.zeros_like(q),(0.30-q)*3000)).clip(0,255).astype('uint8')


def life():
    files=[np.load(out/f'{mode}_1601.npz') for mode in ('mixed','shift')]
    tapes=[a['frames'] for a in files]
    shots=[a['shots'] for a in files]
    floor=[[0]+list(np.loadtxt(f'weather_{mode}_1601.csv',delimiter=',',skiprows=1,usecols=5)) for mode in ('mixed','shift')]
    names=['Four loose pairs','Partners shifted']
    frames=[]
    for sec in range(0,duration+1,6):
        pic=panel('Where has the sheet changed?  ·  %d s'%sec,
                  'Dark = original q     /     Bright = lower q     /     Rings = tap sites',names)
        for k,tape in enumerate(tapes):
            f=tape[10*sec-1].copy() if sec else np.zeros_like(tape[0])
            f[0]=0
            x0=14+k*258
            pic.paste(tile(f,244),(x0,86))
            d=ImageDraw.Draw(pic)
            for x,y in xy:
                cx,cy=x0+4*x+2,88+4*y
                d.ellipse((cx-4,cy-4,cx+4,cy+4),outline='white',width=2)
                d.ellipse((cx-3,cy-3,cx+3,cy+3),outline=navy)
            label(x0+122,351,'%.1f%% at minimum q'%(100*floor[k][sec]/3721))
        frames.append(pic.quantize(88))
    save('weather_life',frames,[60]*len(frames))

    frames=[]
    times=[]
    for i in [*range(0,140),*range(11860,min(map(len,tapes)))]:
        sec=(i+1)/10
        pic=panel('Flame  ·  %.1f s'%sec+('    |    taps off' if sec>=duration else ''),
                  'Rings mark attempted taps for 0.3 s. Brighter cells have more flame.',names)
        for k,(tape,log) in enumerate(zip(tapes,shots)):
            f=tape[i].copy()
            f[1]=0
            x0=14+k*258
            pic.paste(tile(f,244),(x0,86))
            d=ImageDraw.Draw(pic)
            t=(i+1)*10
            for _,j,_ in log[(log[:,0]>=t-30)&(log[:,0]<t)]:
                x,y=xy[j]
                cx,cy=x0+4*x+2,88+4*y
                d.ellipse((cx-7,cy-7,cx+7,cy+7),outline='white',width=2)
            label(x0+122,351,'%d taps accepted'%log[log[:,0]<t,2].sum())
        frames.append(pic.quantize(88))
        times.append(850 if i==139 else 70)
    save('weather_fire',frames,times)


def probe():
    modes=['blank','intact','shuffled']
    runs=[np.load(out/f'probe_{m}_1601.npz') for m in modes]
    maps=[r['maps'] for r in runs]
    films=[r['frames'] for r in runs]
    names=['Fresh','180 s of taps','Same values shuffled']
    frames=[]
    times=[]
    for phase in (1,0,40):
        for i in range(120 if phase else 41):
            title=(f'Wave {phase}   /   {(i+1)*.05:.2f} s from central tap' if phase else
                   f'Persistent change after {i} isolated waves')
            pic=panel(title,'Same scale throughout. Bright background = lower q. Moving band = flame.',names,183)
            for k,(maps_k,film) in enumerate(zip(maps,films)):
                f=film[i+120*(phase==40)] if phase else field(maps_k[i])
                x0=14+k*197
                pic.paste(tile(f,183),(x0,86))
                q=maps_k[phase-1 if phase else i]
                label(x0+91,290,('Start   ' if phase else '')+'mean q %.4f'%q.mean(),12)
            frames.append(pic.quantize(88))
            times.append(50 if phase else 100)
        times[-1]=700
    save('weather_probe',frames,times)


if __name__=='__main__':
    life()
    probe()
