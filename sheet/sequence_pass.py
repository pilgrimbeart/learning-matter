"""Fresh training seeds. Experience both histories in sequence."""
from recovery import history,read,rows,out,csv,np
from passage import train


def run(w,seed,ms):
    prior=train(seed,ms)
    for h in ('fresh','trained'):
        _,q,e,_=next(history(seed,ms,[4200],prior if h=='trained' else None))
        for mode in ('both','intact'):
            for rep in range(4):
                _,t,frames=read(seed,ms,rep,q,e,mode,True)
                if mode=='both':
                    assert (t[8]>0).all()
                np.savez(out/f'seq_{seed}_{ms}_{rep}_{h}_{mode}',frames=frames,t=t)
                w.writerow([seed,ms,h,mode,rep,(t[8]>0).sum(),(t[34]>0).sum(),t[34,20]])
                if h=='trained' and mode=='both':
                    ref=np.load(out/f'seq_{seed}_{ms}_{rep}_fresh_both.npz')['t']
                    assert np.array_equal(ref[:9],t[:9])


if __name__=='__main__':
    with open('sequence_pass.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms history mode rep entry exit centre'.split())
        for test in [(1931,10),(1949,10),(1931,5)]:
            run(w,*test)
            f.flush()
