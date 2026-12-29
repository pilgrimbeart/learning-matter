"""Synchronised films. Dashed lines are observer marks only."""
from passage import out,np
from replay_movies import frame,label,save,ImageDraw,tile


def show(name,caption,names,films,seconds,subtitle,banded=True):
    size=205 if len(names)>2 else 246
    pitch=size+12
    w=pitch*len(names)+12
    pics=[]
    delays=[]
    for i in range(round(20*seconds)):
        t=(i+1)*.05
        p=frame(w,size+128)
        label(w//2,20,caption+'    /    %.2f s'%t,16)
        label(w//2,46,subtitle,12)
        for j,(title,a) in enumerate(zip(names,films)):
            x=12+j*pitch
            label(x+size//2,72,title,14)
            z=a[i] if i<len(a) else np.zeros((41,41))
            p.paste(tile(np.stack([z,z*0]),size),(x,87))
            d=ImageDraw.Draw(p)
            if banded:
                for row in (15,26):
                    y=87+row*(size//41)
                    for dx in range(0,size-3,8):
                        d.line((x+dx,y,x+dx+3,y),fill='white')
            for row in (8,34):
                y=87+(row+.5)*(size//41)
                for xx in (x,x+size-5):
                    d.rectangle((xx,y-2,xx+4,y+2),fill='#61dcff')
        label(w//2,size+107,'Edge ticks = entry and exit rows    /    Brightness = flame',12)
        pics.append(p.quantize(80))
        delays.append(75 if seconds<9 else 50)
    save(name,pics,delays)


def sequential():
    a=[np.load(out/f"seq_{s}_{ms}_0_{h}_both.npz")["frames"]
       for s,ms,h in [(1931,10,"fresh"),(1931,10,"trained"),(1949,10,"trained")]]
    show("pass_sequence","After a 4.2 s wait",["1931, no training","1931, trained","1949, trained"],a,6.6,
         "Same training protocol, new seeds   /   State outside the band restored")


def main():
    sequential()
    a=np.load(out/'diff_1901_10_4200_3.npz')
    show('pass_switch','Same fuel, same incoming wave',['Fresh thresholds','After 32 horizontal waves'],
         [a['fresh'],a['trained']],6.7,'4.2 s recovery    /    Only thresholds inside the dashed band differ')
    show('pass_recovery','Test after horizontal collision',['4 s, band only','4.5 s, band only','4.5 s, whole sheet'],
         [np.load(out/f'r_{d}_{h}.npz')['frames'] for d,h in
          [(4000,'both'),(4500,'both'),(4500,'intact')]],6.5,
         'Outside the marked band the first two sheets are reset. The last is left intact.')
    show('pass_rest','Two taps, 5.6 s apart',['Fresh','Trained band'],
         [np.load(out/f'5600_{h}.npz')['frames'] for h in ('fresh','trained')],11,
         'Fully fuelled before the first tap    /    Dashed lines mark the band')


if __name__=='__main__':
    main()
