"""s23_rest.py (track M, owner Dec 22 19:13Z, 0:59 "his hands and arms are in an awkward position ... the way Rick would"; Rick 24 f1112).
S23 after the key turn (turn itself, to f1776, untouched): he pulls the key straight out of the lock, clips it on a short chain at his belt where it swings
and settles, then that hand rests on his hip while the other lies flat on the locked door and pats it.
  python bpyrun.py -- S23_v2.blend s23_rest.py CONTACTS_IN.json CONTACTS_OUT.json OUT.blend"""
import bpy, sys, json, math
from mathutils import Vector, Matrix
CI, CO_, OUT = sys.argv[sys.argv.index('--') + 1:][:3]; C = 'S23_baker'
O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = 1697, 1798; T0, PULL, CLIP, HIP = 1777, 1780, 1785, 1790; GLOW = .55
def e(u): u = max(0., min(1., u)); return u * u * (3 - 2 * u)
def ln(f, a, b): return e((f - a) / (b - a))
PV = O['S23_key_pv']; BOW = O['S23_key_bow']; LEAN = O[C + '_lean']
arm = {s: [O['%s_%s%s' % (C, k, s)] for k in ('ap', 'b3', 'b3b', 'h3')] for s in ('1', '-1')}
for s in arm:
    for o in arm[s][1:]:
        act = o.animation_data and o.animation_data.action
        for c in [c for c in (act.fcurves if act else []) if c.data_path == 'delta_location']: act.fcurves.remove(c)
        o.delta_location = (0, 0, 0)
sc.frame_set(T0); K0 = PV.matrix_world.copy(); b = [BOW.matrix_world @ Vector(c) for c in BOW.bound_box]; bow0 = sum(b, Vector()) / 8; BO = K0.inverted() @ bow0; HK = arm['1'][3].matrix_world.translation - bow0
R0 = K0.to_quaternion(); R1 = (Matrix.Rotation(-math.pi / 2, 3, 'X') @ R0.to_matrix()).to_quaternion(); LOCK = bow0.copy()
# --- chain on the belt: four links hanging from a point fixed to the leaning body ---
sc.frame_set(CLIP); BELT = LEAN.matrix_world.inverted() @ Vector((LEAN.matrix_world.translation.x + .045, 1.055, .735)); NL, PITCH = 4, .0155
def belt(): return LEAN.matrix_world @ BELT
mat = BOW.material_slots[0].material; B0 = next(n for n in mat.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); print('KEYMAT', mat.name, mat.users, B0.inputs['Base Color'].default_value[:], B0.inputs['Metallic'].default_value)
def gold(m, lit):
    n = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'); n.inputs['Emission Color'].default_value = (.95, .52, .06, 1); q = n.inputs['Emission Strength']
    for f, v in lit: q.default_value = v; q.keyframe_insert('default_value', frame=f)
cm = mat.copy(); cm.name = 'S23_beltchain_gold'; gold(cm, [(F0, GLOW)]); km = mat.copy(); km.name = 'S23_key_gold'; gold(km, [(F0, 0), (PULL, 0), (CLIP - 1, GLOW)])   # metal is almost black in front of the apron in this dark room; the key stays as it was until it leaves the lock
for o in (PV.children_recursive):
    if o.type == 'MESH' and o.material_slots and o.material_slots[0].material == mat: o.material_slots[0].material = km
mat = cm; links = []
for i in range(NL):
    bpy.ops.mesh.primitive_torus_add(major_radius=.0105, minor_radius=.0032, major_segments=20, minor_segments=8); o = bpy.context.object; o.name = 'S23_beltchain%d' % i; o.data.materials.append(mat)
    for c in list(o.users_collection): c.objects.unlink(o)
    for c in BOW.users_collection: c.objects.link(o)
    o.rotation_mode = 'QUATERNION'; links.append(o)
# swing: a damped pendulum pushed by the belt's own sideways moves, and by the key when it is let go
xs = {}
for f in range(F0, F1 + 1): sc.frame_set(f); xs[f] = belt().x
th, om, W, D = 0., 0., 2 * math.pi / 11, .13; ang = {}
for f in range(F0, F1 + 1):
    ac = xs.get(f + 1, xs[f]) - 2 * xs[f] + xs.get(f - 1, xs[f]) if f > F0 else 0
    if f == CLIP: th, om = .42, .02
    om += -W * W * th - D * om - ac / .09; th = max(-.6, min(.6, th + om)); ang[f] = th
def hang(p, a, d): return p + Vector((math.sin(a) * d, 0, -math.cos(a) * d))
rec = []; keyrec = {}
for f in range(F0, F1 + 1):
    sc.frame_set(f); p = belt(); a = ang[f]
    for i, o in enumerate(links):
        o.location = hang(p, a, i * PITCH + .006); o.rotation_quaternion = (Matrix.Rotation(-a, 3, 'Y') @ Matrix.Rotation(math.pi / 2, 3, 'X') @ Matrix.Rotation(math.radians(20 if i % 2 else 68), 3, 'Z' if 0 else 'Y')).to_quaternion()
        o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion', frame=f)
    if f < T0: continue
    end = hang(p, a, NL * PITCH + .030); pulled = LOCK + Vector((.03, -.135, .012)); clip = p + Vector((0, -.004, -(NL * PITCH + .030)))
    u, v, h = ln(f, T0, PULL), ln(f, PULL, CLIP), ln(f, CLIP + 1, HIP)
    bow = LOCK.lerp(pulled, u).lerp(clip, v) + Vector((.02, -.02, -.045)) * math.sin(math.pi * v) if f < CLIP else end
    q = R0.slerp(R1, v) if f < CLIP else (Matrix.Rotation(-a, 3, 'Y') @ R1.to_matrix()).to_quaternion()
    M = q.to_matrix().to_4x4(); M.translation = bow - M @ BO; keyrec[f] = M
    s = arm['1'][0].matrix_world.translation.copy(); hip = LEAN.matrix_world.translation + Vector((.112, -.075, .098)); H = (bow if f <= CLIP else clip) + HK * (1 - v) + Vector((0, -.012, 0)) * v
    H = H.lerp(hip, h) + Vector((.05, -.01, 0)) * math.sin(math.pi * h)
    E1 = s.lerp(H, .36) + Vector((0, 0, -.045)); E2 = s.lerp(H, .70) + Vector((0, 0, -.04)); g = max(h, .55 * v)
    E1 = E1.lerp(s + Vector((.098, -.01, -.062)), g); E2 = E2.lerp(s + Vector((.135, -.01, -.155)), g); w = ln(f, T0, T0 + 2) if f < T0 + 2 else 1
    rec += [(o, f, t, w) for o, t in zip(arm['1'][1:], (E1, E2, H))]
    s = arm['-1'][0].matrix_world.translation.copy(); pat = sum(max(0, 1 - abs(f - k) / 1.6) for k in (1791.5, 1795.5)); H = Vector((101.285, 1.262, .775)) + Vector((.012, -.05, .012)) * pat; w = ln(f, 1779, 1784)
    rec += [(o, f, t, w) for o, t in zip(arm['-1'][1:], (s.lerp(H, .36) + Vector((0, 0, -.045)), s.lerp(H, .70) + Vector((0, 0, -.04)), H))]
out = []
for o, f, t, w in rec: sc.frame_set(f); I = o.parent.matrix_world.inverted(); out.append((o, f, (I @ t - I @ o.matrix_world.translation) * w))
for o, f, d in out: o.delta_location = d; o.keyframe_insert('delta_location', frame=f)
for c in [c for c in PV.animation_data.action.fcurves if c.data_path == 'rotation_euler']:
    for p in [p for p in c.keyframe_points if p.co.x > T0]: c.keyframe_points.remove(p, fast=True)
prev = None
for f, M in sorted(keyrec.items()):
    sc.frame_set(f); L = (PV.parent.matrix_world @ PV.matrix_parent_inverse).inverted() @ M; prev = L.to_euler(PV.rotation_mode, prev) if prev else L.to_euler(PV.rotation_mode, PV.rotation_euler)
    PV.location, PV.rotation_euler = L.translation, prev; PV.keyframe_insert('location', frame=f); PV.keyframe_insert('rotation_euler', frame=f)
J = [c for c in json.load(open(CI)) if c['grab'] < 1780]          # the two old end poses go
c0 = dict(shot='S23', char=C, world=True)
for c in J:
    if c['prop'] == 'S23_key_bow': c['release'] = CLIP; c.pop('hw', None)
J += [dict(c0, hand='h31', prop=C + '_lean', grab=HIP, release=F1, kind='hold', present=True), dict(c0, hand='h3-1', prop='S23_private_door', grab=1786, release=F1, kind='pat', present=True)]
json.dump(J, open(CO_, 'w'), indent=1); sc.frame_set(F0); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('S23_REST_OK')
