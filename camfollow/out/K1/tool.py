from pathlib import Path
import numpy as np, json, subprocess,sys
root=Path(__file__).resolve().parents[2]
repo=root
metrics=Path('D:/AI/mockrun-q/mvp-bridge/research/mockrun-2026-12-19/out/metrics')
out=Path(__file__).parent
rows=[]
def replay(path,a):
    code=(path/'rickfollow.py').read_text()
    env=dict(np=np,Z=a['Z'],CUT=a['CUT'].astype(bool),n=len(a['Z']))
    exec(code[code.index('# crash zoom events'):code.index('# travel events and follow')],env)
    return env['ev']
files=sorted((repo/'rick7').glob('*.json'))
for file in files:
    d=json.loads(file.read_text())
    a=np.load(metrics/(Path(d['video']).stem+'.npz'))
    assert len(a['Z'])==d['frames']-1
    row=dict(video=Path(d['video']).name,travel=d['travel_events'],share=d['follow_share'],cloud=d['crash_zooms'],
             cloud_cross=sum(any(x<=s['f1']<y for s in d['shot_list']) for x,y,z in d['crash_events']),
             travel_cut=sum(bool(a['CUT'][t['f0']-1:t['f1']].any()) for t in d['travel']))
    for key,path in [('old',out/'baseline'),('new',root)]:
        events=replay(path,a)
        row[key]=len(events)
        row[key+'_cross']=sum(bool(a['CUT'][x-1:y].any()) for x,y,z in events)
        dst=out/key
        dst.mkdir(exist_ok=True)
        data=dict(d,crash_events=events,crash_zooms=len(events))
        data['crash_zooms/min']=round(len(events)*60*float(a['fps'])/len(a['Z']),1)
        (dst/file.name).write_text(json.dumps(data))
    rows.append(row)
    print(row)
(out/'rick.json').write_text(json.dumps(rows,indent=2))
for key,path,inputs in [('old',out/'baseline',sorted((out/'old').glob('*.json'))),('new',root,sorted((out/'new').glob('*.json'))),('cloud',root,files)]:
    cmd=[sys.executable,'-I','-B',path/'camgate.py','selftest',*inputs]
    if key=='cloud':cmd+=['--band',root/'rickband.json']
    r=subprocess.run(cmd,capture_output=True,text=True)
    (out/(key+'.txt')).write_text(r.stdout+r.stderr)
    print(r.stdout.splitlines()[-1] if r.stdout else r.stderr)

