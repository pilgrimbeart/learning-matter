"""Small changes in the hand, same material."""
from finger import point, out, Sheet, X, Y, np, advance
import csv


def run(name,seed,dt):
    rng = np.random.default_rng(seed+800)
    s = Sheet(seed=seed,dt=dt)
    rows,frames,pos = [],[],[]
    for j in range(400):
        t = j/10
        x,y = point('quick',t)
        if name=='interleaved':
            x,y = point('quick',t*4/4.05)
        if name=='wobble':
            x,y = np.array([x,y])+rng.integers(-1,2,size=2)
        if name=='breathing':
            a = 2*np.pi*t/4
            r = 23+12*np.sin(a/4)
            x,y = round(40+r*np.sin(a)),round(40-r*np.cos(a))
        if j<360:
            s.strike((X==x)&(Y==y))
        peak = 0
        for _ in range(round(.1/dt)):
            advance(s)
            peak = max(peak,int((s.flame>s.q-.02).sum()))
        rows.append((name,seed,dt,t,x if j<360 else '',y if j<360 else '',peak))
        if seed==41:
            frames.append(np.stack((s.flame*450,s.energy*255)).clip(0,255).astype('uint8'))
            pos.append((x,y) if j<360 else (-1,-1))
    if frames:
        np.savez(out/name,frames=frames,pos=pos)
    print(name,seed,[max(r[-1] for r in rows[i:i+40]) for i in range(0,400,40)],flush=True)
    return rows


if __name__=='__main__':
    with open('wobble.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('path seed dt time x y peak_emitters'.split())
        for seed,dt in [(41,.005),(53,.005),(67,.0025)]:
            for name in ['interleaved','wobble','breathing']:
                w.writerows(run(name,seed,dt))
