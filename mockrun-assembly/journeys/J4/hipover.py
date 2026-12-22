"""hipover.py (J4, owner 0:32 + 0:34): a standing person's body bends at the hips and its lower end never leaves the legs.
The acting keys slid the whole bean sideways off standing legs. Here every sideways shift of the body becomes a bend round the hip point: the head goes
where the acting wanted it (at most MAX), the bottom of the bean stays over the feet. Walks are left alone (their legs follow the body).
  bpyrun.py -- X.blend hipover.py --check | OUT.blend     env HZ hip height .47, MAX head shift .11 (rig units), TOL .035
HIPOVER FAIL lists people whose bean bottom is more than TOL off the middle of the hips on a frame where standing legs are drawn."""
import bpy, sys, os, math
from mathutils import Vector, Matrix, Euler
a = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; E = lambda k, d: float(os.environ.get(k, d))
HZ, MAX, TOL, ZT = E('HZ', .47), E('MAX', .11), E('TOL', .035), 1.0; CAP = dict((q.split('=')[0], float(q.split('=')[1])) for q in os.environ.get('CAPS', 'S13_shopman=.05 S13_monk=.06').split()); CHECK = '--check' in a;      # tray in arm's reach: Rick keeps the body upright and only the arm moves (Q25)
bad = {}; done = {}
def hid(o):
    c = o.animation_data.action.fcurves.find('hide_render') if o.animation_data and o.animation_data.action else None
    return (lambda f: c.evaluate(f) > .5) if c else (lambda f, v=o.hide_render: v)
import re
for r in [o for o in O if o.get('chr') == o.name]:
    L = O.get(r.name + '_lean'); W = O.get(r.name + '_whole') or r
    legs = [hid(o) for o in O if re.fullmatch(re.escape(r.name) + r'_body_blegs(_st\d+)?', o.name)]
    if not L or not legs: continue
    fr = [f for f in range(sc.frame_start, sc.frame_end + 1) if any(not h(f) for h in legs)]
    if not fr: continue
    new = {}; P0 = L.matrix_parent_inverse.copy(); rest = Vector((0, 0, L.get('hip_rest_z', .627)))
    for f in fr:
        sc.frame_set(f); M = W.matrix_world.inverted() @ L.matrix_world      # body in the frame of the feet
        s = M.to_scale().z; R = M.to_quaternion(); at = lambda z: M.translation + R @ (Vector((0, 0, z - rest.z)) * s)
        b, t = at(HZ), at(ZT)
        if abs(b.x) > TOL: bad.setdefault(r.name, []).append((f, round(b.x, 3)))
        mx = CAP.get(r.name, MAX); tx = max(-mx, min(mx, t.x)); ry = math.asin(max(-.5, min(.5, tx / (ZT - HZ)))); e = R.to_euler('XYZ'); R2 = Euler((max(-.08, min(.08, e.x)), ry, 0), 'XYZ').to_quaternion()
        p = Vector((0, max(-.05, min(.05, M.translation.y)), HZ + (b.z - HZ))) + R2 @ (Vector((0, 0, rest.z - HZ)) * s)
        new[f] = (p, R2)
    if CHECK: continue
    Bm = {}
    for f, (p, q) in new.items():
        sc.frame_set(f); par = L.parent.matrix_world @ L.matrix_parent_inverse; T = W.matrix_world @ Matrix.LocRotScale(p, q, None); m = par.inverted() @ T; Bm[f] = m
    L.rotation_mode = 'XYZ'; keep = {}
    A = L.animation_data.action; F = {(k, i): A.fcurves.find(k, index=i) for k in ('location', 'rotation_euler') for i in range(3)}
    for f in range(sc.frame_start, sc.frame_end + 1): keep[f] = {k: (c.evaluate(f) if c else getattr(L, k[0])[k[1]]) for k, c in F.items()}
    for f, m in Bm.items():
        l, e = m.to_translation(), m.to_euler('XYZ')
        for i in range(3): keep[f][('location', i)] = l[i]; keep[f][('rotation_euler', i)] = e[i]
    for k, c in F.items():
        if c: A.fcurves.remove(c)
        c = A.fcurves.new(k[0], index=k[1]); c.keyframe_points.add(len(keep))
        for kp, f in zip(c.keyframe_points, sorted(keep)): kp.co = (f, keep[f][k]); kp.interpolation = 'LINEAR'
        c.update()
    done[r.name] = len(fr)
for k, v in bad.items(): w = max(v, key=lambda q: abs(q[1])); print('  HIPOFF', k, len(v), 'frames f%d-%d worst f%d %.3f' % (v[0][0], v[-1][0], *w))
if CHECK: print('HIPOVER', 'FAIL' if bad else 'OK', len(bad), 'people'); sys.exit(0)
bpy.context.scene.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('HIPOVER_OK', done)
