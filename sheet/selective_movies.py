"""Movies use actual matched frames. Fixed scales across arms."""
from selective_reads import *
from offspring_movies import tile,frame,label,ImageDraw,save

def evidence():
    data=np.load(out/'evidence.npz')
    pics=[];delays=[]
    for i,(pair,one) in enumerate(zip(data['pair'],data['single'])):
        p=frame(752,394)
        label(376,23,f'What light reaches the old line?    /    {(i+1)/10:.1f} s',18)
        label(376,51,'Top and bottom taps compared with each tap alone on copies with identical noise',13)
        for j,(z,name) in enumerate([(pair,'Both taps'),(one,'Nearer tap alone'),(abs(pair-one),'Absolute difference')]):
            x=27+245*j
            label(x+102,82,name,14)
            p.paste(tile(z/7 if j<2 else z,0 if j<2 else 2,k=5),(x,103))
            d=ImageDraw.Draw(p)
            for y in (6,24):
                d.rectangle((x+94,102+5*y,x+110,103+5*(y+11)),outline='#69d1e8')
            if j==1:d.line((x,207,x+204,207),fill='#95a7b9')
        label(376,331,'Boxes = old line under test    /    Middle joins the nearer half of two single-wave runs',13)
        label(376,358,'Incoming light saturates at 7    /    Absolute difference saturates at 1',12)
        label(376,379,'Learning frozen during measurement',12)
        pics.append(p.quantize(48));delays.append(350 if i in (0,15,20,25) else 70)
    save('evidence',pics,delays)

def lesson():
    pics=[];delays=[]
    t=(3202,10,0)
    kinds=['pair','alternating','single']
    data=[load(t,'gentle',k) for k in kinds]
    for n in range(13):
        p=frame(763,423)
        label(381,23,f'One vertical memory, three histories    /    {n} of 12',18)
        label(381,50,'Stored change after full recovery    /    Brighter means a lower emission threshold',13)
        for j,title in enumerate(['Together','Alternating','Top only']):
            x=25+j*254
            label(x+102,83,title,15)
            q=data[j][n]
            p.paste(tile((.30-q)/.06,2,k=5),(x,103))
            d=ImageDraw.Draw(p)
            if n:
                for y in ([8,32] if j==0 else [32] if j==1 and n%2==0 else [8]):
                    d.ellipse((x+95,98+y*5,x+109,112+y*5),outline='#ffa52d',width=2)
            for k,mask in enumerate([v,h]):
                u=335+k*23
                label(x+14,u,'VH'[k],13)
                d.rectangle((x+35,u-6,x+198,u+6),fill='#cbd5df')
                d.rectangle((x+35,u-6,x+35+round(163*(.30-q[mask]).mean()/.04),u+6),fill=['#196390','#ae5005'][k])
        label(381,393,'Rings mark taps    /    Map limit 0.06    /    V and H bars show mean change up to 0.04',13)
        pics.append(p.quantize(64));delays.append(400 if n else 1400)
    save('selective',pics,delays)

def dynamics():
    t=(3202,10,0)
    pics=[];delays=[]
    for n in [1,6,12]:
        films=[]
        for kind in ['pair','alternating']:
            m=load(t,'gentle',kind)
            s=Sheet(41,3202,.01)
            s.q[:]=m[n-1]
            film=[]
            wave(s,'gentle',1,kind,n,3202012+n,film=film)
            assert np.array_equal(s.q,m[n])
            films.append(film)
        for i in range(0,51,2):
            p=frame(698,491)
            label(349,22,f'Input {n} of 12    /    {(i+1)/10:.1f} s since tap',18)
            label(349,48,'Left and right training has already written a vertical line',13)
            for k,title in enumerate(['Flame','Fuel','Stored change']):
                label(239+179*k,76,title,14)
            for j,title in enumerate(['Together','Alternating']):
                y=94+179*j
                label(76,y+67,title,15)
                label(76,y+93,('Top + bottom' if j==0 else ('Top' if n%2 else 'Bottom')),12)
                f,e,q=films[j][i]
                for k,arr in enumerate([f/.45,e,(.30-q)/.06]):p.paste(tile(arr,k),(157+k*179,y))
            label(349,462,'Brightness limits    /    Flame 0.45    /    Fuel 1    /    0.30 − q  0.06',13)
            pics.append(p.quantize(48));delays.append(750 if i in (0,50) else 90)
    save('selective_waves',pics,delays)

if __name__=='__main__':
    evidence()
    lesson()
    dynamics()
