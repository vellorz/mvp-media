"""standsocket.py: IN.blend standsocket.py OUT.blend   |  IN.blend standsocket.py x --check
hipsocket.py looks at walking and acting legs (curves). STANDING legs are one painted card; when the coat leans, the tops of that card can come 1 mm in FRONT of the coat
and show as black dots in the shirt that come and go (S14 boy f1117-1120, J4 Dec 22; owner: "holes from which the legs come out ... don't stay consistent").
Every frame, along the lens ray: each leg top must lie at least MINB behind the coat card. Fix: push the leg card straight back from the lens."""
import bpy, sys, re, os, numpy as np
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as wcv
sys.path[:0] = [os.environ.get('MOTION', '/home/user/w/8no9kp_m3/mockrun/motion')]; import beancard
A = sys.argv[sys.argv.index('--') + 1:]; CK = '--check' in A; O = bpy.data.objects; sc = bpy.context.scene; R = range(sc.frame_start, sc.frame_end + 1); MINB, PUT = .002, .014
CAMS = sorted([k for k in sc.timeline_markers if k.camera], key=lambda k: -k.frame); camof = lambda f: next((k.camera for k in CAMS if k.frame <= f), sc.camera)
def vis(o):
    c = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render'); return {f for f in R if not (c.evaluate(f) > .5 if c else o.hide_render)}
def tops(o):      # points down both legs, from the highest painted row on, in the card's own space
    a = beancard.raw(beancard.image_of(o))[:, :, 3] > .5; h, w = a.shape; vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs); y = sum(v.y for v in vs) / len(vs)
    ys = np.nonzero(a.any(1))[0]; y0, y1 = ys.min(), ys.max(); P = []
    for t in (0, .03, .07, .12, .18, .25):
        r = int(y1 - t * (y1 - y0)); xs = np.nonzero(a[r])[0]
        if len(xs): P += [Vector((x0 + (x1 - x0) * x / w, y, z0 + (z1 - z0) * r / h)) for x in (xs.min(), xs.mean(), xs.max())]
    return P
bad, moved = {}, 0
for r in [o for o in O if o.get('chr') == o.name]:
    L = [(o, vis(o), tops(o)) for o in O if o.type == 'MESH' and re.fullmatch(re.escape(r.name) + r'_body_blegs(_st\d+)?', o.name)]; B = [(o, vis(o)) for o in O if o.type == 'MESH' and re.fullmatch(re.escape(r.name) + r'_btop(_y[+-]\d+)?', o.name)]
    need = {o.name: {} for o, _, _ in L}
    for f in sorted(set().union(*[v for _, v, _ in L] or [set()])):
        sc.frame_set(f); cm = camof(f).matrix_world; cp = cm.translation; fw = -(cm.to_3x3() @ Vector((0, 0, 1)))
        for o, v, P in L:
            if f not in v: continue
            for b, bv in B:
                if f not in bv: continue
                mw = b.matrix_world; co = [mw @ q.co for q in b.data.vertices[:]]; n = (mw.to_3x3() @ b.data.polygons[0].normal).normalized(); inv = mw.inverted(); xs = [q.co.x for q in b.data.vertices]; zs = [q.co.z for q in b.data.vertices]
                for p in P:
                    w = o.matrix_world @ p; sv = wcv(sc, camof(f), w)
                    if not (sv.z > 0 and -.1 < sv.x < 1.1 and -.1 < sv.y < 1.1): continue      # out of the picture
                    d = (w - cp).normalized(); den = d.dot(n)
                    if abs(den) < 1e-4: continue
                    h = cp + d * ((co[0] - cp).dot(n) / den); l = inv @ h
                    if min(xs) < l.x < max(xs) and min(zs) < l.z < max(zs):
                        gap = (w - cp).dot(fw) - (h - cp).dot(fw)
                        if gap < MINB: need[o.name][f] = max(need[o.name].get(f, 0), PUT - gap)
        if not CK:
            pass
    for n_, d in need.items():
        if d: bad[n_] = (min(d), max(d), len(d), round(max(d.values()) - PUT, 4))
        if d and not CK:
            o = O[n_]; V = next(v for q, v, _ in L if q is o); mx = max(d.values())
            if mx > .06: print('STANDSOCKET leaves', n_, 'needs', round(mx, 3)); continue
            for f in sorted(V):      # one constant push for the whole stay: nothing jumps
                sc.frame_set(f); cm = camof(f).matrix_world; fw = -(cm.to_3x3() @ Vector((0, 0, 1))); fw.z = 0; o.delta_location = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted().to_3x3() @ (fw.normalized() * mx) if o.parent else fw * mx; o.keyframe_insert('delta_location', frame=f)
            moved += 1
for k, v in bad.items(): print('STANDSOCKET', k, 'f%d-%d %d frames, leg tops %.4f m in front' % v)
print('STANDSOCKET', 'FAIL' if bad else 'OK', len(bad), 'leg cards'); 
if not CK: sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('STANDSOCKET_FIXED', moved)
