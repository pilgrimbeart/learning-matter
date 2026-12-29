"""Skip just one tap during the first revolution."""
from laps import run,csv

if __name__=='__main__':
    with open('omission.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('path seed dt learning time offered accepted fuel_before ring_after peak_emitters'.split())
        for seed,live in ((41,1),(53,1),(41,0)):
            for j in (35,36):
                w.writerows(run(f'skip{j}',seed,.005,live,j))
