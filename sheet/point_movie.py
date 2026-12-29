"""Last rotation and release, aligned to the final offered tap."""
from replay_movies import out,np,frame,tile,save,label,ImageDraw,white,navy,square

beats=[1.4,2.4,3.4]
runs=[np.load(out/f'spin{b}_1_211.npy') for b in beats]
frames=[]
for i in range(-50,61):
    pic=frame(630,302)
    d=ImageDraw.Draw(pic)
    label(10,22,'Last taps around the square',18,anchor='lm')
    label(620,22,f'{i/10:+.1f} s from last tap',14,anchor='rm')
    for k,b in enumerate(beats):
        x=12+206*k
        j=round(b*190)+i-1
        a=runs[k]
        label(x+96,55,f'{b} s between taps',14)
        pic.paste(tile(a[min(len(a)-1,j)],192),(x,75))
        for idx,(p,(u,v)) in enumerate(square.items()):
            xx=x+(u+.5)*192/61
            yy=75+(v+.5)*192/61
            tap=any(0<i/10+(19-n)*b<=.4 for n in range(idx,20,4))
            shape=d.rectangle if tap else d.ellipse
            shape((xx-8,yy-8,xx+8,yy+8),fill='#ff8665' if tap else navy,outline=white)
            label(xx,yy,p,11,white)
    label(315,284,'Red square = offered tap    /    Gold = flame    /    Blue = change in q',12)
    frames.append(pic.quantize(64))
save('point_turn',frames,[65]*len(frames))
