"""Movies from simulated fields. The learned quantity is 0.30 minus q."""
from reversal_read import *
from offspring_movies import tile,frame,label,Image,ImageDraw,save
names=['Original','Signed','Passive','Early','Adaptive']

def lineplot(p,x,y,q):
    d=ImageDraw.Draw(p)
    for i,mask in enumerate([v,h]):
        pct=(.30-q[mask]).mean()/.08
        label(x+8,y+i*21,'VH'[i],12)
        d.rectangle((x+22,y-5+i*21,x+122,y+5+i*21),fill='#cddae3')
        if pct>0:
            d.rectangle((x+22,y-5+i*21,x+22+round(pct*100),y+5+i*21),fill=['#0069a6','#a74a02'][i])

def allrules():
    data=[maps(3102,10,0,r) for r in methods]
    pics=[];delays=[]
    for i in range(37):
        axis=max(i-1,0)//12%2
        p=frame(734,346)
        label(367,23,'Which line is remembered?    /    Lesson %d of 36'%i,18)
        title=['Left and right taps train a vertical line','Top and bottom taps train a horizontal line'][axis]
        label(367,54,title if i else 'All sheets start blank',14)
        for j,m in enumerate(data):
            x=14+145*j
            label(x+61,85,names[j],14)
            p.paste(tile((.30-m[i])/.08,2,k=3),(x,103))
            if i:
                for y0,x0 in np.argwhere(fronts[axis]):
                    u=x+3*x0+1
                    b=104+3*y0
                    ImageDraw.Draw(p).ellipse((u-5,b-5,u+5,b+5),outline='#ffa52d',width=2)
            lineplot(p,x,247,m[i])
        label(367,299,'Brightness = stored change (0.30 − q)    /    Rings = taps    /    All sheets fully recovered',13)
        label(367,324,'Bars show mean change along each axis. V = vertical, H = horizontal. Full scale 0.08.',12)
        pics.append(p.quantize(48));delays.append(1500 if i in (0,12,13,15,24,25,27) else 300)
    save('reversal',pics,delays)

def transition():
    m=maps(3102,10,0,'adaptive')
    pics=[];delays=[]
    for n in [12,13,14,15,16,24,25,36]:
        axis=(n-1)//12%2
        s=Sheet(41,3102,.01)
        s.q[:]=m[n-1]
        film=[]
        wave(s,'adaptive',axis,3102000+n,film=film)
        assert np.array_equal(s.q,m[n])
        for k in list(range(0,42,2))+[55,95,149]:
            p=frame(682,376)
            label(341,22,f'Adaptive rule    /    Lesson {n}    /    {(k+1)/10:.1f} s',18)
            label(341,49,['Left and right taps','Top and bottom taps'][axis]+'    /    Circles mark both sources',13)
            for j,name in enumerate(['Flame','Fuel','Stored change']):
                x=12+j*226
                label(x+102,78,name,14)
                f,e,q=film[k]
                p.paste(tile([f/.45,e,(.30-q)/.08][j],j,k=5),(x,99))
                if j==0:
                    for yy,xx in np.argwhere(fronts[axis]):
                        u=x+xx*5+2
                        b=99+yy*5+2
                        ImageDraw.Draw(p).ellipse((u-7,b-7,u+7,b+7),outline='white')
            label(341,330,'White = lower emission threshold    /    Brightness limits 0.45, 1 and 0.08',13)
            label(341,354,'Selected lessons from one continuous history, 15 seconds apart',12)
            pics.append(p.quantize(48));delays.append(790 if k==149 else 65)
    save('reversal_wave',pics,delays)

def long():
    data=np.load(out/'alternating.npy')
    pics=[];delays=[]
    for n,q in enumerate(data):
        p=frame(695,349)
        label(347,23,'Ten alternating blocks    /    Lesson %d'%n,18)
        p.paste(tile((.30-q)/.08,2,k=5),(18,77))
        label(120,54,'Stored change',14)
        d=ImageDraw.Draw(p)
        for i in range(10):
            x=264+i*41
            d.rectangle((x,77,x+40,282),fill=['#e1ebf3','#f6e8d8'][i%2])
            label(x+20,62,'VH'[i%2],12)
        for j,mask in enumerate([v,h]):
            def xy(i):return (264+i*410/120,282-205*(.30-data[i][mask]).mean()/.03)
            for i in range(1,n+1):
                d.line((*xy(i-1),*xy(i)),fill=['#0069a6','#a74a02'][j],width=2)
                if i%3==0 and j:
                    u,b=xy(i)
                    d.rectangle((u-2,b-2,u+2,b+2),fill='#a74a02')
        label(347,304,'Mean stored change on each line    /    Vertical solid    /    Horizontal with squares',13)
        label(347,329,'Map scale 0–0.08    /    Graph scale 0–0.03    /    V and H indicate the trained line',12)
        pics.append(p.quantize(48));delays.append(620 if n%12==0 else 95)
    save('reversal_long',pics,delays)
if __name__=='__main__':
    allrules()
    transition()
    long()
