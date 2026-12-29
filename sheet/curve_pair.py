"""Fixed gap from Study 2. No recovery reset within the pair."""
from curve import out,np,tests,X,Y,Sheet,advance
import csv


def pair(seed,ms,x,h,rep,swap=False):
    s=Sheet(41,seed+30000+rep,ms/1000)
    s.q[:]=np.load(out/f'{seed}_{ms}_{h}_{x or 3}.npy')[-1 if x else 0]
    if swap:
        donor="met" if h=="apart" else "apart"
        s.q[20,27]=np.load(out/f"{seed}_{ms}_{donor}_{x or 3}.npy")[-1 if x else 0,20,27]
    q=s.q[20,27]
    mask=(X==27)&(Y==20)
    hits=[[],[]]
    old=np.zeros(2,bool)
    frames=[]
    record=rep==0
    for i in range(11000//ms):
        if i*ms in (0,5600):
            accepted=s.strike(mask).any()
        advance(s)
        new=s.flame[[20,37],27]>s.q[[20,37],27]-.02
        for j in np.flatnonzero(new&~old):
            hits[j].append((i+1)*ms)
        old=new
        if record and (i+1)%(50//ms)==0:
            frames.append((450*s.flame).clip(0,255).astype('uint8'))
        if i*ms>5600 and not s.flame.any():
            break
    assert all(t and t[0]<5600 for t in hits)
    if record:
        np.save(out/f'pair_{int(swap)}_{seed}_{ms}_{x}_{h}.npy',frames)
    return [seed,ms,x,h,rep,q,int(accepted),*[t[1] if len(t)>1 else 0 for t in hits]]


def batch(swap):
    with open("curve_swap.csv" if swap else "curve_pair.csv",'w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms x history rep q accepted source_ms remote_ms'.split())
        for s,m in tests:
            for x in (0,3,37):
                for h in ('met','apart'):
                    for rep in range(8):
                        w.writerow(pair(s,m,x,h,rep,swap))
                    f.flush()


if __name__=="__main__":
    batch(False)
    batch(True)
