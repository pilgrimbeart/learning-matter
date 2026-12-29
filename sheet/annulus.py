"""Diagnostic copies, not a feature of the material."""
from replay_lab import np,out,perform,hub,log,row,csv,X,Y
from replay_check import orders

if __name__=='__main__':
    radius=np.hypot(X-30,Y-30)
    band=(radius>=13)&(radius<=24)
    with open('annulus.csv','w',newline='') as f:
        w=log(f)
        for word in orders:
            q=np.load(out/f'{word}_held.npy')
            for tag,keep in [('keep',band),('remove',~band)]:
                s=perform(hub,'A',.6,1103,q=np.where(keep,q,.30),film=True)
                row(w,word+tag,1103,.005,'A',.6,s)
