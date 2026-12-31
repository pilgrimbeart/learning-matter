"""Stop the drive early or skip one tap. Observe without input."""
from turn_scan import *
from train_beats import prepare,centre


def history(w):
    s=prepare(2203,10,'pair',10)
    for k in range(1,31):
        if k==15:
            alt=copy.deepcopy(s)
        for omit,state in [(0,s)]+([(15,alt)] if k>=15 else []):
            if k!=omit:
                state.strike(centre)
            for _ in range(560):
                advance(state)
            if k in (14,18,22,26,30):
                a=play(copy.deepcopy(state),None,4500)
                w.writerow([k,omit,*stats(a)])
                np.save(out/f'history_{k}_{omit}',a[4])
                print(k,omit,*stats(a),flush=True)


if __name__=='__main__':
    with open('turn_history.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('beats omitted accepted elapsed active returns times plus minus multiple'.split())
        history(w)
