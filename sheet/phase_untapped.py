from phase_memory import *
with open('phase_untapped.csv','w',newline='') as f:
    w=csv.writer(f,lineterminator='\n')
    w.writerow('seed reset end active times'.split())
    for seed in range(2701,2713):
        t,base=branch(seed)
        for reset in [0,1]:
            s=copy.deepcopy(base)
            if reset:s.q[20,20]=.30
            hits=[]
            on=s.flame[20,30]>s.q[20,30]-.02
            frames=[]
            for i in range(t+1,6001):
                advance(s)
                new=s.flame>s.q-.02
                if new[20,30] and not on:hits.append(i)
                on=new[20,30]
                if seed==2701 and i%10==0:frames.append(new)
                if not s.flame.any():break
            w.writerow([seed,reset,i,int(s.flame.any()),' '.join(map(str,hits))])
            if frames:np.save(out/f'phase_no{reset}',frames)
            f.flush()
