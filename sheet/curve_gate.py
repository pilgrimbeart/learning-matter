"""Cross over one stored value and watch both pulses."""
from curve import out,np,tests
from curve_movie import frame,label,ImageDraw,tile,save


def data(swap):
    a=np.genfromtxt('curve_swap.csv' if swap else 'curve_pair.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
    return a.reshape(3,3,2,8)


def compare():
    a,b=data(0),data(1)
    assert np.array_equal(a['q'][:,:,::-1],b['q'])
    assert np.array_equal(a["source_ms"][:,:,::-1],b["source_ms"])
    for z in (a,b):
        print('accepted, source emission',z['accepted'].sum(),(z['source_ms']>0).sum())
        print('remote per 8, met/apart', (z['remote_ms']>0).sum(axis=-1))
    u,v=a['remote_ms']>0,b['remote_ms']>0
    different=u!=u[:,:,::-1]
    print('different, donor wins',different.sum(),(different&(v!=u)).sum())
    print('donor all',np.sum(v==u[:,:,::-1]),'host all',np.sum(v==u))
    print('when parents agree switches',((~different)&(v!=u)).sum())


def film():
    panels=[]
    for j in (0,1):
        for swap in (0,1):
            for k,h in enumerate(('met','apart')):
                s=tests[j][0]
                a=np.load(out/f'pair_{swap}_{s}_10_37_{h}.npy')
                panels.append((a,data(swap)[j,2,k,0]['remote_ms']))
    pics=[]
    delays=[]
    for i in [*range(0,100,2),*range(104,201)]:
        t=50*(i+1)
        p=frame(706,473)
        label(353,21,f'Two taps, 5.6 s apart    /    {t/1000:.2f} s',19)
        label(202,54,'Original sheets',15)
        label(518,54,'Launch cell q exchanged',15)
        for k,name in enumerate(['Collision','Separate']*2):
            label(123+154*k+10*(k//2),80,name,13)
        for j,(a,arr) in enumerate(panels):
            k=j%4
            x,y=52+154*k+10*(k//2),96+175*(j//4)
            if k==0:
                label(24,y+70,str(tests[j//4][0]),12)
            v=a[i] if i<len(a) else np.zeros((41,41))
            p.paste(tile(np.stack([v,v*0]),143),(x,y))
            draw=ImageDraw.Draw(p)
            draw.ellipse((x+91,y+67,x+101,y+77),outline='white')
            draw.rectangle((x+92,y+127,x+100,y+135),outline='white')
            if t>=5600:
                label(x+72,y+155,'Received' if arr and t>=arr else 'No arrival' if t>=9500 else 'Waiting',13)
        label(353,455,'32 waves from right    /    Circle = taps    /    Square = second pulse detector',13)
        pics.append(p.quantize(80))
        delays.append(75 if t>=5250 else 60)
    save('curve_gate',pics,delays)


if __name__=='__main__':
    compare()
    film()
