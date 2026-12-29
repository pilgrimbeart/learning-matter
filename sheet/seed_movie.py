"""Film the raw activity and the persistent field at the end of each trial."""
from seed import np,out,sources,tests
from replay_movies import frame,label,ImageDraw,save,navy,tile

histories=['together','apart','fresh']


def movie():
    runs={(h,d):dict(np.load(out/f'1701_10_{h}_{d}.npz'))
          for h in histories for d in sources}
    pics=[]
    delays=[]
    for phase in (1,0,32):
        for i in range(0,100 if phase else 33,2 if phase else 1):
            pic=frame(642,630)
            title=(f'Wave {phase}    /    {(i+1)*.05:.2f} s after tap' if phase else
                   f'Persistent change after {i} waves')
            label(321,20,title,19)
            label(321,46,'Moving ring = flame     /     Brighter background = more change in q',13)
            for c,name in enumerate(['Along','Across','Diagonal']):
                x=126+c*170
                label(x+82,72,name,15)
                for r,h in enumerate(histories):
                    y=88+170*r
                    if not c:
                        label(62,y+71,['Collision','Separate','Fresh'][r],14)
                        label(62,y+93,['2 taps','2 taps','0 taps'][r],12)
                    a=runs[h,list(sources)[c]]
                    q=a['maps'][phase-1 if phase else i]
                    v=a['frames'][int(phase==32),i] if phase else np.zeros_like(q)
                    f=np.stack([v,(.30-q)*7500]).clip(0,255)
                    pic.paste(tile(f,164),(x,y))
                    draw=ImageDraw.Draw(pic)
                    sx,sy=sources[list(sources)[c]]
                    for x1,y1 in [(x+2+4*sx,y+2+4*sy),(x+162-4*sx,y+162-4*sy)]:
                        if x1==x+2+4*sx and y1==y+2+4*sy:
                            draw.ellipse((x1-4,y1-4,x1+4,y1+4),outline='white',width=2)
                        else:
                            draw.rectangle((x1-4,y1-4,x1+4,y1+4),outline='white',width=2)
            label(321,611,'Circle = repeated tap      /      Square = listening point',13)
            pics.append(pic.quantize(88))
            delays.append(70 if phase else 180)
        delays[-1]=1400
    save('seed_waves',pics,delays)


if __name__=='__main__':
    movie()
