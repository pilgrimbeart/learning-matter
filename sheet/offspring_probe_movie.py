from offspring_movies import *

def show():
    q=fields('2801_10_15')
    pics=[];delays=[]
    for case,base,x,name in [('A','C',20,'Before erasure'),('Ae','Ce',20,'Every original mark erased'),('line','base',20,'Isolated line experiment, strip erased'),('distant','control',32,'Isolated line experiment, distant sites only')]:
        films=[]
        z=[]
        for arm in [case,base]:
            f=[]
            z.append(read(q[arm],2801500,10,x,f))
            films.append(f)
        for i in range(0,51):
            p=frame(840,503)
            label(420,21,f'{name}    /    {(i+1)/10:.1f} s',17)
            for j,h in enumerate(['Flame','Fuel','Stored change','|Δq|']):
                label(195+179*j,56,h,14)
            for j in [0,1]:
                y=74+179*j
                label(55,y+57,'Collision' if j==0 else 'Control',14)
                at=z[j][37,x]
                label(55,y+86,f'{at} ms' if at<=(i+1)*100 else 'Waiting',13)
                cells(p,113,y,films[j][i])
                d=ImageDraw.Draw(p)
                u=113+x*4+2
                d.rectangle((u-5,y+145,u+5,y+155),outline='white',width=2)
            p.paste(tile(abs(q[case]-q[base])/.012,3),(650,74))
            for j,h in enumerate(['Tap at',f'({x},3)','Detector at',f'({x},37)','Learning off']):
                label(732,272+27*j,h,14)
            label(420,444,'Square = detector    /    Both sheets start fully recovered    /    Identical noise',13)
            label(420,474,'Brightness limits     •     Flame 0.45     •     Fuel 1     •     0.30 − q  0.025     •     Difference 0.012',12)
            pics.append(p.quantize(64));delays.append(850 if i in (0,50) else 55)
    save('offspring_read',pics,delays)
if __name__=='__main__':show()
