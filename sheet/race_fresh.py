"""Independent training and probe noise, with just two 3 by 3 contacts."""
from race import np, Sheet, csv, train, point, race, ProcessPoolExecutor

pairs=[(211,.005,0),(223,.005,45),(241,.0025,0),(257,.0025,45)]


def source(job):
    seed,dt,axis=job
    q=train(*job)
    result=[]
    for a in range(axis%90,360,90):
        s=Sheet(seed=seed+70000+a,dt=dt)
        s.q[:]=q
        s.strike(point(a))
        events=[]
        for i in range(round(4/dt)):
            low=s.flame<.30
            _,light=s.step()
            rise=(low & (s.flame>=.30))[39:42,39:42]
            if rise.any():
                for y,x in zip(*np.where(rise)):
                    events.append((i,y-1,x-1,light[y+39,x+39]))
            if len(events)==9:
                break
        assert len(events)==9
        result.append(events)
    return result


if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool, open('race_fresh.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','dt','left_axis','probe','left_hits','right_hits','shift','lead'])
        tapes=list(pool.map(source,[(s+j,d,t+90*j) for s,d,t in pairs for j in (0,1)]))
        for k,(seed,dt,t) in enumerate(pairs):
            for a,l,r in zip(range(t,360,90),*tapes[2*k:2*k+2]):
                shift,lead,_=race(l,r,dt,seed+80000+a)
                writer.writerow([seed,dt,t,a,sum(v>4.5 for *_,v in l),sum(v>4.5 for *_,v in r),shift,lead])
