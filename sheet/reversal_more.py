from reversal_movies import *

def probes():
    m=maps(3102,10,0,'adaptive')
    pics=[];delays=[]
    for n in [12,13,15,24,36]:
        films=[[],[]]
        arr=compare(m[n],0,3102501,10,films)
        for i in range(0,39):
            p=frame(732,365)
            label(366,21,f'Which wave arrives first?    /    After lesson {n}    /    {(i+1)/10:.1f} s',18)
            label(366,50,'Two fully recovered copies of the centre map    /    Learning frozen',13)
            for k,name in enumerate(['Vertical probe','Stored change','Horizontal probe']):
                x=23+240*k
                label(x+102,78,name,14)
                z=[films[0][i][0]/.45,(.30-m[n])/.08,films[1][i][0].T/.45][k]
                p.paste(tile(z,2 if k==1 else 0,k=5),(x,97))
                if k==1:
                    label(x+102,326,'Vertical training' if n<=12 or n>24 else 'Horizontal training',13)
                else:
                    d=ImageDraw.Draw(p)
                    u,b=[(x+102,284),(x+187,199)][k//2]
                    d.rectangle((u-6,b-6,u+6,b+6),outline='white',width=2)
                    t=arr[k//2]
                    label(x+102,326,f'{t} ms' if (i+1)*100>=t else 'Waiting',14)
            label(366,350,'Square = detector    /    Gold = flame up to 0.45    /    White = 0.30 − q up to 0.08',12)
            pics.append(p.quantize(48));delays.append(840 if i in (0,38) else 60)
    save('reversal_probe',pics,delays)

def interfere():
    t=tests[0]
    q=maps(*t,'adaptive')[12]
    arms=[Sheet(41,3102,.01) for _ in range(4)]
    for s in arms:s.q[:]=q
    pics=[];delays=[]
    for n in range(4):
        films=[[],[],[]]
        for j,mask in enumerate([0,1,left.T]):
            wave(arms[j+1],'adaptive',mask,3102013+n,film=films[j])
        for i in list(range(0,51,2))+[70,100,149]:
            p=frame(754,489)
            label(377,22,f'After learning a vertical line    /    {(15*n+(i+1)/10):.1f} s',18)
            label(377,51,'Same starting memory    /    Four further lessons or silence',14)
            for k,name in enumerate(['Silence','Left + right','Top + bottom','Top only']):
                x=13+188*k
                label(x+82,82,name,14)
                flame,_,mem=(np.zeros_like(q),None,q) if k==0 else films[k-1][i]
                p.paste(tile(flame/.45),(x,105))
                p.paste(tile((.30-mem)/.08,2),(x,294))
            label(377,281,'Flame above    /    Persistent change below',12)
            label(377,474,'Same scales for all panels    /    Flame 0–0.45    /    Stored change 0–0.08',12)
            pics.append(p.quantize(48));delays.append(850 if i==149 else 55)
    for k,name in enumerate(['silence','same','opposite','single_other']):
        assert np.array_equal(arms[k].q,np.load(out/f'challenge_3102_10_adaptive_{name}.npy'))
    save('reversal_interference',pics,delays)

def discount():
    methods=['passive','fast','discount','adaptive']
    data=[maps(3102,10,0,r) for r in methods]
    pics=[];delays=[]
    for i in range(37):
        p=frame(746,364)
        label(373,23,f'How much does forgetting alone explain?    /    Lesson {i}',17)
        label(373,50,'Blank' if not i else 'Train vertical' if i<=12 or i>24 else 'Train horizontal',14)
        for j,name in enumerate(['Slow passive','Fast passive','25% per event','Adaptive']):
            x=12+186*j
            label(x+82,82,name,14)
            p.paste(tile((.30-data[j][i])/.08,2),(x,102))
            lineplot(p,x+20,287,data[j][i])
        label(373,341,'Stored change (0–0.08)    /    V and H bars show the vertical and horizontal lines',13)
        pics.append(p.quantize(48));delays.append(1400 if i in (0,12,13,15,24,25,27) else 270)
    save('reversal_discount',pics,delays)
if __name__=='__main__':
    probes()
    interfere()
    discount()
