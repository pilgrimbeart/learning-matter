from turn_movies import panel,frame,label,ImageDraw,save
from phase import out,np,csv

def movie():
    films=[np.load(out/f'phase_{tag}{r}.npy') for tag in ['long','no'] for r in range(2)]
    hits=[]
    for name in ['long','untapped']:
        with open('phase_'+name+'.csv') as f:
            hits.extend([list(map(int,r['times'].split())) for r in csv.DictReader(f) if r['seed']=='2701' and r.get('x','30')=='30'])
    pics=[]
    delays=[]
    for i in range(0,len(films[0]),4):
        t=450+10*i
        p=frame(732,351)
        label(366,21,'Which beats reach the square?    /    %.1f s'%(t/100),18)
        label(366,47,'Tap at 4.43 s where indicated    /    Each mark records one arrival',13)
        for k,name in enumerate(['Learned','Restored']*2):
            x=9+183*k
            label(x+82,77,['Tapped','Untapped'][k//2],15)
            label(x+82,98,name+' centre',13)
            p.paste(panel(films[k][i],4),(x,116))
            d=ImageDraw.Draw(p)
            d.rectangle((x+116,192,x+128,204),outline='white',width=2)
            d.rectangle((x,292,x+163,308),fill='#cbd8e3')
            for hit in hits[k]:
                if hit<=t:
                    u=x+round((hit-450)*163/5550)
                    d.rectangle((u,292,u+2,308),fill='#993d05')
            u=x+round((t-450)*163/5550)
            d.line((u,288,u,312),fill='#132433')
            label(x+82,329,'%d arrivals'%sum(h<=t for h in hits[k]),13)
        pics.append(p.quantize(48))
        delays.append(75)
    save('phase_long',pics,delays)
if __name__=='__main__':movie()
