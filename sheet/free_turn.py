"""Fresh checks at the tempo that left the sheet moving."""
from lighthouse import csv,log,swing

if __name__=='__main__':
    with open('free_turn.csv','w',newline='') as f:
        w=log(f)
        for seed,dt in [(401,.01),(419,.005)]:
            for word in ('ABCD','ADCB'):
                for live in ([True] if seed==401 else [False,True]):
                    swing(w,seed,dt,2.1,word,live,True)
                    f.flush()
