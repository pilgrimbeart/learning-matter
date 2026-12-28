"""Animations of actual states. Only the difference maps are held by the observer."""
import numpy as np
from PIL import Image,ImageDraw
from render import INK,FONTS,panel
from lens import OUT

def mapped(a,colour):
    base=np.array([10,24,41])
    return Image.fromarray((base+np.clip(a,0,1)[:,:,None]*(np.array(colour)-base)).astype('uint8')).resize((243,243),Image.Resampling.NEAREST)

def place(img,x,y,p):
    img.paste(p,(x,y))
    draw=ImageDraw.Draw(img)
    for i,lab in ((18,'A'),(62,'B')):
        u,v=x+3*i+1,y+121
        draw.ellipse((u-5,v-5,u+5,v+5),outline='black',width=3)
        draw.ellipse((u-5,v-5,u+5,v+5),outline='white')
        draw.text((u,v-24),lab,'white',FONTS[14],anchor='ma',stroke_width=1,stroke_fill='black')

def save(frames,path,ms):
    durations=[ms]*len(frames)
    durations[-1]=1400
    frames[0].save(path,save_all=True,append_images=frames[1:],loop=0,duration=durations,optimize=True)

def base(title,time,labels,height=350):
    img=Image.new('RGB',(783,height),'#f2f5f6')
    draw=ImageDraw.Draw(img)
    draw.text((14,8),title,INK,FONTS[20])
    draw.text((768,11),time,INK,FONTS[16],anchor='ra')
    for x,label in zip(xs,labels):
        draw.text((x,43),label,INK,FONTS[16])
    return img,draw

xs=(13,270,527)
gold=(255,196,74)
blue=(90,221,255)
if __name__ == '__main__':
    slow,fast=[dict(np.load(OUT/f'movie{s}.npz')) for s in (1,-1)]
    frames=[]
    for i in range(0,len(slow['write']),2):
        j=max(n for n,v in enumerate((0,64,130,194)) if v<=i)
        img,draw=base('Writing with two simultaneous strikes',f'Pair {j+1} of 4',
            ['Flame · slow rule','Slower cells · q rises','Faster cells · q falls'])
        place(img,xs[0],68,panel(slow['write'][i,0]))
        place(img,xs[1],68,mapped((slow['write'][i,1]-.30)/.08,gold))
        place(img,xs[2],68,mapped((.30-fast['write'][i,1])/.08,blue))
        draw.text((14,320),'Change in q   ·   dark 0 to bright 0.08      /      Full recovery between pairs omitted',INK,FONTS[14])
        frames.append(img.quantize(80,dither=Image.Dither.NONE))
    save(frames,'write.gif',80)
    frames=[]
    fields=[np.load(OUT/f'11_{s}_0.npz') for s in (1,-1)]
    for i in range(90):
        time=(i+1)*.08
        img,draw=base('Reading with A alone',f'{time:.2f} s',['Reset · uniform q','Slow mark','Fast mark'],624)
        for x,m in zip(xs,[slow['reset'],slow['read'],fast['read']]):
            place(img,x,68,panel(m[i,0]))
        draw.text((13,338),'Arrival shift',INK,FONTS[20])
        for j,string in enumerate(['Observer map','Same strike and noise','as the reset sheet.','','Dark = no shift','Bright = 120 ms or more']):
            draw.text((14,381+26*j),string,INK,FONTS[16])
        for x,d,sign,label,col in zip(xs[1:],fields,[1,-1],['Delay','Head start'],[gold,blue]):
            draw.text((x,327),label,INK,FONTS[16])
            shift=sign*(d['time']-d['reset_time'])
            place(img,x,354,mapped(np.where(np.maximum(d['time'],d['reset_time'])<=time,shift/.12,0),col))
        frames.append(img.quantize(80,dither=Image.Dither.NONE))
    save(frames,'read.gif',100)
