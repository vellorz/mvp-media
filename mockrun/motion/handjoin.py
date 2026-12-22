"""handjoin.py (written by the street queue builder as palm.py, taken over by track M Dec 22): the painted mitten sits on the end of its arm on every frame,
as seen from the shot's camera. Without it a mitten could float up to 18 cm past the arm while holding a tray, and no other check saw it.
  python bpyrun.py -- X.blend handjoin.py OUT.blend      or  x --check  (HANDJOIN OK / FAIL, HANDGAP lines name the hand, the frames and the gap in metres)"""
import bpy, sys, os, numpy as np
from mathutils import Vector
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; import beancard
a = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; PB = {}
def pbox(o):
    if o.name not in PB:
        im = beancard.image_of(o); vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
        ys, xs = np.nonzero(beancard.raw(im)[:, :, 3] > .5); w, h = im.size
        X = [x0 + (x1 - x0) * q for q in (xs.min() / w, (xs.max() + 1) / w)]; Z = [z0 + (z1 - z0) * q for q in (ys.min() / h, (ys.max() + 1) / h)]
        PB[o.name] = Vector((sum(X) / 2, 0, sum(Z) / 2)), min(X[1] - X[0], Z[1] - Z[0]) / 2
    return PB[o.name]
CAMS = sorted([k for k in sc.timeline_markers if k.camera], key=lambda k: -k.frame)
def camof(f): return next((k.camera for k in CAMS if k.frame <= f), sc.camera)
# every hand sits on the end of its arm: the arm curve stops at the wrist point, the painted mitten may lie up to 4 cm past it (a gap when the forearm points on). Seen from the camera, per frame
HS = [(c.name, h, O[f'{c.name}_{h}'], [m for m in O[f'{c.name}_{h}'].children_recursive if m.type == 'MESH' and not m.name.endswith('_SHW')]) for c in O if c.get('chr') == c.name for h in ('h31', 'h3-1') if f'{c.name}_{h}' in O]
FIXD = {}; OFF = {}
for f in range(sc.frame_start, sc.frame_end + 1):
    sc.frame_set(f); cm = camof(f).matrix_world; cp = cm.translation; fw = -(cm.to_3x3() @ Vector((0, 0, 1)))
    for c, h, H, ms in HS:
        m = next((x for x in ms if not x.hide_render), None)
        if m is None or O[c].hide_render: continue
        C, r = pbox(m); r *= m.matrix_world.to_scale().x; w = m.matrix_world @ C; v = H.matrix_world.translation - cp; T = cp + v * ((w - cp).dot(fw) / v.dot(fw)); d = (T - w).length
        if d > r * .85:
            sh = (T - w).normalized() * (d - r * .6); FIXD.setdefault(m.name, {})[f] = (m.parent.matrix_world @ m.matrix_parent_inverse).inverted().to_3x3() @ sh
            if d > r * 1.15: OFF.setdefault(f'{c} {h}', []).append((f, round(d - r, 3)))
if '--check' in a:
    for k, v in OFF.items(): print('HANDGAP', k, len(v), 'frames', v[0], 'worst', max(x[1] for x in v))
    print('HANDJOIN', 'FAIL' if OFF else 'OK', len(HS), 'hands'); sys.exit(1 if OFF else 0)
if not FIXD: print('HANDJOIN OK nothing to fix'); sys.exit(0)
for n, P in FIXD.items():
    m = O[n]
    for f in range(sc.frame_start, sc.frame_end + 1): m.delta_location = P.get(f, (0, 0, 0)); m.keyframe_insert('delta_location', frame=f)
print('HANDJOIN fixed', {k: (len(v), max(x[1] for x in v)) for k, v in OFF.items()})
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0])
