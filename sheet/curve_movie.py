"""Film the initial collision, changes in q and subsequent tests."""
from curve_report import maps,tests,np,out
from replay_movies import frame,tile,label,save,ImageDraw


def field(a):
    return tile(np.stack([a,np.zeros_like(a)]),246)


def memory():
    a=np.load(out/'collision_1801_10.npy')
    delta=[np.mean([maps(s,m,x,'apart')-maps(s,m,x,'met') for s,m in tests],axis=0)
           for x in (3,37)]
    pics=[]
    delays=[]
    for i in range(84):
        p=frame(540,370)
        label(270,23,'One collision   /   %.2f s'%((i+1)*.05),19)
        label(270,54,'Left tap at 0 s     /     Right tap at 1.10 s',14)
        p.paste(field(a[i]),(147,80))
        label(270,348,'Flame   ·   Seed 1801, 10 ms',13)
        pics.append(p.quantize(80))
        delays.append(60)
    for n in range(33):
        p=frame(540,370)
        label(270,23,f'After {n} single waves',19)
        for k,name in enumerate(['From left','From right']):
            label(140+260*k,56,name,15)
            z=delta[k][n]
            # Signed contrast. Neutral grey marks equal histories.
            v=117+np.clip(z*10800,-110,130)
            im=np.stack([v*.85,v,v*1.03],axis=2)
            from PIL import Image
            p.paste(Image.fromarray(im.clip(0,255).astype('uint8')).resize((246,246),0),(17+260*k,80))
        label(270,341,'Lighter = more writing after collision    /    Grey = equal',12)
        label(270,358,'Darker = more after separate taps    ·    All three runs averaged',12)
        pics.append(p.quantize(88))
        delays.append(1200 if n==0 else 200)
    save('curve_memory',pics,delays)


def reads():
    files=[[dict(np.load(out/f'{h}_3_{probe}.npz')) for h in ('met','apart')]
           for probe in ('down','flat')]
    pics=[]
    for i in range(79):
        p=frame(524,524)
        label(262,21,'After 32 waves from the left   /   %.2f s'%((i+1)*.05),17)
        for k,h in enumerate(('Collision','Separate taps')):
            label(156+234*k,51,h,15)
            for j in range(2):
                a=files[j][k]
                x,y=54+234*k,70+j*227
                v=a['frames'][i] if i<len(a['frames']) else np.zeros((41,41))
                p.paste(tile(np.stack([v,v*0]),205),(x,y))
                label(27,y+100,['Down','Flat'][j],12)
                d=ImageDraw.Draw(p)
                if j==0:
                    d.rectangle((x+154,y+184,x+160,y+190),outline='white')
                    t=a['t'][37,31]
                    label(x+102,y+215,f'{t} ms' if (i+1)*50>=t else 'waiting',12)
                else:
                    for b in (6,18,30):
                        d.rectangle((x+175,y+b*5,x+194,y+b*5+24),outline='white')
        pics.append(p.quantize(80))
    save('curve_read',pics,[100]*len(pics))


if __name__=='__main__':
    memory()
    reads()
