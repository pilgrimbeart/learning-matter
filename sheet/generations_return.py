"""Which region of G2 carries the measured advantage?"""
from generations_long import *
from offspring_movies import tile,frame,label,ImageDraw,save

def cuts(tag):
    seed,ms,n=tag
    maps=np.load(out/('%s_%s_%s.npz'%tag))['maps']
    site=maps[0,0]<.30
    pair=maps[2]
    used=(pair<.30).any(axis=0)
    others=np.flatnonzero(used&~site)
    count=int((site&used).sum())
    rng=np.random.default_rng(seed+90000)
    assert len(others)>=count
    control=np.ones_like(site)
    control.flat[rng.choice(others,size=count,replace=False)]=False
    return site,used,dict(full=pair,original=np.where(site,pair,.30),elsewhere=np.where(site,.30,pair),random=np.where(control,pair,.30))

def run(tag,w):
    seed,ms,n=tag
    site,used,variants=cuts(tag)
    for name,pair in variants.items():
        for rep in range(3):
            draws=seed*1000+500+rep
            a,b=[read(q,draws,ms,20) for q in pair]
            w.writerow([seed,ms,n,name,draws,site.sum(),(site&used).sum(),used.sum(),np.abs(pair[1]-pair[0]).sum(),a[37,20],b[37,20],b[37,20]-a[37,20]])

def movie():
    tag=(2801,10,32)
    site,used,variants=cuts(tag)
    pics=[];delays=[]
    for name,heading in [('full','All surviving G2 marks'),('original','Only the original collision sites'),('elsewhere','Only sites outside the original mark'),('random','Same number erased at random')]:
        pair=variants[name]
        films=[[],[]]
        arr=[read(q,2801500,10,20,f)[37,20] for q,f in zip(pair,films)]
        for i in range(41):
            p=frame(762,475)
            label(381,20,f'{heading}    /    {(i+1)/10:.1f} s',18)
            for j,title in enumerate(['Flame','Fuel','Stored change','G0 sites']):
                label(216+151*j,56,title,14)
            for j,h in enumerate(['Collision','Control']):
                y=77+163*j
                label(71,y+43,h,14)
                label(71,y+75,f'{arr[j]} ms' if (i+1)*100>=arr[j] else 'Waiting',14)
                flame,fuel,q=films[j][i]
                for k,v in enumerate([flame/.45,fuel,(.3-q)/.08,site]):
                    p.paste(tile(v,k,k=3),(155+151*k,y))
                ImageDraw.Draw(p).rectangle((211,y+107,221,y+117),outline='white')
            label(381,393,'Learning off    /    Tap at (20,3)    /    Square at (20,37)',14)
            label(381,422,'The same sites were erased on both sheets after G1. G2 could write there again.',13)
            label(381,448,'Scale limits    •    Flame 0.45    •    Fuel 1    •    0.30 − q  0.08    •    G0 sites shown for reference',12)
            pics.append(p.quantize(48));delays.append(1200 if i==40 else 65)
    save('generations_return',pics,delays)

if __name__=='__main__':
    with open('generations_return.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms waves variant draws original rewritten occupied total_abs collision_ms blank_ms saved_ms'.split())
        for tag in cases[-2:]+extra:
            run(tag,w)
            f.flush()
    movie()
