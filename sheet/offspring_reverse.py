from offspring_isolate import *
from offspring_movies import frame,label,ImageDraw,tile,save

def reverse(seed,ms,w):
    tag=f'{seed}_{ms}_15'
    maps=np.load(out/(tag+'.npz'))['maps']
    forward=np.load(out/('iso'+tag+'.npy'))[:,0]-maps[:,2]
    arms=[Sheet(41,seed,ms/1000) for _ in range(2)]
    arms[0].q[strip]=maps[0,0][strip]
    frames=[]
    for n in range(33):
        if n:
            for a in arms:
                a.rng=np.random.default_rng(seed*1000+n)
                pulse(a,(X==32)&(Y==8))
        frames.append(arms[0].q-arms[1].q)
        for x,d in [(8,forward[n]),(32,frames[-1])]:
            w.writerow([seed,ms,n,x,*[int((abs(d[m])>=.001).sum()) for m in (X<12,X>28)]])
    return np.stack([forward,frames])

def movie(data):
    pics=[];delays=[]
    for n in range(33):
        p=frame(628,453)
        label(314,21,f'Move the tap, keep the same line    /    Wave {n}',18)
        label(314,49,'Absolute q difference from a matched sheet without the line',14)
        for j,x in enumerate([8,32]):
            u=33+314*j
            label(u+123,79,f'Tap at ({x},8)',14)
            z=abs(data[j,n])
            p.paste(tile(z/.006,2,k=6),(u,99))
            d=ImageDraw.Draw(p)
            a=u+6*x+3
            d.ellipse((a-7,143,a+7,157),outline='#ffa52d',width=2)
            for k in (19,22):d.line((u+6*k,99,u+6*k,344),fill='#64bcdb')
            for k in (12,29):
                for v in range(99,345,10):d.line((u+6*k,v,u+6*k,v+5),fill='#ffa52d',width=2)
            label(u+123,369,'Left   %d         Right   %d'%tuple((z[m]>=.001).sum() for m in (X<12,X>28)),14)
        label(314,399,'Counts beyond dashed lines where |Δq| ≥ 0.001    /    White at 0.006',13)
        label(314,427,'Solid lines enclose the initial mark. Circle marks the repeated tap.',13)
        pics.append(p.quantize(48));delays.append(180 if n else 900)
    save('offspring_reverse',pics,delays)
if __name__=='__main__':
    with open('offspring_reverse.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms wave x left right'.split())
        for test in [(2801,10),(2802,10),(2801,5)]:
            data=reverse(*test,w)
            if test==(2801,10):movie(data)
            f.flush()
