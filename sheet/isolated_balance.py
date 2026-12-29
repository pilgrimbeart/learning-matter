"""One performance on a virgin sheet. Sum differences only outside the model."""
from balance import sets,perform,hub,np,csv,out,tests

if __name__=='__main__':
    with open('isolated_balance.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['mode','seed','dt','different_cells','largest_difference'])
        for seed,dt in tests:
            for mode in ('hub','outer'):
                total=[]
                for name,group in zip('XY',sets):
                    change=[]
                    for word in group:
                        j=int(mode=='outer')
                        q,hits,_,a,_,active=perform(hub,word[j:],.6,seed,dt,film=seed==1201,when=[0,.6,1.2,1.8][j:])
                        assert not active and hits==word[j:]
                        change.append(.30-q)
                        if seed==1201:
                            np.save(out/f'{mode}_{word}.npy',a)
                    total.append(np.sum(change,axis=0))
                delta=total[0]-total[1]
                np.save(out/f'{mode}_{seed}_residual.npy',delta)
                w.writerow([mode,seed,dt,int((abs(delta)>1e-12).sum()),abs(delta).max()])
                f.flush()
