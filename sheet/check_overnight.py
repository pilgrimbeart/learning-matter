"""Regression checks on the numerical evidence and the linked movies."""
import csv
from pathlib import Path
import re
from PIL import Image


def table(name,n):
    with open(name+'.csv') as f:
        rows=list(csv.DictReader(f))
    assert len(rows)==n,(name,len(rows),n)
    assert all(None not in row and None not in row.values() for row in rows),name
    return rows


def check():
    echoes=table('echoes',6)
    assert sum(int(r['hit3']) for r in echoes)==200
    assert all(int(r['glow3'])==0 for r in echoes)
    assert len(table('chain',72))==72
    table('chain_check',54)
    beat=table('rhythm',24)
    assert all(int(r['hits'])>=8 for r in beat)
    assert sorted(int(r['source']) for r in beat if r['condition']=='learned' and r['gap']=='5.6')==[8,11,21]
    after=table('after',42)
    assert sum(int(r['active']) for r in after if r['mode']=='intact')==3
    table('branches',24)
    table('travel',18)
    table('return_wave',36)
    live=table('live_return',64)
    for r in live:
        assert (r['source_glows']=='2')==(r['history']=='vertical')
    for r in table('fuel',24):
        assert (r['returned']=='1')==((r['history']=='paired')!=(r['intervention']=='target'))
    table('alternate',270)
    pattern={'regular':'E.E.E.E.E.E.','once':'E.EW.W.W.W.W','twice':'E.EW.W.WE.E.',
             'jitter':'E.EW.W.WE.E.','pause':'E.EW.WE.E.E.'}
    switches=table('switch',180)
    for seed in ('509','521','541'):
        for mode,expected in pattern.items():
            actual=''.join(r['direction'] for r in switches if r['seed']==seed and r['mode']==mode)
            assert actual==expected,(seed,mode,actual)
    table('routes',63)
    options=table('options',24)
    assert sum(r['side']=={'-1.6':'U','0':'UD','1.6':'D','blank':'-'}[r['lag']] for r in options)==22
    confirm=table('confirm',60)
    assert len({(r['seed'],r['history']) for r in confirm})==20
    for r in confirm:
        actual=''.join(k for k in 'UD' if float(r['near'+k])<=1) or '-'
        assert actual==r['side']==r['expected']
        assert float(r['qU'])==float(r['qD'])==.30
    table('fork',18)
    table('paths',105)
    table('third',54)
    table('rain',18)
    table('texture',21)
    table('sizes',48)
    doc=Path('OVERNIGHT.md').read_text()
    for target in re.findall(r'\]\(([^)]+)\)',doc):
        assert Path(target).exists(),target
        if target.endswith('.gif'):
            with Image.open(target) as im:
                assert im.n_frames>1 and im.info.get('loop')==0,target
                im.seek(im.n_frames-1)
                im.load()
    print('Counts, interventions, response sequences and linked files passed.')


if __name__=='__main__':
    check()
