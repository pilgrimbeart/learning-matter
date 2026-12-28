from turning import np,out
from render import panel, INK, FONTS, Image, ImageDraw


def label(d,x,y,s,size=16):
    d.text((x,y),s,font=FONTS[size],anchor='mm',fill=INK)


def canvas(title,n,h=348):
    im=Image.new('RGB',(n*255+12,h),'#f4f7f9')
    d=ImageDraw.Draw(im)
    label(d,im.width//2,20,title,20)
    return im,d


def save(frames,path,delay):
    frames=[im.quantize(64) for im in frames]
    frames[0].save(path,save_all=True,append_images=frames[1:],duration=delay,loop=0)


def edge():
    data=[np.load(out/f'wall{closed}.npy') for closed in [True,False]]
    frames=[]
    for i in range(130):
        im,d=canvas(f'Flame   /   Eastward launch   /   {(i+1)/10:.1f} s',2)
        for k,title in enumerate(['Closed divider','Open end']):
            x=12+255*k
            label(d,x+121,51,title)
            im.paste(panel(data[k][i]),(x,69))
            d.rectangle((x,177,x+(242 if not k else 167),203),fill='#8495a5')
        label(d,261,330,'Grey · fuel held at zero     /     One strike at left',14)
        frames.append(im)
    save(frames,'edge.gif',[60]*129+[600])


def spin():
    data=[np.load(out/f'spiral{delay}_23.npy') for delay in (9,-9,11)]
    frames=[]
    for i in range(200):
        im,d=canvas(f'Flame   /   One conditioning front, one extra strike   /   {(i+1)/5:.1f} s',3)
        for k,title in enumerate(['Upper left at 9 s','Lower left at 9 s','Upper left at 11 s']):
            x=12+255*k
            label(d,x+121,51,title)
            a=data[k]
            im.paste(panel(a[i]/510 if i<len(a) else np.zeros((121,121))),(x,69))
            if 0<=i-(55 if k==2 else 45)<4:
                y=191 if k==1 else 69
                d.rectangle((x,y,x+119,y+119),outline='white',width=2)
        label(d,387,330,'White box · brief second strike      /      Uniform sheet, no obstacles or further drive',14)
        frames.append(im)
    save(frames,'spiral.gif',[55]*199+[400])


def pair():
    data=[[dict(np.load(out/f'pair{k}_{y}.npz')) for y in (40,0)] for k in (0,-1)]
    frames=[]
    for i in range(60):
        im,d=canvas(f'One continuous sheet   /   Independent probes   /   {(i+1)/10:.1f} s',3,625)
        for col,title in enumerate(['Stored change in q','Centre probe · flame','North probe · flame']):
            x=12+255*col
            label(d,x+121,51,title)
            for k,name in enumerate(['Trained','Reset']):
                y=67+278*k
                a=data[k][max(0,col-1)]
                im.paste(panel((.30-a['q'])*.45/.08 if not col else a['frames'][i]),(x,y))
                if not col:
                    for yy,xx in zip(*np.where(data[0][0]['mask'])):
                        u,v=x+1+3*xx,y+1+3*yy
                        d.ellipse((u-5,v-5,u+5,v+5),outline='white')
                    caption=name+' · training sites circled'
                else:
                    caption=[]
                    for cx in (20,60):
                        u,v=x+3*cx+1,y+121
                        d.rectangle((u-5,v-5,u+5,v+5),outline='white')
                        t=a['first'][39:42,cx-1:cx+2].mean()
                        caption.append(f'{t:.3f} s' if t<=(i+1)/10 else '…')
                    caption='L  '+caption[0]+'     R  '+caption[1]
                label(d,x+121,y+259,caption,14)
        frames.append(im)
    save(frames,'continuous.gif',[100]*59+[1300])


if __name__=='__main__':
    edge()
    spin()
    pair()
