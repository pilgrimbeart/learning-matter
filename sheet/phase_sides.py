from phase_path import *
def masks(t,s):
    a,b=[path(t,s,r) for r in (0,1)]
    block=(a[0]>0)&(a[0]<=570)&((b[0]==0)|(b[0]>570))&((a[1]==0)|(a[1]>570))&~centre
    return {'toward':block&(X>20),'away':block&(X<=20),'dark':block&(a[1]==0)}

if __name__=='__main__':
    with open('phase_sides.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed mask sites far_emit'.split())
        for seed in range(2701,2713):
            t,s=branch(seed)
            for name,m in masks(t,s).items():
                w.writerow([seed,name,m.sum(),path(t,s,0,m)[1][20,30]])
            f.flush()
