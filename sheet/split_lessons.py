"""Reproduce the original matched trial with isolated pairs, then shuffle the pairs."""
from counterplay import np,csv,episode,probe,log,perform,hub,row

if __name__=='__main__':
    with open('tap_times.csv') as t:
        times=list(csv.reader(t))[1:]
    with open('split_lessons.csv','w',newline='') as f:
        w=log(f)
        for k in 'BCD':
            for j in range(1,4):
                q=None
                for n,t in enumerate(times):
                    q=episode('A'+k,503,n,q,[0,float(t[j+1])])
                for seed in [1103,1109,1117,1123]:
                    row(w,k+str(j),seed,.005,'A',.6,perform(hub,'A',.6,seed,q=q))
                f.flush()
        for word in ('ABCD','ADCB'):
            q=None
            for n,j in enumerate(np.random.default_rng(907).permutation([1,2,3]*9)):
                q=episode('A'+word[j],907,n,q,[0,.6*j])
            probe(w,word,q,907,True)
            f.flush()
