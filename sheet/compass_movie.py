"""Frozen probe movies and angular response, shared scales across all orientations."""
from compass_stats import curves,order,angles,np
from compass import OUT,point
from render import Image,ImageDraw,FONTS,INK,panel

runs = list(curves())
assert len(runs)==3
mean = np.mean(runs,axis=0)
base = np.load(OUT/'sweep-1.npz')['flame'][8]
frames = []
delay = []


def polar(deg,r):
    t = np.radians(deg)
    return (397+round(r*np.cos(t)),436+round(r*np.sin(t)))


for a in sorted(order):
    data = np.load(OUT/f'sweep{a}.npz')
    flame = data['flame'][8]
    v = mean[order.index(a)+1]
    mark = panel((.30-data['q'])*.45/.08)
    for i in range(len(base)):
        im = Image.new('RGB',(536,606),'#f3f6f7')
        d = ImageDraw.Draw(im)
        def label(x,y,t,size=16):
            d.text((x,y),t,font=FONTS[size],fill=INK,anchor='mm')
        label(268,19,f'Training axis {a:g}°    /    West probe {(i+1)*.2:.1f} s',20)
        label(137,47,'Flame · reset')
        label(397,47,'Flame · trained')
        im.paste(panel(base[i]),(16,60))
        im.paste(panel(flame[i]),(276,60))
        label(137,323,'Stored change in q')
        label(397,323,'Potential reinforcement')
        im.paste(mark,(16,338))
        for t in (a,a+180):
            y,x = np.argwhere(point(t))[0]
            x,y = 17+3*x,339+3*y
            d.ellipse((x-6,y-6,x+6,y+6),outline='white',width=2)
        for radius in (40,80):
            d.ellipse((397-radius,436-radius,397+radius,436+radius),outline='#a7bac5')
        for t in (0,90):
            d.line([polar(t,106),polar(t+180,106)],fill='#a7bac5')
        for t in (a,a+180):
            for j in range(0,109,11):
                d.line([polar(t,j),polar(t,j+6)],fill='#af500f',width=3)
        for vals,col in [(v,INK),(mean[0],'#298794')]:
            pts = [polar(t,r*80000) for t,r in zip(angles,vals)]
            d.line(pts+pts[:1],fill=col,width=3)
            for x,y in pts:
                d.ellipse((x-2,y-2,x+2,y+2),fill=col)
        label(397,552,'Solid · mean of 3 runs',14)
        label(397,572,'Dashed · training axis',14)
        label(137,594,'Circles · training sites',14)
        label(397,594,'Outer ring · 0.001 q',14)
        frames.append(im.quantize(96))
        delay.append(80 if i<14 else 540)
frames[0].save('compass.gif',save_all=True,append_images=frames[1:],duration=delay,loop=0)
