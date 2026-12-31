from selective import *
fresh=[(s,10,s%2) for s in range(3202,3206)]+[(s,5,s%2) for s in (3202,3203)]
main=[('pair',0,12),('alternating',0,24),('single',0,12),('pair',100,12)]
controls=[t for t in fresh if t[0]<3204]
if __name__=='__main__':
    series('selective_confirm',[(t,'gentle',main) for t in fresh])
    series('selective_controls',[(t,r,[('pair',0,12),('alternating',0,12)]) for t in controls for r in ['discount','gate']])
