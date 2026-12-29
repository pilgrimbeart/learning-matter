"""Average down each column so a weak vertical trace is visible through noise."""
from seed import out,np,tests,sources
from replay_movies import frame,label,ImageDraw,save,navy


def profile():
    traces={}
    for d in sources:
        for h in ('apart','together'):
            traces[d,h]=np.mean([.30-np.load(out/f'{s}_{dt}_{h}_{d}.npz')['maps'][:,6:35,:].mean(axis=1)
                                 for s,dt in tests],axis=0)
    pics=[]
    for n in range(33):
        pic=frame(706,388)
        draw=ImageDraw.Draw(pic)
        label(353,24,f'What remains after {n} single waves?',20)
        label(353,54,'Average fall in q per column, across three runs',14)
        for k,d in enumerate(sources):
            x=56+216*k
            label(x+100,91,d.capitalize(),16)
            draw.rectangle((x+93,112,x+107,310),fill='#dde4ec')
            for j in range(4):
                y=310-66*j
                draw.line((x,y,x+200,y),fill='#b5c3cc')
                if not k:
                    label(45,y,'%.2f'%(j*.01),12,anchor='rm')
            for h in ('together','apart'):
                series=traces[d,h][n]
                pts=[(x+i*5,310-round(v*6600)) for i,v in enumerate(series)]
                assert min(y for _,y in pts)>100
                if h=='together':
                    draw.line(pts,fill=navy,width=3)
                else:
                    for px,py in pts:
                        draw.ellipse((px-2,py-2,px+2,py+2),fill='#ba4b09')
            label(x+100,328,'Left       Centre       Right',12)
        label(353,363,'Solid = collision      /      Dots = separate taps      /      Band = original meeting line',13)
        pics.append(pic.quantize(88))
    save('seed_profile',pics,[950]+[180]*32)


if __name__=='__main__':
    profile()
