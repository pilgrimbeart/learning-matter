"""One independent set of six learned fields. Four reads from each."""
from replay_lab import np,perform,hub,log,row,csv,out
from itertools import permutations

if __name__=='__main__':
    with open('blind_order.csv','w',newline='') as f,open('tap_times.csv','w',newline='') as g:
        w=log(f)
        tw=csv.writer(g,lineterminator='\n')
        tw.writerow(['episode','A','second','third','fourth'])
        rng=np.random.default_rng(503)
        times=[]
        for n in range(9):
            ts=[0,*list(np.rint((np.arange(1,4)*.6+rng.uniform(-.04,.04,3))*200)/200)]
            times.append(ts)
            tw.writerow([n,*ts])
        for name in ['blank','chord']+['A'+''.join(p) for p in permutations('BCD')]:
            q=None
            if name!='blank':
                word='ABCD' if name=='chord' else name
                for n,t in enumerate(times):
                    a=perform(hub,word,.6,503+1000*n,q=q,
                              when=[0,1.2,1.2,1.2] if name=='chord' else t)
                    assert not a[-1] and a[1]==word
                    row(w,name+'teach'+str(n),503,.005,word,.6,a)
                    q=a[0]
                np.save(out/(name+'_held.npy'),q)
            for seed in [1103,1109,1117,1123]:
                r=perform(hub,'A',.6,seed,q=q,film=seed==1103)
                row(w,name,seed,.005,'A',.6,r)
            f.flush()
