from selective_reads import *
def cuts(t,w):
    seed,ms,first=t
    a=load(t,'gentle','pair')[12]
    b=load(t,'gentle','alternating')[12]
    line=abs((X if first else Y)-20)<=1
    for kind,body,donor in [('pair',a,b),('alternating',b,a)]:
        q=np.where(line,donor,body)
        probe(w,t,'gentle',kind,0,12,q,'exchange',1)
        s=Sheet(41,seed,ms/1000)
        q=branch(s,'gentle',t,kind)[12]
        probe(w,t,'gentle',kind,0,12,q,'blank_start',1)
if __name__=='__main__':
    with open('selective_cuts.csv','w',newline='') as f:
        w=write_header(f)
        for t in fresh:
            cuts(t,w)
            f.flush()
