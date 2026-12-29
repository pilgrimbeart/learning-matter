"""Render recordings. No feedback to the simulation."""
from PIL import Image,ImageDraw,ImageFont
from finger import point, out, np, paths
import csv,sys


def tile(a,side,fuel=False):
    v = a.astype(float)/255
    rgb = np.array([13,25,42])+v[:,:,None]*([63,147,168] if fuel else [330,196,45])
    return Image.fromarray(rgb.clip(0,255).astype('uint8')).resize((side,side),0)


def movie(file,names,labels):
    small = file=='gestures'
    n=len(names)
    side=154 if small else (210 if file=='pause' else 162)
    width=n*(side+10)+10
    height=side+115 if small else 2*side+144
    films = [dict(np.load(out/(name+('_0.0025' if name=='continuous_67' else '_0.005' if name.endswith(('_41','_53')) else '')+'.npz'))) for name in names]
    rows = {}
    if not small:
        for path in ['laps','wobble']:
            if path=='wobble' and file!='drift':
                continue
            for r in csv.DictReader(open(path+'.csv')):
                if r.get('learning','1')=='1':
                    k = r['path']+'_'+r['seed'] if path=='laps' else r['path']
                    if path=='laps' or r['seed']=='41':
                        rows.setdefault(k,[]).append(int(r['peak_emitters']))
    frames=[]
    for i in range(100 if file in ('drift','noise') else 200):
        t=(i+1)/5
        im=Image.new('RGB',(width,height),'#f2f6fa')
        d=ImageDraw.Draw(im)
        def label(x,y,s,size=14,color='#10243a',anchor='mm'):
            font=ImageFont.truetype('DejaVuSans-Bold.ttf',size)
            d.text((x,y),s,font=font,fill=color,anchor=anchor)
        title=dict(gestures='Five gestures',pause='Lift or move the finger',noise='Same circle, different noise',drift='Change the hand slightly')[file]
        label(12,21,title,18 if width<600 else 20,anchor='lm')
        label(width-12,21,f'{t:.1f} s',17,anchor='rm')
        for k,(film,name) in enumerate(zip(films,names)):
            x=10+k*(side+10)
            c=x+side//2
            label(c,55,labels[k],14)
            j=i if small else 2*i+1
            if 'pos' in film:
                u,v=film['pos'][min(j,len(film['pos'])-1)]
            else:
                u,v=point('quick',j/10)
                if name=='wider_41' and j>=240:
                    u,v=round(40+(u-40)*1.5),round(40+(v-40)*1.5)
                if j>=360 or name=='rest_41' and 160<=j<240:
                    u=-1
            for channel in range(1 if small else 2):
                y=74+channel*(side+32)
                a=film['frames'][min(j,len(film['frames'])-1),channel]
                im.paste(tile(a,side,channel==1),(x,y))
                if u>=0:
                    xx,yy=x+(u+.5)*side/81,y+(v+.5)*side/81
                    for radius,col in [(6,'#162235'),(5,'white')]:
                        d.ellipse((xx-radius,yy-radius,xx+radius,yy+radius),outline=col,width=2)
            if not small:
                label(c,side+90,'Emitting cells   '+str(max(rows[name][j-1:j+1])),13)
        caption='Gold = flame     ○ = finger     •     Released after 36 s' if small else 'Gold = flame    /    Blue = fuel    /    ○ = tap    /    Counts peak over 0.2 s'
        label(width//2,height-18,caption,11 if width<600 else 13)
        frames.append(im.quantize(96,method=0))
    frames[0].save(file+'.gif',save_all=True,append_images=frames[1:],loop=0,
                   duration=[60]*(len(frames)-1)+[1000],optimize=True)


if __name__=='__main__':
    if 'a' in sys.argv or len(sys.argv)==1:
        movie('gestures',[n+'_41_0.005_1' for n in paths],['12 s circle','4 s circle','8 s circle','Line','Figure eight'])
        movie('pause',['continuous_41','rest_41','wider_41'],['Keep circling','Skip two laps','Move outwards'])
    if 'b' in sys.argv or len(sys.argv)==1:
        movie('noise',['continuous_41','continuous_53','continuous_67'],['Seed 41','Seed 53','Seed 67 · half step'])
        movie('drift',['continuous_41','interleaved','wobble','breathing'],['4 s per lap','4.05 s per lap','One-cell wobble','Vary the radius'])
