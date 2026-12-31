"""Frame labels and fixed brightness scales across all sheets and times."""
from offspring_read import *
from replay_movies import frame,label,Image,ImageDraw,save

def tile(v,palette=0,k=4):
    fg=np.array([(255,193,80),(109,221,243),(244,245,249),(254,172,78)])[palette]
    bg=np.array([9,23,41])
    return Image.fromarray((bg+(fg-bg)*np.clip(v,0,1)[:,:,None]).astype('uint8')).resize((41*k,41*k),0)

def cells(p,x,y,v):
    a,b,c=v
    for j,u in enumerate([a/.45,b,(.30-c)/.025]):
        p.paste(tile(u,j),(x+179*j,y))

def still(q):
    return np.stack((np.zeros_like(q),np.ones_like(q),q))

def main():
    data=dict(np.load(out/'2801_10_15.npz'))
    pics=[];delays=[]
    def draw(m,title,delay):
        p=frame(840,686)
        label(420,22,title,18)
        for j,h in enumerate(['Flame','Fuel','Stored change','|q A − q C|']):
            label(195+179*j,60,h,14)
        for j,name in enumerate([('A','Collision','Learning'),('B','Collision','Frozen'),('C','Virgin','Learning')]):
            y=80+178*j
            cells(p,113,y,m[j])
            for i,h in enumerate(name):label(55,y+51+26*i,h,19 if i==0 else 13)
        p.paste(tile(abs(m[0,2]-m[2,2])/.012,3),(650,80))
        d=ImageDraw.Draw(p)
        for y,lines in [(269,['First stimulus','Two points','(8,20) and (32,20)']),(401,['Then 32 waves','One point at (8,8)','15 s between taps']),(526,['Light pixels','Larger values','Fixed scales'])]:
            for i,h in enumerate(lines):label(732,y+i*23,h,14 if i==0 else 12)
        label(420,631,'Stored change = 0.30 − q     /     Brighter means a lower threshold',14)
        label(420,660,'Brightness limits     •     Flame 0.45     •     Fuel 1     •     Stored change 0.025     •     Difference 0.012',12)
        pics.append(p.quantize(64));delays.append(delay)
    blank=still(np.full_like(X,.30,dtype=float))
    for i in list(range(0,51,2))+[60,80,100,120,149]:
        c=data['collision'][i]
        draw(np.stack([c,c,blank]),f'Writing the starting line    /    {(i+1)/10:.1f} s    /    B freezes after recovery',80 if i!=149 else 1150)
    for n in (1,32):
        if n==32:
            for j in range(2,32):
                draw(np.stack([still(q) for q in data['maps'][j]]),f'After full recovery    /    {j} waves',115)
        for i in list(range(0,61,2))+[70,80,100,120,149]:
            draw(np.stack([data[f'w{n}_{j}'][i] for j in range(3)]),f'Oblique wave {n} of 32    /    {(i+1)/10:.1f} s after tap',75 if i!=149 else 1000)
    save('offspring',pics,delays)

if __name__=='__main__':main()
