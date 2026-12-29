"""Broader strokes of the hand. No physical rim on the medium."""
import dial
from dial import np,csv,log,turn,row

dial.Y,dial.X=np.indices((101,101))-50
X,Y=dial.X,dial.Y
arms=dict(A=(-Y,X),B=(X,Y),C=(Y,-X),D=(-X,-Y))
dial.masks={k:(u>=v)&(u>-v)&(u*u+v*v<=48**2) for k,(u,v) in arms.items()}
dial.tips={k:(u==32)&(v==0) for k,(u,v) in arms.items()}


def swing(w,seed,dt,beat,word,live,film):
    tag=f'wide{word}{beat}_{int(live)}'
    a=turn(seed,dt,word*3,beat,live,tail=32,film=film)
    row(w,tag,seed,dt,word*3,beat,a)
    if live:
        row(w,tag+'reset',seed,dt,'A',beat,
            turn(seed+9000,dt,'A',beat,live,a[0],tail=18,film=film))


if __name__=='__main__':
    with open('lighthouse.csv','w',newline='') as f:
        w=log(f)
        for beat in (1.6,2.1,1.2):
            for word in ('ABCD','ADCB'):
                swing(w,401,.01,beat,word,False,True)
                f.flush()
