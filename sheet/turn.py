"""One point perturbations of the exact 2203 trajectory."""
from train_beats import prepare,centre,advance,np,csv,copy,X,Y,Path
from scipy.ndimage import gaussian_filter
import pickle
out=Path('results/turn')
out.mkdir(exist_ok=True,parents=True)


def tips(s,sigma=1.2):
    # Winding around a point inside the fuel/flame excursion.
    e=gaussian_filter(s.energy,sigma)
    f=gaussian_filter(s.flame,sigma)
    p=np.arctan2(f-.14,e-.48)
    dx=np.diff(p,axis=1)
    dy=np.diff(p,axis=0)
    wrap=lambda a:(a+np.pi)%(2*np.pi)-np.pi
    w=(wrap(dx[:-1])+wrap(dy[:,1:])-wrap(dx[1:])-wrap(dy[:,:-1]))
    return [(int(x),int(y),int(np.sign(w[y,x]))) for y,x in np.argwhere(abs(w)>4)]


def save(s,name):
    with open(out/(name+'.pkl'),'wb') as f:
        pickle.dump(s,f)


def load(name):
    with open(out/(name+'.pkl'),'rb') as f:
        return pickle.load(f)


def reproduce():
    s=prepare(2203,10,'pair',10)
    for _ in range(30):
        s.strike(centre)
        for i in range(560):
            advance(s)
    ref=np.load('results/beats/2203_10_5600_0.npz')['after']
    for i in range(1,7201):
        advance(s)
        if i%10==0:
            assert np.array_equal(ref[i//10-1],s.flame>s.q-.02)
        if i in (5400,6000):
            save(s,str(i))
        if i>=6000 and i%50==0:
            print(i,tips(s),flush=True)


if __name__=='__main__':
    reproduce()
