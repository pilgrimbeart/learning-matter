"""One fixed read across four histories, slowed as the wave reaches the listener."""
from seed import np,out,Sheet,wave,X,Y,csv
from replay_movies import frame,label,ImageDraw,tile,save,navy


def listen():
    with open('seed_read.csv') as f:
        rows=list(csv.DictReader(f))
    panels=[]
    for h in ('together','apart'):
        for d in ('initial','along','across','diagonal'):
            run=out/f'1701_10_{h}_{"along" if d=="initial" else d}.npz'
            q=np.load(run)['maps'][0 if d=='initial' else -1]
            s=Sheet(41,21701,.01)
            s.q[:]=q
            film=[]
            t=round(wave(s,(X==20)&(Y==3),(37,20),film)*1000)
            assert t==next(int(r['arrival_ms']) for r in rows if r['history']==h and
                           r['prior']==d and r['seed']=='1701' and r['ms']=='10' and r['rep']=='0')
            panels.append((q,film,t))
    pics=[]
    delays=[]
    for i in range(75):
        ms=50*(i+1)
        pic=frame(744,516)
        draw=ImageDraw.Draw(pic)
        label(372,23,f'One wave down the centre   /   {ms} ms',19)
        label(372,52,'Earlier waves on the same sheet',13)
        for k,name in enumerate(['None','32 along','32 across','32 diagonal']):
            label(132+164*k,83,name,14)
        for j,(q,film,t) in enumerate(panels):
            x=58+(j%4)*164
            y=100+202*(j//4)
            if j%4==0:
                label(28,y+62,'Met' if j==0 else 'Apart',13)
            f=np.stack([film[i] if i<len(film) else np.zeros_like(q),(.30-q)*7500]).clip(0,255)
            pic.paste(tile(f,150),(x,y))
            draw.rectangle((x+71,y+133,x+79,y+141),outline='white',width=2)
            label(x+75,y+169,(f'{t} ms' if ms>=t else 'waiting'),14)
        label(372,498,'Square = first light measured here    /    Seed 1701, first matched read',13)
        pics.append(pic.quantize(88))
        delays.append(180 if 2850<=ms<=3400 else 60)
    save('seed_listen',pics,delays)


if __name__=='__main__':
    listen()
