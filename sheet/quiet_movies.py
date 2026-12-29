"""Film emission separately from the fuel left by the primer."""
from quiet import out,np
from replay_movies import frame,label,ImageDraw,save,navy,Image


def tile(a,colour):
    rgb=[8,23,41]+a[:,:,None].astype(float)/255*np.array(colour)
    return Image.fromarray(rgb.clip(0,255).astype('uint8')).resize((205,205),0)


def movie(name,title,labels,films,read=6000,touch=4000):
    pics=[]
    delays=[]
    for i in range(0,(read+5500)//50,2):
        t=(i+1)*50
        p=frame(722,541)
        stage='Primer' if t<touch else 'Middle taps' if t<touch+600 else 'Recovery' if t<read else 'Test wave'
        label(361,19,title,18)
        label(361,47,f'{stage}   /   {t/1000:.2f} s',15)
        label(37,185,'Light',14)
        label(37,402,'Fuel',14)
        for k,(msg,film) in enumerate(zip(labels,films)):
            x=74+215*k+(3-len(films))*107
            label(x+102,75,msg,14)
            z=film[i]
            p.paste(tile(z[2],[247,164,28]),(x,92))
            p.paste(tile(z[1],[111,202,206]),(x,308))
            d=ImageDraw.Draw(p)
            for y in [92,308]:
                for b in (x-4,x+205):
                    d.rectangle((b,y+95,b+3,y+109),fill=navy)
        label(361,528,'Side marks = middle three rows     /     Brighter blue = more fuel',13)
        pics.append(p.quantize(64))
        delays.append(350 if t in (touch+50,read+50) or (8700<t<9150) else 80)
    save(name,pics,delays)


def load(name,read=6000):
    return np.load(out/f'{name}_4000_{read}.npz')['frames']


if __name__=='__main__':
    movie('quiet_relay','Can one untouched cell let the wave through?',
          ['No middle taps','All 123 cells tapped','Centre cell spared'],
          [load(h) for h in ('none','three','pixel')])
    movie('quiet_width','How far can light reach?',
          ['One row tapped','Two rows tapped','Three rows tapped'],
          [load(h) for h in ('one','two','three')])
    a=np.load(out/'learn_2051_10_6750.npz')
    movie('quiet_training','Same three rows tapped after different histories',
          ['No prior waves','24 prior waves from left'],
          [a['rest'],a['trained']],6750)
