from phase_swap import *
from turn_movies import panel,frame,label,ImageDraw,save

def show():
    t,times,films=exchange(2701,True)
    pics=[]
    delays=[]
    for i in range(0,len(films[0]),2):
        tm=(t//10+i+1)/10
        p=frame(628,533)
        label(314,21,'Does the delay travel with the stored thresholds?',18)
        label(314,49,'%.1f s    /    Square = detector    /    Both centres tapped at 4.43 s'%tm,13)
        for k,title in enumerate(['Unchanged','Exchange q at 8.5 s']):
            y=99+219*k
            label(102,y-18,title,14)
            label(296,y-18,'Other sheet',14)
            label(509,y-18,'Threshold differences',14)
            for j,z in enumerate(films[k][i]):
                x=[20,214,427][j]
                p.paste(panel(z,4),(x,y))
                if j<2:
                    ImageDraw.Draw(p).rectangle((x+116,y+76,x+128,y+88),outline='white',width=2)
                    label(x+82,y+180,['Learned centre','Centre restored'][j],12)
                else:label(x+82,y+180,'%d remote cells'%((z&remote).sum()),12)
        label(314,516,'Left and middle = light    /    Right = sites where q differs by at least 0.001',12)
        pics.append(p.quantize(48))
        delays.append(850 if i==0 or abs(tm-8.5)<.05 or abs(tm-13.3)<.05 else 85)
    save('phase_swap',pics,delays)
if __name__=='__main__':show()
