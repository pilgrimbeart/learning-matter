"""One moving fingertip. Open loop throughout."""
from chain import advance, Sheet, X, Y, np
from pathlib import Path
import sys

out = Path('results/finger')
out.mkdir(exist_ok=True)
paths = ['slow','quick','middle','line','eight']


def point(name,t):
    period = dict(slow=12,quick=4).get(name,8)
    a = 2*np.pi*t/period
    x = 40+23*np.sin(a)
    y = 40-23*np.cos(a)
    if name=='line':
        y = 40
    if name=='eight':
        y = 40-16*np.sin(2*a)
    return round(x),round(y)


def run(name,seed=41,dt=.005,live=True):
    s = Sheet(seed=seed,dt=dt)
    frames = []
    pos = []
    for i in range(round(72/dt)):
        if i%round(.1/dt)==0:
            x,y = point(name,i*dt) if i*dt<36 else (-1,-1)
            if x>=0:
                s.strike((X==x)&(Y==y))
        if live:
            advance(s)
        else:
            s.step()
        if (i+1)%round(.2/dt)==0:
            frames.append(np.rint(np.stack((s.flame*450,(.30-s.q)*3000)).clip(0,255)).astype('uint8'))
            pos.append((x,y))
        if i*dt>=36 and not s.flame.any():
            break
    np.savez(out/f'{name}_{seed}_{dt}_{int(live)}',frames=frames,pos=pos)
    print(name,seed,dt,live,flush=True)


if __name__=='__main__':
    for name in paths:
        run(name)
