from common import *
from offspring_movies import tile,frame,label,ImageDraw,save

def movie(keys,titles,name,shift=False):
    if shift:
        from selective import train
        q=train('gentle',(3301,10,1))
    films=[]
    for k in keys:
        film=[]
        if shift:run(q,10,3301901,dy=k,film=film)
        else:run(maps(fresh[0])[k],10,3202701,film=film)
        films.append(film)
    frames=[];times=[]
    for i in range(0,min(60,min(map(len,films)))):
        t=(i+1)*50
        p=frame(732,568)
        title='One tap at three positions' if shift else 'One central tap'
        label(366,24,f'{title}     /     {t/1000:.2f} s',20)
        label(366,53,'Stored change above     /     Emitted light below',14)
        for j,film in enumerate(films):
            x=24+j*239
            f,q,hit=film[i]
            L=np.clip((f-q+.02)/.04,0,1)
            label(x+102,84,titles[j],15)
            p.paste(tile((.30-q)/.06,2,5),(x,103))
            p.paste(tile(L,0,5),(x,320))
            dr=ImageDraw.Draw(p)
            for u,v in [(6,20),(34,20),(20,6),(20,34)]:
                a,b=x+5*u+2,322+5*v
                dr.rectangle((a-6,b-6,a+6,b+6),outline='white',width=1)
        label(366,546,'Squares mark cells 14 steps from centre     /     Learning stays on',13)
        frames.append(p.quantize(64));times.append(1300 if t==1250 else 540 if t in (50,1500,1700) else 70)
    save(name,frames,times)

if __name__=='__main__':
    movie(['initial','turned','blank'],['Trained vertical','Same memory turned','Memory erased'],'common')
    movie(['initial','pairs','apart'],['First line','Then 12 pairs','Then 24 singles'],'common_challenge')
    movie([0,1,2],['Centre','One cell down','Two cells down'],'common_shift',True)
