from replay_lab import log,row,perform,lesson,hub,csv
from itertools import permutations

if __name__=='__main__':
    with open('ranks.csv','w',newline='') as f:
        w=log(f)
        for seed,dt in [(223,.005),(229,.005),(233,.0025)]:
            row(w,'blank',seed,dt,'A',.6,perform(hub,'A',.6,seed+9000,dt))
            for p in permutations('BCD'):
                word='A'+''.join(p)
                lesson(w,hub,word,.6,seed,dt,'A',word)
                f.flush()
