from signal_movies import save,field,label,Image,ImageDraw,out,np,csv


def movie():
    sizes=(61,101)
    history=['separate','south','together','north']
    rows=[r for r in csv.DictReader(open('sizes.csv')) if r['seed']=='953']
    data={(n,m,h):np.load(out/f'size{n}_{m}_{h}.npz')['frames']
          for n in sizes for m in ['fixed','scaled'] for h in history}
    frames=[]
    times=[]
    npx=151
    for i in range(1,241,2):
        t=(i+1)/10
        im=Image.new('RGB',(664,806),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,332,18,f'Flame on two sheet sizes   /   Time since first input {t:.1f} s',16)
        for k,title in enumerate(['Separate','South first','Together','North first']):
            label(d,86+k*163,48,title)
        for j,(n,m) in enumerate([(61,'fixed'),(61,'scaled'),(101,'fixed'),(101,'scaled')]):
            y=92+178*j
            gap=float(next(r['gap'] for r in rows if int(r['size'])==n and r['mode']==m))
            label(d,332,y-15,f'{n} × {n}    /    {m.capitalize()} delay    /    Both right strikes at {gap:.2f} s')
            for k,h in enumerate(history):
                x=12+163*k
                a=data[n,m,h]
                field(im,x,y,a[i]/510 if i<len(a) else np.zeros((n,n)),npx)
                for f in (.35,.65):
                    u=x+npx-1
                    v=y+round(f*(npx-1))
                    d.line((u,v-4,u,v+4),width=3,fill='#ffd75e')
                    if gap<t<gap+.8:
                        d.ellipse((u-6,v-6,u+6,v+6),outline='#eb8031',width=3)
        label(d,332,792,'Same cell rule. Each sheet fills its panel. Yellow · test sites')
        frames.append(im.quantize(48))
        times.append(100 if 10<=t<16 else 65)
    times[-1]=800
    save('sizes',frames,times)


if __name__=='__main__':
    movie()
