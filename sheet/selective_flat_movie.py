from selective_movies import *
def movie():
    pics=[];delays=[]
    for i in range(13):
        p=frame(706,473)
        label(353,21,f'Is 5% loss alone enough?    /    Input {i} of 12',18)
        for j,r in enumerate(['flat','gentle','discount']):
            x=143+190*j
            label(x+82,56,['Always 5%','5% weak, 25% bright','Always 25%'][j],14)
            for k,kind in enumerate(['pair','alternating']):
                y=81+k*179
                if j==0:label(70,y+80,['Together','Alternating'][k],14)
                p.paste(tile((.30-load((3202,10,0),r,kind)[i])/.08,2),(x,y))
        label(353,449,'Identical gains for positive evidence    /    White at 0.30 − q = 0.08',13)
        pics.append(p.quantize(48));delays.append(390 if i else 1150)
    save('selective_flat',pics,delays)
if __name__=='__main__':movie()
