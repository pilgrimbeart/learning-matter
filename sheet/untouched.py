"""Neither end of the read path is externally tapped during training."""
from pairs import Sheet,np,out,pulse,tests,csv,sites

if __name__=='__main__':
    with open('untouched.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','dt','history','probe',*sites])
        for seed,dt in tests:
            for label,seq in [('apart',['B','C']*2),('together',['BC']*2)]:
                q = np.full((81,81),.30)
                for j,letters in enumerate(seq):
                    s=Sheet(seed=seed+1000*j,dt=dt)
                    s.q[:]=q
                    _,frames=pulse(s,letters,seed==101)
                    if seed==101:
                        np.save(out/f'{label}_{j}.npy',frames)
                    q=s.q.copy()
                    if label=='together' or j==3:
                        name='once' if len(seq)==2 and j==0 else label
                        s=Sheet(seed=seed+90000,dt=dt)
                        s.q[:]=q
                        times,frames=pulse(s,'A',seed==101)
                        writer.writerow([seed,dt,name,'A',*times])
                        if seed==101:
                            np.save(out/f'{name}_new_A.npy',frames)
                        f.flush()
