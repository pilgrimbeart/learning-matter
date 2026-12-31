from phase_sides import *
from turn_movies import panel,frame,label,ImageDraw,save

def delay():
    t,s=branch(2701)
    films=[]
    arrivals=[]
    for reset,m in [(1,None),(0,None),(0,masks(t,s)['toward'])]:
        film=[]
        _,z=path(t,s,reset,m,film)
        arrivals.append(z[20,30])
        films.append(film)
    pics=[]
    delays=[]
    for i in range(t+1,851,4):
        p=frame(706,388)
        label(353,21,'The centre lights early. The distant cell lights late.    %.2f s'%(i/100),17)
        label(353,49,'Same tap at 4.43 s    /    Circle = centre    /    Square = ten cells to the right',13)
        d=ImageDraw.Draw(p)
        for k,name in enumerate(['Centre q restored','Learned centre','Early ignitions blocked']):
            x=15+233*k
            y=100
            label(x+102,78,name,14)
            z,dark=films[k][i-t-1]
            p.paste(panel(z,5),(x,y))
            for v,u in np.argwhere(dark):
                a=x+5*u+2
                b=y+5*v+2
                d.rectangle((a-1,b-1,a+1,b+1),fill='#9eeafb')
            d.ellipse((x+96,y+96,x+108,y+108),outline='white')
            d.rectangle((x+146,y+96,x+158,y+108),outline='white',width=2)
            label(x+102,329,('Arrival   %.2f s'%(arrivals[k]/100)) if i>=arrivals[k] else 'Waiting',15)
        label(353,354,'Gold = light    /    Dots = ignited since the tap, still without light',12)
        label(353,375,'Right panel blocks selected ignitions on the detector side until 5.70 s',12)
        pics.append(p.quantize(48))
        delays.append(850 if i in (444,536,728,764) else 70)
    save('phase_delay',pics,delays)
if __name__=='__main__':delay()
