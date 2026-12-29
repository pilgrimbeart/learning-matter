"""One front per trial. Preserve only q across trials."""
from weather import X,Y,Sheet,advance,tests,np,csv,out

edge=np.minimum.reduce([X,Y,60-X,60-Y])
corners=(abs(X-30)==30)&(abs(Y-30)==30)


def probes(seed,dt,mode,w):
    s=Sheet(61,seed+31000,dt)
    if mode!='blank':
        s.q[:]=np.load(out/f'mixed_{seed}.npz')['snaps'][2]
    if mode=='shuffled':
        rng=np.random.default_rng(seed+40000)
        for k in range(31):
            s.q[edge==k]=rng.permutation(s.q[edge==k])
    maps=[s.q.copy()]
    film=[]
    for trial in range(1,41):
        s.energy.fill(1)
        s.flame.fill(0)
        s.strike((X==30)&(Y==30))
        t=np.zeros(4)
        for i in range(round(6/dt)):
            advance(s)
            t[(t==0)&(s.flame[corners]>s.q[corners]-.02)]=(i+1)*dt
            if seed==1601 and trial in (1,40) and (i+1)%round(.05/dt)==0:
                film.append(np.stack((450*s.flame,3000*(.30-s.q))).clip(0,255).astype('uint8'))
        assert not s.flame.any() and t.min()>0
        w.writerow([seed,mode,trial,maps[-1].mean(),s.q.mean(),(s.q==.22).sum(),
                    (s.q<maps[-1]).sum(),*np.round(t,4)])
        maps.append(s.q.copy())
    np.savez(out/f'probe_{mode}_{seed}.npz',maps=maps,frames=film)
    print(seed,mode,maps[0].mean(),s.q.mean(),(s.q==.22).sum(),flush=True)


if __name__=='__main__':
    with open('weather_probe.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed mode wave before after at_floor changed NW NE SW SE'.split())
        for seed,dt in tests:
            for mode in ('blank','intact','shuffled'):
                probes(seed,dt,mode,w)
