from reversal import *
methods=rules+['early','adaptive']
tests=[(s,10,s%2) for s in range(3102,3106)]+[(s,5,s%2) for s in (3102,3103)]
def maps(seed,ms,first,rule,gap=15):
    return np.load(out/f'{seed}_{ms}_{first}_{rule}_{gap}.npy')
if __name__=='__main__':
    series('reversal_confirm',[(*t,r) for t in tests for r in methods])
