from replay_movies import play,hub
from replay_check import orders
import sys

if 'reverse' in sys.argv:
    play('backwards',601,[
        ('Tap A after nine lessons',[w+'read9' for w in orders],36),
        ('Tap A after nine more in reverse',[w+'read18' for w in orders],36)],
         [w+' then A'+w[:0:-1] for w in orders],hub,'reverse_lesson')
if 'band' in sys.argv:
    play('annulus',1103,[
        ('Keep only the band at radii 13–24',[w+'keep' for w in orders],36),
        ('Remove that same band',[w+'remove' for w in orders],36)],
         ['Taught '+' '.join(w) for w in orders],hub,'band_test')
