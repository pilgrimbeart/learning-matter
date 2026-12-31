from phase_patch import *
with open('phase_edge.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('seed r cut accepted emitting end active returns times'.split())
    for seed in [0,*range(2401,2409)]:
        s=load('6000')
        if seed:s.rng=np.random.default_rng(seed)
        for r,cut in [(-1,0),(5,0),(6,0),(6,1),(6,2)]:
            data,_=play(s,0,r,cut=cut)
            w.writerow([seed,r,cut,*data])
        f.flush()
