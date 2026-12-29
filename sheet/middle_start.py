"""Start in the middle on previously trained copies."""
from replay_lab import np,hub,perform,out,csv,row,log
from replay_check import orders

if __name__=='__main__':
    with open('middle_start.csv','w',newline='') as f:
        w=log(f)
        for word in ['blank']+orders:
            q=None if word=='blank' else np.load(out/f'{word}_held.npy')
            for seed in [1103,1109,1117,1123]:
                r=perform(hub,'C',.6,seed,q=q,film=seed==1103)
                row(w,word+'C',seed,.005,'C',.6,r)
