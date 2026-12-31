from selective_reads import *
def live(t,w):
    seed,ms,first=t
    before=load(t,'gentle','pair')[0]
    for axis in (first,1-first):
        s=Sheet(41,seed,ms/1000)
        s.q[:]=before
        hist=[before]
        for j in range(1,13):
            time=wave(s,'gentle',axis,'read',j,seed*1000+12+j,read_axis=axis)
            hist.append(s.q.copy())
            lag=''
            if j in [1,4,12]:
                u,b=compare(s.q,first,seed*1000+501,ms)
                lag=b-u
            w.writerow([*t,axis,j,time,stats(s.q,first)[0]/stats(before,first)[0],lag])
        np.save(out/f'live_{seed}_{ms}_{axis}',hist)
if __name__=='__main__':
    with open('selective_live.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first axis n arrival retention old_lead_ms'.split())
        for t in fresh:
            live(t,w)
            f.flush()
