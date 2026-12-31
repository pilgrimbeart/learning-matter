"""Frozen, paired probe on fresh copies of the fully recovered sheets."""
from generations import *
header='seed ms waves generation draws collision_ms blank_ms saved_ms cells mean_saved_ms mean_abs_ms max_abs_ms'.split()

def probes(tag,maps,w,cache=True):
    seed,ms,n=tag
    for g,pair in enumerate(maps):
        for rep in range(3):
            draws=seed*1000+500+rep
            if cache and g<=1:
                older=np.load(previous/f'read{seed}_{ms}_15_20_{rep}.npz')
                a,b=[older[k] for k in (('B','blank') if g==0 else ('Ae','Ce'))]
            else:
                a,b=[read(q,draws,ms,20) for q in pair]
            d=b-a
            w.writerow([*tag,g,draws,a[37,20],b[37,20],d[37,20],(d!=0).sum(),d.mean(),abs(d).mean(),abs(d).max()])

if __name__=='__main__':
    with open('generations_read.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(header)
        for tag in cases:
            probes(tag,np.load(out/('%s_%s_%s.npz'%tag))['maps'],w)
            f.flush()
            print(tag,flush=True)
