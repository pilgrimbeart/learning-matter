"""Keep a slot fixed. Change which slot, preserving equal exposures."""
from counterplay import episode, orders, log, probe, np, csv, out

if __name__=='__main__':
    seed=839
    with open('fixed_slot.csv','w',newline='') as f:
        w=log(f)
        for word in orders:
            q=None
            for n in range(9):
                q=episode(word,seed,n,q,[0,.6,1.2,1.8])
            probe(w,word,q,seed,False)
            for slot in (1,2,3):
                x,y=[i for i in [1,2,3] if i!=slot]
                new=list(word)
                new[x],new[y]=new[y],new[x]
                field=q.copy()
                for n in range(9,18):
                    field=episode(''.join(new),seed,n,field,[0,.6,1.2,1.8])
                probe(w,word+str(slot),field,seed,word in ['ABCD','ADCB'])
                f.flush()
