"""Distance from the original three-column seed, signed and absolute effects."""
from offspring_isolate import *
from replay_movies import frame,label,Image,ImageDraw,save

def profile():
    with open('offspring_profile.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms gap wave arm dx signed absolute'.split())
        values=[]
        for seed,ms,gap in tests:
            tag=f'{seed}_{ms}_{gap}'
            control=np.load(out/(tag+'.npz'))['maps'][:,2]
            pair=np.load(out/('iso'+tag+'.npy'))
            d=control[:,None]-pair
            if ms==10 and gap==15:values.append(d)
            for i in range(33):
                for j,name in enumerate(['line','noise']):
                    for x in range(41):
                        col=d[i,j,:,x]
                        w.writerow([seed,ms,gap,i,name,x-20,col.mean(),abs(col).mean()])
    mean=np.mean(values,axis=(0,3))
    pics=[];delays=[]
    limit=max(abs(mean[:,:,~strip[0]]).max()*1.1,.0005)
    for n in range(33):
        p=frame(732,398)
        label(366,22,f'Does extra writing spread?    /    {n} of 32 oblique waves',19)
        label(366,53,'Mean fall in q relative to the virgin control    /    Six sheets at 10 ms',14)
        d=ImageDraw.Draw(p)
        d.rectangle((342,91,390,296),fill='#cbd5df')
        for v in [-1,0,1]:
            y=194-v*100
            d.line((66,y,666,y),fill='#93a4b5')
            label(33,y,f'{v*limit:.4f}',12)
        for x in range(0,41,5):
            label(66+15*x,311,str(x),12)
        for j in [1,0]:
            for start,end in [(0,19),(22,41)]:
                xy=[(66+15*x,194-100*mean[n,j,x]/limit) for x in range(start,end)]
                if j==0:d.line(xy,fill='#005d89',width=3)
                else:
                    for x,y in xy:d.ellipse((x-3,y-3,x+3,y+3),fill='#a64c00')
        label(366,336,'Column    /    Grey = original strip omitted    /    Tap above column 8',13)
        label(366,369,'Solid = collision strip    •    Dots = independent noise without a collision',14)
        pics.append(p.quantize(48));delays.append(180)
    save('offspring_profile',pics,delays)
if __name__=='__main__':profile()
