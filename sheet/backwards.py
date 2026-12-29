"""Fresh independently trained fields, then a different tune on each."""
from replay_lab import np,perform,hub,log,row,csv,out
from itertools import permutations

if __name__=='__main__':
    with open('backwards.csv','w',newline='') as f:
        w=log(f)
        for group in (601,607):
            for i,p in enumerate(permutations('BCD')):
                word='A'+''.join(p)
                stream=group+i*100
                rng=np.random.default_rng(stream)
                q=None
                for n in range(19):
                    if n:
                        when=[0,*list(np.rint((np.arange(1,4)*.6+rng.uniform(-.04,.04,3))*200)/200)]
                        play=word if n<=9 else 'A'+word[:0:-1]
                        a=perform(hub,play,.6,stream+n*10000,q=q,when=when)
                        assert not a[-1] and a[1]==play
                        row(w,word+'teach'+str(n),group,.005,play,.6,a)
                        q=a[0]
                    if n in [0,9,18]:
                        r=perform(hub,'A',.6,stream+500000,q=q,film=group==601)
                        row(w,word+'read'+str(n),group,.005,'A',.6,r)
                        f.flush()
