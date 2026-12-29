"""Read down the line on independent copies of the final field."""
from seed import Sheet,sources,tests,wave,X,Y,out,csv,np


def read(w,f):
    for seed,ms in tests:
        for d in ['initial',*sources]:
            for h in ('together','apart'):
                file=out/f'{seed}_{ms}_{h}_{"along" if d=="initial" else d}.npz'
                q=np.load(file)['maps'][0 if d=='initial' else -1]
                for rep in range(8):
                    s=Sheet(41,seed+20000+rep,ms/1000)
                    s.q[:]=q
                    t=wave(s,(X==20)&(Y==3),(37,20))
                    assert t is not None
                    w.writerow([seed,ms,d,h,rep,round(t*1000)])
            f.flush()


if __name__=='__main__':
    with open('seed_read.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('seed ms prior history rep arrival_ms'.split())
        read(writer,f)
