# rvk6 shot plan export (research, no render): shots, camera class, characters on screen, held props, VO words with frame onsets
import bpy, json, sys
from bpy_extras.object_utils import world_to_camera_view as w2c
sc = bpy.context.scene; OUT = sys.argv[sys.argv.index('--') + 1]
SH = json.loads(sc['shots']); W = json.load(open('/root/cc/vo/vo_final.words.json'))
roots = [o for o in bpy.data.objects if o.name.endswith('_hp')]
plan = []
for n, (a, b) in sorted(SH.items(), key=lambda kv: kv[1][0]):
    cam = bpy.data.objects['cam_' + n]; m = (a + b) // 2; sc.frame_set(m)
    on = []; big = 0.0
    for hp in roots:
        inst = hp.name[:-3]
        if not inst.startswith(n + '_'): continue
        if not any(o.name.startswith(inst + '_d_') and not o.hide_render for o in hp.children): continue   # a visible face card
        r = hp.parent
        while r.parent is not None: r = r.parent
        v0 = w2c(sc, cam, r.matrix_world.translation); v1 = w2c(sc, cam, hp.matrix_world.translation)
        if v1.z <= 0 or not (-0.1 < v1.x < 1.1 and -0.1 < v1.y < 1.2): continue
        h = abs(v1.y - v0.y) * 1.25; big = max(big, h)
        props = sorted({o.name.split('_hand_')[-1] for o in bpy.data.objects if o.name.startswith(inst + '_h3') and '_hand_' in o.name and not o.name.endswith('_SHW') and not o.name.endswith('_open')})
        on.append(dict(inst=inst, x=round(v1.x, 2), height=round(h, 2), props=props))
    cls = 'close' if big > 0.6 else 'medium' if big > 0.3 else 'wide'
    words = [dict(w=w[0], f=int(round((w[1] + 0.1) * 30))) for w in W if a <= int(round((w[1] + 0.1) * 30)) < b]
    plan.append(dict(id=n, start=a, end=b, camera=cls, subject_height=round(big, 2), on_screen=on, words=words))
json.dump(dict(fps=30, blend='rvk6q', note='camera class from the biggest on-screen character height at mid-shot (>0.6 close, >0.3 medium); frame = round((word_start+0.1)*30); shots overlap 6 f (join devices)', shots=plan), open(OUT, 'w'), indent=1)
print('SHOTPLAN_OK', len(plan))
