"""Fresh update and light draws from the same pre-tap state."""
from turn_scan import *


def replay(w,tag,s,site,limit):
    for seed in range(2301,2313):
        base=copy.deepcopy(s)
        base.rng=np.random.default_rng(seed)
        for choice in (None,site):
            a=play(copy.deepcopy(base),choice,limit)
            w.writerow([tag,seed,int(choice is not None),*stats(a)])


if __name__=='__main__':
    with open('turn_noise.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('case seed tapped accepted elapsed active returns times plus minus multiple'.split())
        for tag,name,offset,site,limit in [('late','late23000',400,(8,20),2600),
                                            ('miss','6000',250,(20,20),1200)]:
            s=load(name)
            for _ in range(offset):
                advance(s)
            replay(w,tag,s,site,limit)
            f.flush()
