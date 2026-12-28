"""Rotate the right-angle encounter onto the lattice axes."""
import numpy as np
from angles import run, X, Y, BOX

idx = np.arange(29,52)
for seed,dt in [(11,.005),(23,.005),(47,.0025)]:
    controls = []
    speeds = []
    for p in (X,Y):
        t, _, light, _ = run(p==-28,seed,dt,False)
        controls.append(light[idx,idx])
        speeds.append(1/np.polyfit(p[BOX].ravel(),t[BOX].ravel(),1)[0])
    t,hits,light,_ = run((X==-28)|(Y==-28),seed,dt,False)
    print(seed,dt,np.mean(speeds),1/np.polyfit(idx*np.sqrt(2),t[idx,idx],1)[0],
          np.median(light[idx,idx]/np.maximum(*controls)),hits[BOX].max())
