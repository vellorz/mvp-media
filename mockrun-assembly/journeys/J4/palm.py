"""palm.py (J4): bpyrun.py -- IN.blend palm.py OUT.blend PROP=CHAR:HAND [PROP=CHAR:HAND ..] : a small thing held in the hand sits on the painted mitten on every frame.
The arm step turns the mitten card with the forearm, so its painted hand moves up to 6 cm around the hand point; a prop hung on the hand point with one fixed offset floats beside it.
Keeps the CHILD_OF link and keys the prop's own offset. Run after the limb step.
  -- x --check   : HANDJOIN FAIL lists hands that float past the end of their arm"""
import bpy, sys, os, numpy as np
import math
from mathutils import Vector, Quaternion
sys.path[:0] = [os.environ.get('MOTION', '/home/user/w/8no9kp_m3/mockrun/motion')]; import beancard
a = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; PB = {}; SW = {}; TILT = float(os.environ.get('TILT', 38))      # the top of the tart leans to the camera: custard and burnt spots show, not only the pale side
CRUST = (0.58, 0.29, 0.08, 1)      # baked brown; the pale crust vanished in front of the cream door frame
for m in bpy.data.materials:
    if m.name.startswith('J4_pastry') and m.use_nodes:
        for n in m.node_tree.nodes:
            for i in n.inputs:
                if i.type == 'RGBA' and not i.is_linked and i.name in ('Base Color', 'Color') and n.type in ('BSDF_PRINCIPLED', 'EMISSION', 'BSDF_DIFFUSE'): i.default_value = CRUST; print('PALM crust', m.name, n.type)
def pbox(o):
    if o.name not in PB:
        im = beancard.image_of(o); vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs)
        ys, xs = np.nonzero(beancard.raw(im)[:, :, 3] > .5); w, h = im.size
        X = [x0 + (x1 - x0) * q for q in (xs.min() / w, (xs.max() + 1) / w)]; Z = [z0 + (z1 - z0) * q for q in (ys.min() / h, (ys.max() + 1) / h)]
        PB[o.name] = Vector((sum(X) / 2, 0, sum(Z) / 2)), min(X[1] - X[0], Z[1] - Z[0]) / 2
    return PB[o.name]
CAMS = sorted([k for k in sc.timeline_markers if k.camera], key=lambda k: -k.frame)
def camof(f): return next((k.camera for k in CAMS if k.frame <= f), sc.camera)
# 1. every hand sits on the end of its arm: the arm curve stops at the wrist point, the painted mitten may lie up to 4 cm past it (a gap when the forearm points on). Seen from the camera, per frame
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
for n, P in FIXD.items():
    m = O[n]
    for f in range(sc.frame_start, sc.frame_end + 1): m.delta_location = P.get(f, (0, 0, 0)); m.keyframe_insert('delta_location', frame=f)
print('HANDJOIN fixed', {k: (len(v), max(x[1] for x in v)) for k, v in OFF.items()})
# 2. small props on the palm
for q in [x for x in a[1:] if '=' in x]:
    pn, ch = q.split('=', 1); c, h, *mode = ch.split(':'); p = O.get(pn); H = O.get(f'{c}_{h}'); mode = mode[0] if mode else 'palm'      # hang=.2: hangs under the fist from its local z .2 and swings; grip: a stick goes through the fist
    if not p or not H: print('PALM skip', q); continue
    ms = [m for m in H.children_recursive if m.type == 'MESH' and not m.name.endswith('_SHW')]; P = {}; R = {}
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); m = next((x for x in ms if not x.hide_render), None)
        if p.hide_render or not m: continue
        C, r = pbox(m); w = m.matrix_world @ C; cam = camof(f)
        if mode != 'palm':
            CM = cam.matrix_world.to_3x3(); to = (cam.matrix_world.translation - w).normalized(); fwd = CM @ Vector((0, 0, 1)); yaw = Quaternion((0, 0, 1), math.atan2(fwd.x, -fwd.y))
            if mode.startswith('hang'):
                top = float(mode.split('=')[1]) if '=' in mode else .2; root = O[c]
                if f == sc.frame_start or 'px' not in SW: SW.update(px=root.matrix_world.translation.copy(), a=0.0, v=0.0)
                x_ = root.matrix_world.translation.copy(); sp = min(1, (x_ - SW['px']).length / .02); SW['px'] = x_; goal = .16 * sp * math.sin(2 * math.pi * f / 20)
                SW['v'] = .72 * SW['v'] + .22 * (goal - SW['a']); SW['a'] += SW['v']; Q = Quaternion(fwd, SW['a']) @ yaw; P[f] = H.matrix_world.inverted() @ (w + to * .11 - Q @ Vector((0, 0, top)))
            else: Q = Quaternion(fwd, math.radians(-14)) @ yaw; P[f] = H.matrix_world.inverted() @ (w - to * .010 - Q @ Vector((0, 0, .03)))
            R[f] = (H.matrix_world.to_quaternion().inverted() @ Q).to_euler('XYZ', R[max(R)]) if R else (H.matrix_world.to_quaternion().inverted() @ Q).to_euler(); continue
        rt = cam.matrix_world.to_3x3() @ Vector((1, 0, 0)); R[f] = (H.matrix_world.to_quaternion().inverted() @ Quaternion(rt, math.radians(TILT))).to_euler()
        up = cam.matrix_world.to_3x3() @ Vector((0, 1, 0)); to = (cam.matrix_world.translation - w).normalized(); P[f] = H.matrix_world.inverted() @ (w + up * r * .75 + to * .012)
    fr = sorted(P)
    if not fr: print('PALM never seen', q); continue
    if p.animation_data and p.animation_data.action:
        for k in [k for k in p.animation_data.action.fcurves if k.data_path in ('location', 'rotation_euler')]: p.animation_data.action.fcurves.remove(k)
    p.rotation_mode = 'XYZ'
    for f in fr: p.location = P[f]; p.rotation_euler = R[f]; p.keyframe_insert('location', frame=f); p.keyframe_insert('rotation_euler', frame=f)
    print('PALM', q, fr[0], fr[-1], 'offset', [round(v, 3) for v in P[fr[0]]], 'to', [round(v, 3) for v in P[fr[-1]]])
sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('PALM_OK')
