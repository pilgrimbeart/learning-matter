"""Reproduce the surprising run, including exact light-onset times after the drive."""
from train_beats import prepare,centre,advance,np,csv,out,copy
from seed import Sheet


from functools import lru_cache


@lru_cache(None)
def prepared(ms):
    return prepare(2203,ms,"pair",10)


def tail(w,ms,training,omit,limit):
    s=copy.deepcopy(prepared(ms))
    if not training:
        b=Sheet(41,2203,ms/1000)
        b.rng=copy.deepcopy(s.rng)
        s=b
    for k in range(1,31):
        if k!=omit:
            s.strike(centre)
        for i in range(5600//ms):
            advance(s)
    old=s.flame[20,20]>s.q[20,20]-.02
    events=[]
    trace=[]
    steps=0
    while s.flame.any() and steps<limit*1000//ms:
        advance(s)
        steps+=1
        new=s.flame[20,20]>s.q[20,20]-.02
        if new and not old:
            events.append(steps*ms)
        old=new
        if steps*ms<=120000 and steps*ms%100==0:
            trace.append(s.flame>s.q-.02)
    if training and ms==10:
        orig=np.load(out/f'2203_10_5600_{omit}.npz')['after']
        assert np.array_equal(trace,orig)
    row=[ms,training,omit,steps*ms,int(s.flame.any()),len(events),' '.join(map(str,events))]
    print(*row[:6],flush=True)
    w.writerow(row)


if __name__=='__main__':
    with open('rhythm_tail.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('ms trained omitted observed_ms active returns centre_onsets_ms'.split())
        for args in [(10,1,0,600),(10,1,15,120),(10,0,0,120),(5,1,0,120),(5,1,15,120)]:
            tail(w,*args)
            f.flush()
