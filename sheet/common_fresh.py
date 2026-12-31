from common import *
from selective import train

if __name__=='__main__':
    with open('common_fresh.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first condition dx dy noise N S W E success cells'.split())
        for seed in range(3301,3305):
            for ms in (10,5):
                t=seed,ms,seed%2
                q=train('gentle',t)
                for k,dx,dy in [('trained',0,0),('trained',1,0),('trained',0,1),('trained',2,0),('trained',0,2),('blank',0,0)]:
                    light=[]
                    noise=seed*1000+901
                    hit,end=run(q if k=='trained' else np.full_like(q,.30),ms,noise,dx,dy,light=light)
                    e=list(map(int,light[1250//ms-1]))
                    w.writerow([*t,k,dx,dy,noise,*e,int(e==([0,0,1,1] if seed%2 else [1,1,0,0])),np.count_nonzero(hit)])
                f.flush()
