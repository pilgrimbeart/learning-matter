"""One-way contact replay. Left and right contacts drive the same sheet."""
from relay import Sheet, np, out, jobs, csv, ProcessPoolExecutor, point, train
from relay_stats import label


def race(left,right,dt,seed,film=False):
    r=Sheet(size=61,seed=seed,dt=dt)
    events={}
    for x0,tape in [(15,left),(45,right)]:
        for i,y,x,value in tape:
            if max(abs(x),abs(y))<=1 and value>4.5:
                events.setdefault(int(i),[]).append((30+int(y),x0+int(x)))
    if not events:
        return None,None,[]
    first=np.full(61,np.inf)
    frames=[]
    for i in range(round(4.8/dt)):
        if i in events:
            mask=np.zeros_like(r.q,dtype=bool)
            mask[tuple(zip(*events[i]))]=True
            hit=r.strike(mask)
            first[hit[30]]=np.minimum(first[hit[30]],i*dt)
        if i>=min(events):
            fired,_=r.step()
            first[fired[30]]=np.minimum(first[fired[30]],(i+1)*dt)
        if film and (i+1)%round(.08/dt)==0:
            frames.append(r.flame.astype('float32'))
    if not np.isfinite(first[15:46]).all():
        return None,None,frames
    segment=first[15:46]
    return np.mean(np.where(segment==segment.max())[0])-15,first[31]-first[29],frames


def test(job):
    seed,dt,axis=job
    other=axis+90
    rows=[]
    for a in range(axis,360,90):
        l,r=[np.load(out/f'{seed}_{t}_{a}.npy') for t in (axis,other)]
        for mode,one,two in [('paired',l,r),('swap',r,l),('same',l,l)]:
            film=seed==11 and a in (90,180)
            shift,lead,frames=race(one,two,dt,seed+60000+a,film)
            if film:
                np.save(out/f'race{a}_{mode}.npy',frames)
            rows.append([seed,dt,axis,a,mode,shift,lead])
    return rows


if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool, open('race.csv','w') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','dt','left_axis','probe','mode','shift','lead'])
        for rows in pool.map(test,[j for j in jobs if j[2] in (0,45)]):
            writer.writerows(rows)
