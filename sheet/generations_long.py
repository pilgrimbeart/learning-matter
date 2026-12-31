"""Additional long-block controls. Append only after generating the main files."""
from generations_fixed import *
from generations import experiment as run_main

extra=[(2803,10,32),(2804,10,32),(2801,5,32)]
extra_fixed=[(2901,10,32)]

def append(prefix,tags):
    for suffix in ('','_read'):
        path=Path('generations'+prefix+suffix+'.csv')
        with path.open() as f:lines=list(csv.reader(f))
        with path.open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(lines[0])
            w.writerows(row for row in lines[1:] if tuple(map(int,row[:3])) not in tags)
    with open('generations'+prefix+'.csv','a',newline='') as f,open('generations'+prefix+'_read.csv','a',newline='') as h:
        w=csv.writer(f,lineterminator='\n')
        r=csv.writer(h,lineterminator='\n')
        for tag in tags:
            if prefix:experiment_fixed(tag,w,r)
            else:
                run_main(tag,w)
                probes(tag,np.load(out/('%s_%s_%s.npz'%tag))['maps'],r)
            f.flush()
            h.flush()
            print(tag,flush=True)
if __name__=='__main__':
    append('',extra)
    append('_fixed',extra_fixed)
