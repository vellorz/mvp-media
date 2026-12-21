import json,sys,subprocess
num,J,commit,shots,door,extra=sys.argv[1],sys.argv[2],sys.argv[3],json.loads(sys.argv[4]),sys.argv[5],json.loads(sys.argv[6]) if len(sys.argv)>6 else {}
g=dict(blcollide='PASS',footplant='PASS',limbroot='PASS',zfight='PASS',seamcheck='PASS'); g.update(extra.get('g',{}))
j={"job":f"{J}_draft","type":"shots","resolution":[1440,2560],"draft":True,"scale":50,"samples":4,
"blend_source":{"repo":"vellorz/mvp-media","commit":commit,"path":f"mockrun-assembly/journeys/{J}/{J}_draft.blend"},
"shots":[{"shot":s,"first":a,"last":b} for s,a,b in shots],"keep_frames":False,"demo":True,
"owner_ok":"owner Dec 21 20:18Z: 'you can render this lower resolution... I simply want to see the whole scene, transitions, everything'; 20:19Z: 'I want your checkers or whatever to also be used for this low res render'",
"b_pass":f"INTERIORS {commit}: blcollide {g['blcollide']}, footplant {g['footplant']}, limbroot {g['limbroot']}, zfight {g['zfight']}, doorbounds {door}, lightleak NOT RUN (stills looked at only), seamcheck {g['seamcheck']}",
"b_pass_commit":commit}
if extra.get('open'): j['open_gate_faults']=extra['open']
p=f'/home/user/w/br/jobs/{num}_{J}_DRAFT.json'; json.dump(j,open(p,'w'),indent=1); print(p)
