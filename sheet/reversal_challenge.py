from reversal_read import *

def challenge(w,t):
    seed,ms,first=t
    for rule in ['adaptive','passive']:
        q=maps(*t,rule)[12]
        for tag in ['before','silence','same','opposite','single_same','single_other']:
            if rule=='passive' and tag not in ['before','silence']:continue
            s=Sheet(41,seed,ms/1000)
            s.q[:]=q
            if tag=='silence':
                if rule=='passive':s.q[:]=.30-(.30-s.q)*exp(-480*decay)
            elif tag!='before':
                axis=first^int(tag in ['opposite','single_other'])
                stim=fronts[axis] if not tag.startswith('single') else (left if axis==0 else left.T)
                for i in range(4):wave(s,rule,stim,seed*1000+13+i)
            a,b=compare(s.q,first,seed*1000+501,ms)
            w.writerow([*t,rule,tag,*stats(s.q,first),a,b,b-a])
            np.save(out/f'challenge_{seed}_{ms}_{rule}_{tag}',s.q)

def long():
    t=tests[0]
    seed,ms,first=t
    s=Sheet(41,seed,ms/1000)
    history=list(maps(*t,'adaptive'))
    s.q[:]=history[-1]
    for i in range(36,120):
        wave(s,'adaptive',first^((i//12)%2),seed*1000+i+1)
        history.append(s.q.copy())
    np.save(out/'alternating',history)
    with open('reversal_long.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('lesson axis initial other background floor near_floor mean advantage_ms'.split())
        for i,q in enumerate(history[1:],1):
            axis=first^(((i-1)//12)%2)
            lag=''
            if i%12==0:
                a,b=compare(q,axis,seed*1000+501,ms)
                lag=b-a
            w.writerow([i,axis,*stats(q,first),lag])
if __name__=='__main__':
    with open('reversal_challenge.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first rule case initial other background floor near_floor mean initial_ms other_ms advantage_ms'.split())
        for t in tests:
            challenge(w,t)
            f.flush()
    long()
