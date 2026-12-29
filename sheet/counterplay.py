from replay_lab import np,perform,hub,log,row,csv,out
from replay_check import orders


def episode(word,seed,n,q,when):
    r=perform(hub,word,.6,seed+1000*n,q=q,when=when)
    assert not r[-1] and r[1]==word
    return r[0]


def probe(w,tag,q,seed,film):
    for offset in [0,1,2]:
        read=seed+80000+offset
        r=perform(hub,'A',.6,read,q=q,film=film and offset==0)
        row(w,tag,read,.005,'A',.6,r)


if __name__=='__main__':
    seed=817
    with open('counterplay.csv','w',newline='') as f:
        w=log(f)
        for k in 'BCD':
            for j in range(1,4):
                q=None
                for n in range(9):
                    q=episode('A'+k,seed,n,q,[0,j*.6])
                probe(w,k+str(j),q,seed,True)
                f.flush()
        for word in orders:
            for omit in (False,True):
                seq=word[int(omit):]
                q=None
                for n in range(9):
                    q=episode(seq,seed,n,q,[.6*i for i in range(4)][int(omit):])
                probe(w,seq,q,seed,True)
                f.flush()
