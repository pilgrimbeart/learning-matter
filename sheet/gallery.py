"""Small offline reader for this study. Run from sheet/, optionally with --embed."""
from pathlib import Path
import base64
import html
import re
import sys


def link(name):
    if '--embed' not in sys.argv:
        return name
    mime={'.gif':'image/gif','.csv':'text/csv','.py':'text/plain'}[Path(name).suffix]
    return f'data:{mime};base64,'+base64.b64encode(Path(name).read_bytes()).decode()


def inline(t):
    s=re.sub(r'`([^`]+)`',r'<code>\1</code>',html.escape(t))
    return re.sub(r'\[([^]]+)\]\(([^)]+)\)',lambda m:f'<a download="{m[2]}" href="{link(m[2])}">{m[1]}</a>',s)


def make():
    blocks=Path('OVERNIGHT.md').read_text().strip().split('\n\n')
    sections=[]
    nav=[]
    for b in blocks:
        if b.startswith('# '):
            sections.append(f'<header><small>LEARNING MATTER &nbsp; / &nbsp; EXPERIMENTS IN TIME</small><h1>{inline(b[2:])}</h1>')
        elif b.startswith('## '):
            i=len(nav)
            nav.append(f'<option value="s{i}">{i+1:02d} &nbsp; {inline(b[3:])}</option>')
            sections.append(('</section>' if i else '</header>')+f'<section id="s{i}"><small>STUDY &nbsp; {i+1:02d}</small><h2>{inline(b[3:])}</h2>')
        elif b.startswith('!['):
            alt,name=re.fullmatch(r'!\[([^]]+)\]\(([^)]+)\)',b).groups()
            sections.append(f'<figure><img loading="lazy" src="{link(name)}" alt="{html.escape(alt)}"><figcaption>{inline(alt)}</figcaption></figure>')
        elif b.startswith('|'):
            table=[]
            for j,line in enumerate(b.splitlines()):
                if j==1:
                    continue
                tag='td' if j else 'th'
                table.append('<tr>'+''.join(f'<{tag}>{inline(x.strip())}</{tag}>' for x in line.strip('|').split('|'))+'</tr>')
            sections.append('<div class="scroll"><table>'+''.join(table)+'</table></div>')
        elif b.startswith('- '):
            sections.append('<ul>'+''.join('<li>'+inline(line[2:])+'</li>' for line in b.splitlines())+'</ul>')
        else:
            sections.append('<p>'+inline(b)+'</p>')
    page="""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Learning Matter | Experiments in time</title>
<style>
*{box-sizing:border-box}body{margin:0;color:#142d40;background:#f8fafb;font:17px/1.6 system-ui,sans-serif}
nav{background:#10263a;position:sticky;top:0;z-index:1;display:flex;align-items:center;justify-content:center;gap:12px;padding:12px}
select,button{font:600 14px system-ui;border-radius:6px;border:0;padding:10px;color:#10263a;background:#fff}
select{max-width:70vw}button{background:#ffcf61;cursor:pointer}
main{width:min(92%,820px);margin:auto}header,section{padding:42px 0 24px;border-bottom:1px solid #c6d6dd;scroll-margin-top:54px}
header p{font-size:1.15em}h1,h2{font-family:Georgia,serif;letter-spacing:-.03em;line-height:1.1;margin:.3em 0 .65em}
h1{font-size:clamp(34px,6vw,57px)}h2{font-size:clamp(27px,4.4vw,39px)}
small{color:#006b70;font-size:12px;font-weight:800;letter-spacing:1.5px}
figure{margin:26px 0;text-align:center;background:#f4f7f9;border:1px solid #dae4e9;border-radius:10px;padding:8px}
img{max-width:100%;height:auto}figcaption{font-size:14px;color:#35546a;padding:4px 0 8px}a{color:#006b70}li{margin:12px 0}
table{border-collapse:collapse;font-size:15px;width:100%;text-align:left}th,td{border-bottom:1px solid #c9dade;padding:10px}th{background:#e5eff2}
.scroll{overflow:auto}code{font-size:.91em;overflow-wrap:anywhere}p,li{max-width:76ch}section:last-of-type{border:0}
</style><nav><select aria-label="Go to section" onchange="location.hash=this.value"><option value="top">Contents</option>"""
    page+=''.join(nav)+"""</select><button onclick="location.hash='top'">Top ↑</button></nav><main id="top">"""
    return page+'\n'.join(sections)+'</section></main></html>'


if __name__=='__main__':
    Path('index.html').write_text(make())
