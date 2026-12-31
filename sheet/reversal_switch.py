from reversal_read import *
if __name__=='__main__':
    with open('reversal_switch.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('seed ms first lesson n new_axis initial_ms other_ms new_advantage_ms'.split())
        for seed,ms,first in tests:
            m=maps(seed,ms,first,'adaptive')
            for n in [12,24]:
                for j in range(7):
                    a,b=compare(m[n+j],first,seed*1000+501,ms)
                    w.writerow([seed,ms,first,n+j,j,first^int(n==12),a,b,(a-b) if n==12 else (b-a)])
                f.flush()
