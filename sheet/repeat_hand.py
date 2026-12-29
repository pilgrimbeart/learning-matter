"""Cross each seed with both integration steps for the same fast circle."""
from laps import run,csv

if __name__=='__main__':
    with open('repeat_hand.csv','w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow('path seed dt learning time offered accepted fuel_before ring_after peak_emitters'.split())
        for seed,dt in [(41,.0025),(53,.0025),(67,.005),(53,.005),(67,.0025)]:
            w.writerows(run('continuous',seed,dt,1))
