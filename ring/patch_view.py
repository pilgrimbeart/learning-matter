"""Generate an offline comparison from saved measurements (no simulation)."""

import json
from pathlib import Path

import numpy as np

from listen import settings

root = Path("results")
models = ["polarity", "band", "band_read", "scaled_read", "matched"]


def dataset():
    rows = []
    for lag, gap, noise in settings:
        key = f"{lag}_{gap}_{int(noise)}"
        ticks = np.load(root / f"listen{key}.npz")["data"]
        arrivals = []
        for i in (0, 1):
            values = -ticks[
                (ticks[:, 1] == 1) & (ticks[:, 2] == i) & (ticks[:, 6] < 0), 6
            ]
            arrivals.append(
                np.percentile(values, [10, 50, 90]).round(4).tolist()
                if len(values)
                else None
            )
        scores = []
        for model in models:
            d = np.load(root / f"erase_{model}_screen_{key}_192.npz")
            scores.append(
                [d[k].mean(0)[1:, :2].round(5).tolist() for k in ("patch", "direction")]
            )
        rows.append(
            [
                f"{lag} ms · {gap:+} sites" + (" · noisy" if noise else ""),
                arrivals,
                scores,
            ]
        )
    return rows


page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Learning Matter · Neighbouring memories</title>
<style>
*{box-sizing:border-box}body{font:16px/1.5 system-ui;background:#eef3f1;color:#12333d;margin:0}
main{max-width:890px;margin:auto;padding:3vw}h1{font-size:clamp(28px,5vw,44px);line-height:1.1;letter-spacing:-.04em}
h2{font-size:20px;margin-top:0}section{padding:22px;border-radius:16px;background:white;margin:18px 0}
p{color:#405962}select{min-width:0;width:100%;font:inherit;border:1px solid #819296;border-radius:8px;padding:8px;background:white;color:inherit;max-width:100%}
label{font-weight:bold;display:inline-grid;grid-template-columns:minmax(0,1fr);margin:4px 0;gap:6px;max-width:100%}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}th,td{text-align:right;border-top:1px solid #dfe7e5;padding:9px 3px}th:first-child{text-align:left}
small{font:600 13px monospace;letter-spacing:.04em}svg{width:100%;display:block}
@media(max-width:550px){section{padding:12px}table{font-size:13px}}
</style>
<main><small>LEARNING MATTER / 192 SITES / 32 EXPLORATORY TRIALS</small>
<h1>Can two memories share a path?</h1>
<p>Two routes run in the same direction for 24 links each. Only the first source changes its prediction. Move the second source closer, or change the delay, to see which memories survive.</p>
<label>Lag and source separation<select id="setting"></select></label>
<label>Rule<select id="rule"><option>Original erasing signal</option><option>Restrict erasure</option><option selected>Restrict erasure and readout</option><option>Scale the erasing signal and restrict readout</option><option>Learn the read amplitude</option></select></label>
<section><h2>What reached the two sites?</h2>
<p>Incoming erasing signal magnitude under the original rule. Markers show medians and lines span the middle 80% of arriving ticks. The shaded band shows the fixed erasure window.</p>
<svg viewBox="0 0 540 142" role="img" aria-label="Erasing signal magnitude by site" id="chart"></svg>
<div id="summary"></div></section>
<section><h2>What changed after the switch?</h2>
<p>Both columns start from the same trained ring. The control receives unrelated pulses. In the switch column the first source predicts a new destination.</p>
<div id="values"></div>
<p>Memory is the mean over three sites. Direction is forward minus reverse response in activity × ms. A positive value favours the trained order. Negative values favour the reverse.</p></section>
<small>Exploratory means · Seeds 0–31 · See NOTEBOOK.md for fresh trials</small></main>
<script>
const data=DATA, get=id=>document.getElementById(id)
data.forEach(([name],i)=>get('setting').add(new Option(name,i)))
function show(){
 const [,arrival,models]=data[get('setting').selectedIndex], rows=models[get('rule').selectedIndex]
 const x=a=>120+940*(a-.15)
 let plot='<rect x="'+x(.26)+'" width="65.8" y="12" height="90" fill="#dbeae7"/>'
 for(let i=2;i<=5;i++)plot+='<text x="'+x(i/10)+'" y="130" text-anchor="middle">'+i/10+'</text>'
 arrival.forEach((v,i)=>{
 const y=34+i*47,c=i?'#b54a00':'#0066a1'
 plot+='<text x="0" y="'+(y+5)+'">'+(i?'Neighbour':'Old route')+'</text>'
 if(!v){plot+='<text x="145" y="'+(y+5)+'">No arrivals</text>';return}
 plot+='<path d="M'+x(v[0])+' '+y+'H'+x(v[2])+'" stroke="'+c+'" stroke-width="4"/>'
 plot+='<g transform="translate('+x(v[1])+' '+y+')" fill="'+c+'">'+(i?'<rect x="-6" y="-6" width="12" height="12"/>':'<circle r="7"/>')+'</g>'
 })
 get('chart').innerHTML=plot
 get('summary').textContent='Median magnitude · '+arrival.map((v,i)=>(i?'Neighbour ':'Old route ')+(v?v[1].toFixed(3):'—')).join(' / ')
 let html='<table><tr><th>Measure</th><th>Control</th><th>Switch</th></tr>'
 rows.forEach(([a,b],k)=>a.forEach((v,i)=>{
 html+='<tr><th>'+(i?'Neighbour':'Old route')+' · '+(k?'direction':'memory')+'</th><td>'+v.toFixed(4)+'</td><td>'+b[i].toFixed(4)+'</td></tr>'
 }))
 get('values').innerHTML=html+'</table>'
}
get('setting').onchange=get('rule').onchange=show
show()
</script></html>"""
(root / "patches.html").write_text(
    page.replace("=DATA,", "=" + json.dumps(dataset()) + ",")
)
