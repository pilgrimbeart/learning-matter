from phase_memory import *
remote=np.maximum(abs(X-20),abs(Y-20))>6

def follow(t,base,reset,tap,film=None):
    s=copy.deepcopy(base)
    if reset:s.q[20,20]=.30
    if tap:s.strike(centre)
    on=s.flame>s.q-.02
    times=[]
    fields=[]
    for i in range(t+1,2001):
        advance(s)
        new=s.flame>s.q-.02
        if new[20,30] and not on[20,30]:times.append(i)
        on=new
        if i in (850,1400,2000):fields.append(s.q.copy())
        if film is not None and i%10==0:film.append((new,s.q.copy()))
    return fields,times

if __name__=='__main__':
    with open('phase_write.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed tap end offsite remote max_remote kept reset'.split())
        for seed in range(2701,2713):
            t,s=branch(seed)
            for tap in [0,1]:
                (a,u),(b,v)=[follow(t,s,r,tap) for r in (0,1)]
                for end,h,k in zip([850,1400,2000],a,b):
                    d=abs(h-k)
                    w.writerow([seed,tap,end,((d>=.001)&~centre).sum(),((d>=.001)&remote).sum(),d[remote].max(),*[' '.join(str(i) for i in times if i<=end) for times in [u,v]]])
            f.flush()
