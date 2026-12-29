from signal_movies import save,field,label,Image,ImageDraw,out,np,csv


def movie():
    lags=(-1.6,0,1.6)
    histories=[np.load(out/f'route601_{lag}_4.npy') for lag in lags]
    yvals=(28,40,52)
    runs=[[np.load(out/f'route{lag}_{y}.npy') for y in yvals] for lag in lags]
    frames=[]
    times=[]
    n=171
    for i in range(1,212,2):
        t=(i+1)/10
        im=Image.new('RGB',(565,822),'#f4f7f9')
        d=ImageDraw.Draw(im)
        label(d,282,18,f'Earlier training    /    Probe time {t:.1f} s',16)
        for k,name in enumerate(['South first','Together','North first']):
            x=11+183*k
            label(d,x+85,46,name)
            field(im,x,60,(.30-histories[k])*.45/.08,n)
            for j,y in enumerate(yvals):
                u=262+j*184
                f=runs[k][j]
                field(im,x,u,f[i]/510 if i<len(f) else np.zeros((81,81)),n)
                v=u+round(y*n/81)
                for pos in (x,x+n-1):
                    d.line([pos,v-4,pos,v+4],fill='#ffd75e',width=3)
                for pos,t0 in [(x,0),(x+n-1,12.1)]:
                    if t0<t<t0+1:
                        d.ellipse((pos-5,v-5,pos+5,v+5),outline='#eb8031',width=3)
        label(d,282,246,'Three separate reads · left strike at 0 s, right at 12.1 s')
        label(d,282,811,'Yellow · strike sites on rows 28, 40 and 52')
        frames.append(im.quantize(48))
        times.append(85)
    times[-1]=1100
    save('routes',frames,times)


if __name__=='__main__':
    movie()
