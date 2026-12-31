"""Average absolute effect of the isolated seed, separated by step size."""
from offspring_movies import *
def wake():
    pics=[];delays=[]
    groups=[]
    for ms in [10,5]:
        data=[]
        for seed,step,gap in tests:
            if ms!=step or gap!=15:continue
            tag=f'{seed}_{ms}_{gap}'
            control=np.load(out/(tag+'.npz'))['maps'][:,2]
            pair=np.load(out/('iso'+tag+'.npy'))
            data.append(np.abs(control[:,None]-pair))
        groups.append(np.mean(data,axis=0))
    for n in range(33):
        p=frame(776,525)
        label(388,22,f'Where does the line change later writing?    /    Wave {n} of 32',18)
        label(388,50,'Average absolute difference in q from a sheet that began blank',14)
        for j,h in enumerate(['10 ms   /   6 histories','5 ms   /   2 histories','10 ms   /   noise alone']):
            x=27+j*258
            label(x+102,88,h,15)
            z=groups[j%2][n,int(j==2)]
            p.paste(tile(z/.006,2,k=5),(x,110))
            d=ImageDraw.Draw(p)
            for u in (12,29):
                for v in range(110,315,9):d.line((x+u*5,v,x+u*5,v+4),fill='#f59728',width=2)
            d.ellipse((x+36,146,x+48,158),outline='#f59728',width=2)
            if j<2:
                for u in (19,22):d.line((x+u*5,110,x+u*5,314),fill='#66cce9')
            label(x+102,337,'Mean |Δq| × 1,000',12)
            for i,mask in enumerate([X<12,X>28]):
                label(x+52+i*100,364,('Left' if not i else 'Right')+f'  {1000*z[mask].mean():.2f}',13)
        label(388,405,'Circle = repeated tap    /    Solid lines = the only starting mark, three columns wide',13)
        label(388,433,'Beyond the dashed lines, the starting mark cannot shine directly on any cell.',13)
        label(388,460,'White = 0.006 or more    /    Noise alone compares two blank starts with different draws.',13)
        label(388,492,'Every frame follows full recovery. Only q remains.',14)
        pics.append(p.quantize(48));delays.append(165 if n else 1100)
    save('offspring_wake',pics,delays)
if __name__=='__main__':wake()
