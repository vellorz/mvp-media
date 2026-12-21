"""camprobe.py (track B): pitch / roll / lens / hero head position per shot, every 6 f. Read-only.
  bpyrun.py -- X.blend camprobe.py PLAN.json   (beat_mode plan with beats or shots[].frame_spec.hero + subjects)
FLAG = |pitch| > 8, |roll| > 3, lens > 60 or the hero's head outside 0.05-0.95 of the frame."""
import bpy, sys, math, json
from bpy_extras.object_utils import world_to_camera_view as w2c
sc=bpy.context.scene; O=bpy.data.objects
plan=json.load(open(next(x for x in sys.argv[1:] if x.endswith('.json')))); sub=plan.get('subjects',{}); bad=0
for s in plan['shots']:
    a,b=s['f0'],s['f1']; cam=O.get(s['cam']); h=(s.get('frame_spec') or {}).get('hero'); h=sub.get(h,h)
    if not cam: print(s['shot'],'camera not in blend'); continue
    out=[]
    for f in range(a,b,6):
        sc.frame_set(f); m=cam.matrix_world.to_euler(); pitch=math.degrees(m.x)-90; roll=math.degrees(m.y)
        hd=[o for o in O if h and o.name.startswith(h+'_d_') and '_SHW' not in o.name and not o.hide_render]
        p=w2c(sc,cam,hd[0].matrix_world.translation) if hd else None
        x=abs(pitch)>8 or abs(roll)>3 or cam.data.lens>60 or (p is not None and not (.05<p.x<.95 and .05<p.y<.95 and p.z>0)); bad+=x
        out.append(('FLAG ' if x else '')+f'f{f} pitch {pitch:.0f} roll {roll:.0f} lens {cam.data.lens:.0f} head '+(f'{p.x:.2f},{p.y:.2f}' if p else 'hidden'))
    print('CAM',s['shot'],h,' | '.join(out))
print('CAMPROBE flags',bad)
