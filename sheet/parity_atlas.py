"""Show the observer's measurements, no feedback to the physics."""
from parity import tests
from parity_movies import *


def atlas():
    ref=fields(1409,'t')[:2]
    all_times=np.stack([fields(seed,'t') for seed,_ in tests[1:]])
    times=[]
    frames=[]
    for j in range(1,43):
        t=j*.1
        pic=frame(706,708)
        label(12,21,'First light after the central tap',19,anchor='lm')
        label(692,21,f'{t:.1f} s',16,anchor='rm')
        for k,g in enumerate(['Even','Odd','Even','Odd']):
            label(165+k*153,55,g+' lessons',14)
        for i,(seed,dt) in enumerate(tests[1:]):
            y=72+148*i
            label(47,y+46,str(seed),14)
            label(47,y+69,f'{1000*dt:g} ms',13)
            for k,tm in enumerate(all_times[i]):
                x=96+k*153
                lit=t>=tm
                diff=tm-ref.mean(axis=0)
                c=np.where((diff<0)[:,:,None],[255,182,79],[75,179,221])
                rgb=np.array([9,23,41])+lit[:,:,None]*(np.array([35,35,35])+c*np.clip(abs(diff[:,:,None])/.2,0,1))
                rgb[(tm<=t)&(tm>t-.1)]=[255,255,255]
                pic.paste(Image.fromarray(rgb.clip(0,255).astype('uint8')).resize((124,124),0),(x+7,y))
                if t>=4:
                    errs=np.mean(np.abs(ref-tm),axis=(1,2))
                    result=['Even','Odd'][np.argmin(errs)]
                    label(x+69,y+135,'Closest   '+result,12)
        label(353,674,'White = arriving    /    Gold = earlier    /    Blue = later',13)
        label(353,694,'Relative to the mean of two reference maps. Colour saturates at ±0.2 s.',12)
        frames.append(pic.quantize(96))
        times.append(100)
    times[-1]=2800
    frames[0].save('parity_atlas.gif',save_all=True,append_images=frames[1:],duration=times,loop=0)


def isolated():
    frames=[]
    times=[]
    for i in range(12):
        # Match the first two taps, exchange only the final two.
        w=sets[0][i]
        other=next(a for a in sets[1] if a[:2]==w[:2])
        movies=[np.load(out/f'single_{a}.npy') for a in (w,other)]
        if not i:
            totals=np.zeros((2,61,61))
        for j in range(2,61,4):
            pic=frame(610,346)
            label(14,19,f'Fresh sheets   /   Comparison {i+1} of 12',17,anchor='lm')
            label(596,19,f'{(j+1)/10:.1f} s',15,anchor='rm')
            for k,word in enumerate([w,other]):
                x=12+k*198
                label(x+94,54,['Even','Odd'][k]+'    '+' '.join(word),14)
                f=movies[k][min(j,len(movies[k])-1)]
                pic.paste(tile(f,188),(x,74))
                for z,l in enumerate(word):
                    mark(ImageDraw.Draw(pic),x,74,188,l,0<=j-z*6<4)
            label(502,54,'Difference of sums',14)
            if j==58:
                for k,word in enumerate([w,other]):
                    totals[k]+=np.load(out/f'change_{word}.npy')
            v=totals[0]-totals[1]
            rgb=np.array([9,23,41])+np.where((v>0)[:,:,None],[255,180,65],[68,179,210])*np.clip(abs(v[:,:,None])/.03,0,1)
            pic.paste(Image.fromarray(rgb.clip(0,255).astype('uint8')).resize((188,188),0),(408,74))
            label(305,285,'Left and middle start fresh. The observer adds the marks after each lesson.',12)
            label(305,309,'Right panel    /    Gold = more change for even    /    Blue = more for odd',12)
            label(305,330,'Only the final sum has balanced pair timings.',12)
            frames.append(pic.quantize(88))
            times.append(310 if j==58 else 60)
    save('parity_single',frames,times)


if __name__=='__main__':
    atlas()
    isolated()
