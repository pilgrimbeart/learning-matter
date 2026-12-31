from turn_movies import panel,frame,label,ImageDraw,save
from phase import out,np

def movie():
    data=[dict(np.load(out/f'veto_{m}.npz')) for m in ['none','episode']]
    pics=[]
    delays=[]
    for i in range(0,1619,10):
        p=frame(598,478)
        label(299,21,'The cost of igniting twice    /    %.2f s'%((4382+i)/100),18)
        label(299,48,'Square = detector    /    Line = fuel    /    Dashes = fuel needed for light',13)
        for k,r in enumerate(data):
            x=25+k*299
            label(x+123,77,['Original','Ignore low fuel for 1 s'][k],15)
            p.paste(panel(r['z'][i],6),(x,98))
            d=ImageDraw.Draw(p)
            d.rectangle((x+175,213,x+191,229),outline='white',width=2)
            d.rectangle((x,357,x+246,435),fill='#dce6ec')
            for j in range(0,245,8):
                d.line((x+j,386,x+j+4,386),fill='#172b44')
            for j in range(0,i+1,5):
                a=x+j*246//1620
                if r['z'][j,20,30]:d.line((a,438,a,448),fill='#ac4404',width=2)
                if j:d.line((x+(j-5)*246//1620,435-78*r['e'][j-5],a,435-78*r['e'][j]),fill='#006094',width=2)
            label(x+123,463,'Detector light',12)
        pics.append(p.quantize(48))
        delays.append(850 if i in (0,450,1030) else 60)
    save('phase_veto',pics,delays)
if __name__=='__main__':movie()
