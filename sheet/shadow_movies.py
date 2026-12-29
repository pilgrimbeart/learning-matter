"""Actual light and a retrospective annotation of the middle wave's silent burns."""
from shadow_test import out,np
from replay_movies import frame,label,ImageDraw,Image,save


def panel(a,mask,size):
    rgb=np.zeros((41,41,3),dtype='uint8')
    rgb[:]=[10,24,43]
    rgb[mask]=[75,197,238]
    rgb[a>0]=[255,186,55]
    p=Image.fromarray(rgb).resize((size,size),0)
    d=ImageDraw.Draw(p)
    for y,x in np.argwhere(mask&(a==0)):
        d.point((int((x+.5)*size/41),int((y+.5)*size/41)),fill='#0a182b')
    return p


def main():
    z=dict(np.load(out/'test_4800.npz'))
    before=z['before']
    mask=z['shadow']
    blank=mask&False
    pics=[]
    delays=[]
    for i in range(0,352,2):
        t=(i+1)*.05
        p=frame(622,419)
        k=min(2,i//96)
        label(311,22,['First tap   /   Spreading wave','Second tap   /   Two silent strips','Third tap   /   Following the gap'][k],18)
        label(311,48,'Same central point each time     ·     %.2f s'%t,14)
        label(160,78,'Light emitted',15)
        label(461,78,'Light + silent burns',15)
        light=before[i,0] if i<192 else z['intact'][i-192]
        marks=blank if i<96 else mask&before[min(i,191),1].astype(bool)
        for x,m in [(17,blank),(318,marks)]:
            p.paste(panel(light,m,287),(x,98))
        label(311,402,'Dotted cells burned silently during wave two. Marks stay for wave three.',13)
        pics.append(p.quantize(32))
        delays.append(900 if i in (94,190) else 80)
    save('shadow_wings',pics,delays)

    pics=[]
    delays=[]
    no=np.load(out/'control_10.npz')['after']
    for i in range(0,166,2):
        p=frame(658,341)
        label(329,22,'After the third tap    /    %.2f s'%((i+1)*.05),18)
        for k,(name,a) in enumerate([('Intact sheet',z['intact']),('Silent cells refuelled',z['refuel']),('Third tap omitted',no)]):
            x=9+k*218
            label(x+102,57,name,14)
            v=a[i] if i<len(a) else blank
            p.paste(panel(v,mask,205),(x,80))
        label(329,304,'Dotted = same 53 positions in all three panels. Light hides the dots.',13)
        label(329,325,'Only the middle panel includes an artificial change to the material.',12)
        pics.append(p.quantize(32))
        delays.append(100)
    save('shadow_control',pics,delays)


if __name__=='__main__':
    main()


def rotation():
    pairs=[(10,0),(7,7),(0,10)]
    files=[dict(np.load(out/f'rotate_{x}_{y}.npz')) for x,y in pairs]
    pics=[]
    delays=[]
    for i in range(0,120,2):
        p=frame(658,352)
        label(329,21,'Same third tap, different training   /   %.2f s'%((i+1)*.05),18)
        for j,((dx,dy),z) in enumerate(zip(pairs,files)):
            x0=9+j*218
            label(x0+102,55,['Left and right','Diagonal pair','Top and bottom'][j],12)
            a=z['after'][i]
            im=panel(a,z['silent'],205)
            d=ImageDraw.Draw(im)
            for y,x in np.argwhere(z['after'][:i].any(axis=0)&~a&~z['silent']):
                d.rectangle((5*x,5*y,5*x+4,5*y+4),fill='#926139')
            for k in (-1,1):
                x,y=102+5*k*dx,102+5*k*dy
                d.ellipse((x-6,y-6,x+6,y+6),outline='white',width=2)
            p.paste(im,(x0,76))
        label(329,305,'White rings = earlier training sites     /     Dots = silent burns from wave two',13)
        label(329,330,'Gold = emitting now     /     Brown = already lit since the third tap',13)
        pics.append(p.quantize(32))
        delays.append(1300 if i==48 else 90)
    save('shadow_rotation',pics,delays)


if __name__=='__main__':
    rotation()
