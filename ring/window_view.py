"""Generate an offline comparison from the three matched 128-schedule studies."""

import json
from pathlib import Path

import numpy as np

root = Path("results")
models = {
    "adaptive": "Learned centre",
    "band_read": "Fixed windows",
    "matched": "Single memory",
}
conditions = {
    "test": "12 ms lag",
    "transfer": "16 ms lag",
    "jitter": "Noisy training",
    "mirror": "Neighbour on the other side",
    "weak": "95% probe",
    "strong": "105% probe",
    "large": "384 sites",
    "distance": "Unequal distances",
}


def collect():
    records = {}
    for key, label in conditions.items():
        rows = []
        for model, title in models.items():
            (path,) = root.glob(f"erase_{model}_{key}_*.npz")
            with np.load(path) as d:
                assert np.array_equal(d["seeds"], np.arange(11000, 11128))
                stored = d["states"][:, 0]
                centre = 18 if key == "transfer" else 15
                if model == "band_read":
                    left, right = 0.485, 0.615
                else:
                    values = stored[:, centre, 2 if model == "adaptive" else 0]
                    left, right = 0.88 * values.mean(), 1.12 * values.mean()
                fail = d["names"][d["lower"] <= 0].tolist()
                rows.append(
                    {
                        "title": title,
                        "window": [left, right],
                        "fail": fail,
                        "direction": d["direction"].mean(0)[1:, :2].tolist(),
                    }
                )
        records[label] = rows
    return records


page = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Learning Matter · Local amplitude windows</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f0f3f0;color:#153b43;font:16px/1.5 system-ui}
main{max-width:860px;margin:auto;padding:3vw}section{margin:16px 0;background:white;padding:22px;border-radius:16px}
h1{line-height:1.08;letter-spacing:-.04em;font-size:clamp(28px,5vw,46px)}
h2{font-size:20px;margin-top:0}select{font:inherit;background:white;color:inherit;padding:9px;border-radius:8px;max-width:100%}
small{font:600 12px monospace;letter-spacing:.07em}p{color:#415e66}
.track{height:12px;background:#edf1f0;position:relative;margin:6px 0 16px}
.track i{position:absolute;height:100%;background:#167469} .track.fixed i{background:repeating-linear-gradient(45deg,#355682 0 5px,#9ab3d2 5px 8px)}
.track.old i{background:#a24a00;border-radius:10px}
.row{display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px}
b,td{font-variant-numeric:tabular-nums}table{width:100%;border-collapse:collapse}
th,td{text-align:right;border-top:1px solid #dfe7e5;padding:7px 2px}th:first-child{text-align:left}
@media(max-width:550px){section{padding:12px}table{font-size:13px}}
</style>
<main><small>LEARNING MATTER / 128 MATCHED SCHEDULES</small>
<h1>Which waves can use a memory?</h1>
<p>Two nearby sources learn different destinations. Then the first source changes its prediction. Compare the 12 and 16 ms training delays to see how each rule responds.</p>
<label>Experiment <select id="setting"></select></label>
<section><h2>Slow wave amplitudes accepted after training</h2>
<p>Mean limits at the centre of the first patch. The learned rule separates amplitude from confidence. Its tolerance stays at ±12%. Each bar uses the same scale from 0 to 1.</p>
<div id="bars"></div></section>
<section><h2>Did the old association weaken and its neighbour survive?</h2>
<p>Control and switch start from identical trained copies. Control receives unrelated pulses. Direction is forward minus reverse response in activity × ms.</p><div id="values"></div></section>
<section><h2>Which checks failed?</h2><div id="checks"></div>
<p>Each rule faces ten tests of learning, switching and retention. A check passes if its simultaneous lower bound is positive. See NOTEBOOK.md for methods. Each setting is a separate experiment.</p></section></main>
<script>
const data=DATA, el=id=>document.getElementById(id)
Object.keys(data).forEach(name=>el('setting').add(new Option(name,name)))
function show(){
 let bars='',checks='',table='<table><tr><th>Rule</th><th>Route</th><th>Control</th><th>Switch</th></tr>'
 data[el('setting').value].forEach(({title,window:[a,b],direction:[before,after],fail},i)=>{
 bars+='<div class="row">'+title+'<b>'+a.toFixed(3)+' – '+b.toFixed(3)+'</b></div><div class="track '+['','fixed','old'][i]+'"><i style="left:'+100*a+'%;width:'+100*(b-a)+'%"></i></div>'
 before.forEach((v,j)=>table+='<tr><th>'+(j?'':title)+'</th><td>'+(j?'Nearby':'Old')+'</td><td>'+v.toFixed(4)+'</td><td>'+after[j].toFixed(4)+'</td></tr>')
 checks+='<p><b>'+title+' · '+(10-fail.length)+'/10 passed</b><br>'+(fail.length?'Unresolved or failed — '+fail.join(', '):'All checks passed')+'</p>'
 })
 el('bars').innerHTML=bars
 el('values').innerHTML=table+'</table>'
 el('checks').innerHTML=checks
}
el('setting').onchange=show
show()
</script></html>"""
if __name__ == "__main__":
    (root / "windows.html").write_text(
        page.replace("=DATA,", "=" + json.dumps(collect()) + ",")
    )
