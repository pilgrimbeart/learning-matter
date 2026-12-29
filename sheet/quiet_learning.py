"""Branch only to compare possible continuations of a complete history."""
import copy
from quiet import trial,Sheet,X,Y,out,csv,np,advance
from quiet_runs import strip


def run(w,seed,ms):
    s=Sheet(41,seed,ms/1000)
    for i in range(24*14000//ms):
        if i%(14000//ms)==0:
            assert s.strike((X==3)&(Y==20)).any()
        advance(s)
    assert not s.flame.any() and s.energy.min()==1
    blank=Sheet(41,seed,ms/1000)
    # A quiescent full sheet stays exactly unchanged. Match future random draws.
    blank.rng=copy.deepcopy(s.rng)
    for read in range(6000,9001,250):
        for h,state in [('rest',blank),('trained',s)]:
            a,e,q,f,info=trial(seed,ms,strip,4000,read,True,state=copy.deepcopy(state))
            w.writerow([seed,ms,read,h,*info,(a[8]>0).sum(),a[8,20],(a[34]>0).sum(),a[34,20]])
            if h=='rest':
                prev=f
                passed=a[34].any()
            elif passed!=a[34].any():
                print(seed,ms,read,passed,a[34].any(),flush=True)
                np.savez(out/f'learn_{seed}_{ms}_{read}',rest=prev,trained=f)


if __name__=='__main__':
    with open('quiet_learning.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms read history accepted lit_samples residual_flames entry entry_ms exit exit_ms'.split())
        for test in [(2051,10),(2063,10),(2051,5)]:
            run(w,*test)
            f.flush()
