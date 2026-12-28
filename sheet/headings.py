from turning import np,out
for seed in (11,73,97):
    t=np.load(out/f'edge{seed}.npy')
    y,x=np.indices(t.shape)
    for cx,ys in [(56,range(40,52,2)),(22,range(45,76,5))]:
        angles=[]
        for cy in ys:
            area=(abs(x-cx)<=3)&(abs(y-cy)<=3)&np.isfinite(t)
            dx,dy,_=np.linalg.lstsq(np.c_[x[area]-cx,y[area]-cy,np.ones(area.sum())],t[area],rcond=None)[0]
            angles.append(round(np.degrees(np.arctan2(dy,dx))%360,1))
        print(seed,cx,np.array(angles))
