"""Fresh read streams across orders. Copies at four stages of practice."""
from replay_lab import np,perform,hub,log,row,csv,out
from itertools import permutations

if __name__=='__main__':
    with open('practice.csv','w',newline='') as f:
        w=log(f)
        for seed in [307,311]:
            for i,p in enumerate(permutations('BCD')):
                word='A'+''.join(p)
                stream=seed+100*i
                q=None
                for n in range(10):
                    if n:
                        a=perform(hub,word,.6,stream+1000*n,q=q,film=seed==307 and n==9)
                        assert not a[-1]
                        row(w,word+'teach'+str(n),seed,.005,word,.6,a)
                        q=a[0]
                    if n in [0,1,3,9]:
                        r=perform(hub,'A',.6,stream+50000,q=q,film=seed==307)
                        row(w,word+'read'+str(n),seed,.005,'A',.6,r)
                f.flush()
