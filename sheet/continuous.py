from lens import np, X, Y, Sheet, episode
from turning import out, ProcessPoolExecutor
import csv


def run(job):
    seed,dt,swap=job
    s=Sheet(seed=seed,dt=dt)
    mask=np.zeros_like(X,dtype=bool)
    for j,cx in enumerate((20,60)):
        if j==swap:
            mask |= (abs(X-cx)==10)&(Y==40)
        else:
            mask |= (X==cx)&(abs(Y-40)==10)
    if swap>=0:
        for _ in range(4):
            episode(s,-1,source=mask,with_b=False)
    rows=[]
    learned=s.q.copy()
    inside=np.minimum(np.hypot(X-20,Y-40),np.hypot(X-60,Y-40))<=10
    for region,y0 in [(r,y) for r in (["all","inside","outside"] if swap>=0 else ["all"]) for y in (40,0)]:
        s.q[:]=learned
        if region!="all":
            s.q[inside if region=="outside" else ~inside]=.30
        p=Sheet(seed=seed+90000+y0,dt=dt)
        p.q[:]=s.q
        first=np.full(X.shape,np.inf)
        first[p.strike((X==40)&(Y==y0))]=0
        frames=[]
        repeat=0
        for i in range(round(12/dt)):
            fired,_=p.step()
            repeat+=(fired & np.isfinite(first)).sum()
            first[fired&np.isinf(first)]=(i+1)*dt
            if seed==11 and (i+1)%round(.1/dt)==0 and i<round(6/dt):
                frames.append(p.flame.astype('float32'))
            if not p.flame.any():
                break
        assert np.isfinite(first).all() and not p.flame.any()
        times=[first[39:42,c-1:c+2].mean() for c in (20,60)]
        rows.append([seed,dt,swap,region,y0,*times,times[1]-times[0],repeat])
        if seed==11 and region=="all":
            np.savez(out/f'pair{swap}_{y0}.npz',q=s.q,first=first,frames=frames,mask=mask)
    return rows


if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool, open('continuous.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['seed','dt','swap','region','source_y','left','right','lead','repeat'])
        for rows in pool.map(run,[(s,d,k) for s,d in [(11,.005),(73,.005),(97,.0025)] for k in (0,1,-1)]):
            w.writerows(rows)
            print(rows[0][:3],flush=True)
