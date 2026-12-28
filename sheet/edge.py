from turning import Sheet, np, out, ProcessPoolExecutor
import csv


def trial(job):
    seed,dt,closed=job
    s=Sheet(81,seed,dt)
    y,x=np.indices((81,81))
    wall=(abs(y-40)<=4)&((x<56)|closed)
    first=np.full(x.shape,np.inf)
    first[s.strike((x==0)&(y<36))]=0
    frames=[]
    for i in range(round(14/dt)):
        s.energy[wall]=0
        fired,_=s.step()
        assert not fired[wall].any()
        first[fired&np.isinf(first)]=(i+1)*dt
        if seed==11 and (i+1)%round(.1/dt)==0:
            frames.append(s.flame.astype('float32'))
    if seed==11:
        np.save(out/f'wall{closed}.npy',frames)
    if closed:
        assert not np.isfinite(first[45:]).any()
        return [seed,dt,closed,0]
    assert np.isfinite(first[~wall]).all()
    np.save(out/f"edge{seed}.npy",first)
    row=[seed,dt,closed,np.isfinite(first[45:]).sum()]
    for cx,cy in [(27,25),(56,40),(22,45)]:
        area=(abs(x-cx)<=3)&(abs(y-cy)<=3)&~wall
        dx,dy,_=np.linalg.lstsq(np.c_[x[area]-cx,y[area]-cy,np.ones(area.sum())],first[area],rcond=None)[0]
        row.append(np.degrees(np.arctan2(dy,dx)))
    return row


if __name__=='__main__':
    with ProcessPoolExecutor(5) as pool, open('edge.csv','w') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['seed','dt','closed','lower_hits','before','tip','return'])
        for row in pool.map(trial,[(s,d,c) for s,d in [(11,.005),(73,.005),(97,.0025)] for c in (True,False)]):
            print(row)
            w.writerow(row)
