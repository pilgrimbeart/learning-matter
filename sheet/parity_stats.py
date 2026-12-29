"""Use discovery templates only. Keep the four independent batches separate."""
from parity import np,tests,out,csv

names=['even1','odd1','even2','odd2']


def fields(seed,key):
    return np.array([np.load(out/f'{k}_{seed}.npz')[key] for k in names])


def contrast(a):
    return (a[0]+a[2]-a[1]-a[3])/2


def dist(a,b):
    return np.mean(np.abs(a-b))


def sites():
    c=contrast(fields(1409,'t'))
    y,x=np.unravel_index(abs(c).argmax(),c.shape)
    return int(x),int(y)


def stats(key,writer=None):
    ref=fields(1409,key)
    x,y=sites()
    for seed,dt in tests:
        if not (out/f'odd2_{seed}.npz').exists():
            break
        a=fields(seed,key)
        between=np.mean([dist(u,v) for u in a[::2] for v in a[1::2]])
        within=(dist(a[0],a[2])+dist(a[1],a[3]))/2
        score=[]
        for i,u in enumerate(a):
            de=dist(u,ref[0])
            do=dist(u,ref[1])
            pred='even' if de<do else ('odd' if de>do else 'tie')
            score.append(pred[0])
            if writer:
                writer.writerow([key,seed,names[i],between,within,de,do,pred,u[y,x],u[x,60-y]])
        print(key,seed,round(between,6),round(within,6),''.join(score),np.round(a[:,y,x]-a[:,x,60-y],4))


if __name__=='__main__':
    print(sites())
    with open('parity_maps.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow('measure seed history across within to_even to_odd prediction site quarter_turn'.split())
        for key in ('t','q'):
            stats(key,writer)
