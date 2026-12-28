import numpy as np
from compass import axes,angles,trials,extra

order = axes+extra


def curves():
    data = np.genfromtxt('compass.csv',delimiter=',',names=True)
    data = np.concatenate([data,np.genfromtxt("intermediate.csv",delimiter=",",names=True)])
    for seed,dt in trials:
        part = data[data['seed']==seed]
        if len(part)!=144:
            continue
        assert np.array_equal(part['probe'], np.tile(angles,9))
        assert np.array_equal(part['axis'], np.repeat([-1]+order,16))
        yield part['possible'].reshape(9,16)


def report(values):
    for a,v in zip(order,values[1:]):
        z = np.sum((v-values[0])*np.exp(2j*np.radians(angles)))
        rotated = np.roll(v,-int(round(a/22.5)))
        print(a, round(np.angle(z,deg=True)/2%180,1),
              'along/cross',round(rotated[::8].mean()/rotated[4::8].mean(),2),
              'peak', angles[v.argmax()], np.round(rotated[:8]*1e6).astype(int))


if __name__ == '__main__':
    runs = list(curves())
    for r in runs:
        report(r)
    print('mean')
    report(np.mean(runs,axis=0))
