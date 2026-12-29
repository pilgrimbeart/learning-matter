"""Look more closely at the quiet laps."""
from finger import point, out, Sheet, X, Y, np, advance
import csv


def run(name,seed,dt,live,skip=None):
    s = Sheet(seed=seed,dt=dt)
    rows,frames = [],[]
    ring = np.abs(np.hypot(X-40,Y-40)-23)<.7
    for j in range(400):
        x,y = point('quick',j/10)
        if name=='wider' and j>=240:
            x,y = round(40+(x-40)*1.5),round(40+(y-40)*1.5)
        touch = j!=skip and j<360 and not (name=='rest' and 160<=j<240)
        fuel = s.energy[y,x]
        accepted = touch and s.strike((X==x)&(Y==y)).any()
        peak = 0
        for _ in range(round(.1/dt)):
            if live:
                advance(s)
            else:
                s.step()
            peak = max(peak,int((s.flame>s.q-.02).sum()))
        rows.append((name,seed,dt,live,j/10,int(touch),int(accepted),round(fuel,4),
                     round(s.energy[ring].mean(),4),peak))
        if live and (seed==41 or name=='continuous'):
            frames.append((np.stack((s.flame*450,s.energy*255))).clip(0,255).astype('uint8'))
    if frames:
        np.savez(out/f'{name}_{seed}_{dt}',frames=frames)
    print(name,seed,live,[max(r[-1] for r in rows[i:i+40]) for i in range(0,400,40)],flush=True)
    return rows


if __name__=='__main__':
    with open('laps.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('path seed dt learning time offered accepted fuel_before ring_after peak_emitters'.split())
        for seed,dt in [(41,.005),(53,.005),(67,.0025)]:
            for live in (1,0):
                for name in ['continuous','rest','wider']:
                    w.writerows(run(name,seed,dt,live))
