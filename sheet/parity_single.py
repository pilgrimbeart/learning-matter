"""One blank per performance, random streams matched within each block."""
from parity import np,sets,out,pos,perform,csv

if __name__=='__main__':
    with open('parity_single.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['seed','cells','largest','mean_absolute','total_even','total_odd'])
        for seed in [1501,1511]:
            totals=[]
            for g,words in enumerate(sets):
                changes=[]
                for word in words:
                    q,hits,_,a,_,on=perform(pos,word,.6,seed,film=seed==1501)
                    assert hits==word and not on
                    changes.append(.30-q)
                    if len(a):
                        np.save(out/f'change_{word}.npy',.30-q)
                        np.save(out/f'single_{word}.npy',a)
                totals.append(np.sum(changes,axis=0))
            diff=np.abs(totals[0]-totals[1])
            np.save(out/f'sums_{seed}.npy',totals)
            writer.writerow([seed,int((diff>1e-12).sum()),diff.max(),diff.mean(),*[a.sum() for a in totals]])
            f.flush()
