from generations_long import *
from offspring_movies import tile,frame,label,ImageDraw,save
edge=np.minimum.reduce([X,40-X,Y,40-Y])<5

def stats(maps,tag,w):
    original=maps[0,0]<.3
    for g,(a,b) in enumerate(maps):
        diff=abs(a-b)
        for region,m in [('edge',edge),('inside',~edge)]:
            w.writerow([*tag,g,region,m.sum(),(diff[m]>=.001).sum(),diff[m].mean(),
                        (a[m]==.22).sum(),(b[m]==.22).sum(),((a[m]==.22)&(b[m]==.22)).sum(),
                        ((a[m]==.30)&(b[m]==.30)).sum(),(original&m&(diff>=.001)).sum()])

def show(maps):
    pics=[];delays=[]
    for g,(a,b) in enumerate(maps):
        p=frame(784,415)
        label(392,21,f'Where does the difference go?    /    Generation {g}',18)
        label(392,49,'32 oblique waves per generation    /    After recovery and parent erasure',13)
        for j,title in enumerate(['Collision lineage','No collision','Absolute difference']):
            x=29+260*j
            label(x+102,83,title,14)
            z=(.30-a,.30-b,abs(a-b))[j]
            p.paste(tile(z/(.08 if j<2 else .02),2 if j<2 else 0,k=5),(x,104))
            if j==2:
                ImageDraw.Draw(p).rectangle((x+25,129,x+179,283),outline='#79d5ec')
                txt='%d near edge'%((edge&(z>=.001)).sum())
            else:txt='%d at floor'%(((a,b)[j]==.22).sum())
            label(x+102,330,txt,14)
        label(392,362,'White at q = 0.22    /    Gold at |Δq| ≥ 0.02    /    Tap at (8,8)',13)
        label(392,386,'Edge count includes differences ≥ 0.001 outside the square, in the outer five rows or columns.',12)
        pics.append(p.quantize(64));delays.append(1500)
    save('generations_space',pics,delays)

if __name__=='__main__':
    with open('generations_space.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms waves generation region size changed absolute floor_a floor_b floor_both both_virgin original_changed'.split())
        for tag in cases+extra:
            a=np.load(out/('%s_%s_%s.npz'%tag))['maps']
            stats(a,tag,w)
            if tag==(2801,10,32):show(a)
