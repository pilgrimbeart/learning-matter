"""Reproduce the study in dependency order, one simulation job at a time."""
from pathlib import Path
import os
import subprocess
import sys

studies = [
    'echoes', 'chain', 'chain_check', 'rhythm', 'after', 'cores', 'branches',
    'travel', 'return_wave', 'live_return', 'fuel', 'alternate', 'switch',
    'routes', 'options', 'confirm', 'fork', 'paths', 'third', 'rain', 'texture', 'sizes'
]
movies = [
    'night_movies', 'more_movies', 'signal_movies', 'route_movie',
    'option_movie', 'confirm_movie', 'path_movie', 'rain_movie', 'size_movie'
]

if __name__ == '__main__':
    os.chdir(Path(__file__).resolve().parent)
    os.environ['OPENBLAS_NUM_THREADS']='1'
    for name in studies + movies + ['check_overnight']:
        print('Running',name,flush=True)
        subprocess.run([sys.executable,name+'.py'],check=True)
