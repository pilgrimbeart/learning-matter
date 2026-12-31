from generations_read import *
from offspring import left,right

fixed=[(2901,10,8),(2902,10,8),(2901,5,8)]

def experiment_fixed(tag,w,r):
    seed,ms,n=tag
    s=Sheet(41,seed,ms/1000)
    pulse(s,left|right)
    even=(X+Y)%2==0
    s.q[~even]=.30
    pair=np.stack([s.q,np.full_like(s.q,.30)])
    maps=[pair]
    save_stats(w,tag,0,pair,~even)
    for g in range(1,6):
        end,_=block(pair,seed,ms,n,g)
        mask=even if g%2 else ~even
        assert (pair[:,~mask]==.30).all()
        end[:,mask]=.30
        pair=end
        maps.append(pair)
        save_stats(w,tag,g,pair,mask)
    np.save(out/('%s_%s_%s'%tag),maps)
    probes(tag,maps,r,False)

if __name__=='__main__':
    with open('generations_fixed.csv','w',newline='') as f,open('generations_fixed_read.csv','w',newline='') as h:
        w=csv.writer(f,lineterminator='\n')
        r=csv.writer(h,lineterminator='\n')
        r.writerow(header)
        with open('generations.csv') as source_file:w.writerow(next(csv.reader(source_file)))
        for tag in fixed:
            experiment_fixed(tag,w,r)
            f.flush()
            h.flush()
            print(tag,flush=True)
