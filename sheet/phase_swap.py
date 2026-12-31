from phase_write import *

def exchange(seed,film=False):
    t,s=branch(seed)
    pair=[copy.deepcopy(s) for _ in range(2)]
    pair[1].q[20,20]=.30
    for a in pair:a.strike(centre)
    frames=[]
    for i in range(t+1,851):
        for a in pair:advance(a)
        if film and i%10==0:frames.append(view(pair))
    times=[]
    movies=[]
    for swap in [0,1]:
        a,b=copy.deepcopy(pair)
        if swap:a.q,b.q=b.q,a.q
        old=view([a,b])
        hits=[[],[]]
        images=frames.copy()
        for i in range(851,2001):
            advance(a)
            advance(b)
            new=view([a,b])
            for j in [0,1]:
                if new[j][20,30] and not old[j][20,30]:hits[j].append(i)
            old=new
            if film and i%10==0:images.append(new)
        times.append(hits)
        movies.append(images)
    return t,times,movies

def view(pair):
    a,b=pair
    return a.flame>a.q-.02,b.flame>b.q-.02,abs(a.q-b.q)>=.001

if __name__=='__main__':
    with open('phase_swap.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed swap kept2 kept3 reset2 reset3'.split())
        for seed in range(2701,2713):
            t,times,_=exchange(seed)
            for k,(a,b) in enumerate(times):
                assert len(a)==len(b)==2
                w.writerow([seed,k,*a,*b])
            f.flush()
