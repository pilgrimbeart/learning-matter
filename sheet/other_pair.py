"""Which pair is responsible for a faster trip along a diagonal?"""
from pairs import Sheet,np,out,pulse,tests,csv,sites

if __name__=='__main__':
    with open('other_pair.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','dt','history','probe',*sites])
        for seed,dt in tests:
            for name in ['blank','AD','BC','diagonals']:
                if name in ['AD','BC']:
                    others = 'BC' if name=='AD' else 'AD'
                    q = np.full((81,81),.30)
                    for j,letters in enumerate([name,*others]*2):
                        s=Sheet(seed=seed+1000*j,dt=dt)
                        s.q[:]=q
                        _,frames=pulse(s,letters,seed==101)
                        if seed==101:
                            np.save(out/f'{name}_{j}.npy',frames)
                        q=s.q.copy()
                    np.save(out/f'{name}_{seed}_q.npy',q)
                else:
                    q=np.load(out/f'{name}_{seed}_q.npy')
                for probe in ['A','B']:
                    s=Sheet(seed=seed+90000,dt=dt)
                    s.q[:]=q
                    times,frames=pulse(s,probe,seed==101)
                    writer.writerow([seed,dt,name,probe,*times])
                    if seed==101:
                        np.save(out/f'{name}_new_{probe}.npy',frames)
                f.flush()
