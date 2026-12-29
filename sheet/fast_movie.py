"""Re-run the same read at full resolution near the arrivals."""
from replay_lab import perform,hub
from replay_movies import frame,tile,label,events,data,out,np,save,ImageDraw,white,navy
from replay_check import orders

seed=1103
rows=data('blind_order',seed)
runs=[]
for name in orders:
    q=np.load(out/f'{name}_held.npy')
    r=perform(hub,'A',.6,seed,q=q,film=True,fine=True)
    assert r[2]==[(t,k) for k,t in events(rows[name])]
    runs.append(r[3])
frames=[]
times=[]
for j,i in enumerate([i for i in range(1,721) if i%20==0 or 440<i<520]):
    t=i*.005
    pic=frame(732,570)
    d=ImageDraw.Draw(pic)
    label(13,20,'Only A is tapped   /   First light at B, C and D',18,anchor='lm')
    label(718,20,('Slow motion     ' if 440<i<520 else '')+f'{t:.3f} s',15,anchor='rm')
    for k,name in enumerate(orders):
        x=10+k%3*240
        y=78+k//3*249
        label(x+113,y-18,'Taught   '+' '.join(name),15)
        pic.paste(tile(runs[k][j],176),(x,y))
        obs=events(rows[name])
        for p,(u,v) in hub.items():
            xx=x+(u+.5)*176/61
            yy=y+(v+.5)*176/61
            lit=dict(obs)[p]<=t
            shape=d.rectangle if p=='A' and t<.4 else d.ellipse
            shape((xx-7,yy-7,xx+7,yy+7),fill=white if lit else navy,outline=white)
            label(xx,yy,p,11,navy if lit else white)
        for z,(p,tm) in enumerate(obs):
            label(x+201,y+13+z*43,p if t>=tm else '–',15)
            label(x+201,y+30+z*43,format(tm,'.3f') if t>=tm else '',12)
        label(x+112,y+196,'  '.join(p for p,tm in obs if tm<=t) or '…',17)
    label(366,553,'Gold = flame    /    Blue = change in q    /    White = contact has emitted light',13)
    frames.append(pic.quantize(96))
    times.append(85 if 440<i<520 else 75)
save('one_tap',frames,times)
