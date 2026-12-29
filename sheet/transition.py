"""Pair different stored thresholds with the same recovering band."""
from recovery import history,read,tests,rows,out,csv,np


def run(w,seed,ms,f):
    q=np.load(out/f'q_{seed}_{ms}.npy')
    for delay,_,e,_ in history(seed,ms,range(4000,4501,50)):
        for rep in range(3,6):
            for mode in ('fuel','both'):
                _,t,frames=read(seed,ms,rep,q,e,mode,True)
                if mode=='fuel':
                    ref=t
                else:
                    assert np.array_equal(ref[:9],t[:9])
                hits=np.flatnonzero(t[34])
                w.writerow([seed,ms,delay,rep,mode,(t[8]>0).sum(),len(hits),t[34,20],
                            t[34,hits].min() if len(hits) else 0])
                if mode=='fuel':
                    prev=frames
                elif t[34].any()!=ref[34].any():
                    print('different',seed,ms,delay,rep,ref[34,20],t[34,20],flush=True)
                    np.savez(out/f'diff_{seed}_{ms}_{delay}_{rep}',fresh=prev,trained=frames)
        f.flush()


if __name__=='__main__':
    with open('transition.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms delay rep mode entry exit centre first'.split())
        for test in tests:
            run(w,*test,f)
