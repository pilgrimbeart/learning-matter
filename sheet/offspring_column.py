from offspring_read import *
from offspring_movies import frame,label,ImageDraw,save,cells,tile

def get(seed,ms):
    if seed<=2806:
        tag=f'{seed}_{ms}_15'
        return [np.load(out/('iso'+tag+'.npy'))[-1,0],np.load(out/(tag+'.npz'))['maps'][-1,2]]
    pair=[Sheet(41,seed,ms/1000) for _ in range(2)]
    pulse(pair[0],left|right)
    pair[0].q[~strip]=.30
    for n in range(1,33):
        for s in pair:
            s.rng=np.random.default_rng(seed*1000+n)
            pulse(s,source)
    return [s.q for s in pair]

def show(films,z):
    pics=[];delays=[]
    for i in range(0,51):
        p=frame(734,511)
        label(367,23,f'One column on a fresh sheet    /    {(i+1)/10:.1f} s',18)
        for j,h in enumerate(['Flame','Fuel','Stored change']):
            label(285+179*j,62,h,14)
        for k,name in enumerate(['With earlier line','Without line']):
            y=84+184*k
            label(100,y+52,name,14)
            at=z[k][37,18]
            label(100,y+84,f'{at} ms' if at<=(i+1)*100 else 'Waiting',16)
            cells(p,203,y,films[k][i])
            ImageDraw.Draw(p).rectangle((272,y+145,282,y+155),outline='white',width=2)
        label(367,459,'Only column 18 transferred    /    Tap at (18,3)    /    Square at (18,37)',14)
        label(367,487,'Fixed scales    •    Flame 0.45    •    Fuel 1    •    0.30 − q  0.025    •    Learning off',12)
        pics.append(p.quantize(48));delays.append(650 if i in (0,30,31,32) else 85)
    save('offspring_column',pics,delays)

if __name__=='__main__':
    with open('offspring_column.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms x draws mean_drop test_ms control_ms saved_ms'.split())
        for seed,ms in [(s,m) for s,m,g in tests if g==15]+[(2807,10),(2808,10)]:
            pair=get(seed,ms)
            for x in (18,22):
                q=[np.where(X==x,a,.30) for a in pair]
                for n in (601,602,603):
                    films=[[],[]] if (seed,ms,x,n)==(2801,10,18,601) else [None,None]
                    z=[read(a,seed*1000+n,ms,x,film) for a,film in zip(q,films)]
                    t,c=[v[37,x] for v in z]
                    w.writerow([seed,ms,x,seed*1000+n,(q[1]-q[0])[:,x].mean(),t,c,c-t])
                    if films[0]:show(films,z)
            f.flush()
