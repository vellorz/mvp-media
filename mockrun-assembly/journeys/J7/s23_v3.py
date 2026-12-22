"""S23 final (owner 0:59), f1779-1798: key comes out of the lock, goes on the chain at his belt and swings; fist on the hip, other hand behind his back, he faces us, sly look, slow head shake. The approved key turn (f1764-1776) is copied frame by frame; then the key turns back to the slot (f1777-1780), because a key only comes out in line with its slot. S23/v5.blend s23_v3.py OUT"""
import bpy, sys, math
sys.path.insert(0, '/home/user/j78/code'); from armset import *
from mathutils import Matrix, Quaternion
a = sys.argv[sys.argv.index('--') + 1:]; C = 'S23_baker'; bpy.data.objects.remove(O[C + '_finger31'])
for sd in ('1', '-1'):
    for k in ('h3', 'b3', 'b3b'):
        o = O[C + '_' + k + sd]; act = o.animation_data and o.animation_data.action
        for c in [c for c in (act.fcurves if act else []) if c.data_path == 'delta_location']:
            print('DELTA', o.name, max(abs(p.co.y) for p in c.keyframe_points if p.co.x < 1779) if any(p.co.x < 1779 for p in c.keyframe_points) else 'none')
            if k + sd == 'h31': act.fcurves.remove(c)
L = O[C + '_lean']; sc.frame_set(1792); LX = 101.605 - L.matrix_world.translation.x
def body(f): m = L.matrix_world.translation; return Vector((m.x + LX, 1.13, m.z - .611))      # middle of the bean, z measured from the pose at f1792
def belt(f): return body(f) + Vector((.058, -.040, .728))
SH = O['S23_key_shaft']; PV = O['S23_key_pv']; BASE = {}; BW = O['S23_key_bow']; BW.scale = [1.4 * x for x in BW.scale]; BW.location.x = .103 if abs(BW.location.x) > .05 else BW.location.x; BW.location.z = .103 if abs(BW.location.z) > .05 else BW.location.z      # bigger ring: it has to show past his fist while it turns
for f in range(1697, 1780): sc.frame_set(f); BASE[f] = PV.matrix_basis.copy()             # the turn lives in PV's euler keys: switching PV to quaternions without this freezes it
sc.frame_set(1776); H76 = O[C + '_h31'].matrix_world.translation.copy(); sc.frame_set(1763); H0 = O[C + '_h31'].matrix_world.translation.copy(); M0 = SH.matrix_world.copy(); REL = PV.matrix_world.inverted() @ M0; OFF = M0 @ Vector((0, 0, .103)) - H0; Q0 = M0.to_quaternion(); OL = Q0.inverted() @ OFF      # the fist keeps the same spot on the ring all the way to the chain
def hang(f):
    t = theta(f); Z = Vector((-math.sin(t), 0, math.cos(t))); Y = Vector((0, -1, 0)); return Matrix((Y.cross(Z), Y, Z)).transposed().to_quaternion()
OUT = H0 + Vector((.03, -.11, .0)); LINK, NL = .0172, 1; TOP = LINK * NL + .060
def theta(f): return 0 if f < 1788 else .55 * math.exp(-(f - 1788) / 4.5) * math.cos((f - 1788) * math.pi / 3.2)
def bow(f):
    t = theta(f); return belt(f) + Vector((math.sin(t) * TOP, 0, -math.cos(t) * TOP))
def near(f):
    s = O[C + '_ap1'].matrix_world.translation; b = body(f); hip = b + Vector((.112, -.075, .725)); el = b + Vector((.27, -.05, .80))
    at = bow(f) - hang(f) @ OL
    if f <= 1780: h = H76.lerp(H0, e((f - 1776) / 4)); c = s.lerp(h, .5) + Vector((0, 0, -.05))
    elif f <= 1783: h = H0.lerp(OUT, e((f - 1780) / 3)); c = s.lerp(h, .5) + Vector((0, 0, -.05))
    elif f <= 1788: u = e((f - 1783) / 5); h = OUT.lerp(at, u) + Vector((0, 0, -.05 * math.sin(math.pi * u))); c = (s.lerp(OUT, .5) + Vector((0, 0, -.05))).lerp(b + Vector((.16, -.06, .80)), u)
    else: u = e((f - 1788.5) / 4); h = at.lerp(hip, u) + Vector((0, 0, .02 * math.sin(math.pi * u))); c = (b + Vector((.16, -.06, .80))).lerp(el, u)
    return h, c
bend(C, '1', near, W(1776, 1, 1798, 0))
def far(f): b = body(f); return b + Vector((-.06, .085, .665)), b + Vector((-.25, .04, .77 + .008 * math.sin(f * .5)))
bend(C, '-1', far, W(1782, 2, 1798, 0))
# --- key: with the hand from f1780, on the chain from f1788
P = {}
for f in range(1781, 1799):
    sc.frame_set(f); h = O[C + '_h31'].matrix_world.translation.copy(); t = theta(f); u = e((f - 1783) / 5)
    Z = Vector((-math.sin(t), 0, math.cos(t))); Y = Vector((0, -1, 0)); X = Y.cross(Z); Q1 = Matrix((X, Y, Z)).transposed().to_quaternion(); q = Q0.slerp(Q1, u)
    b = h + q @ OL if f < 1788 else bow(f); S = Matrix.Translation(b) @ q.to_matrix().to_4x4() @ Matrix.Translation((0, 0, -.103)); P[f] = (S @ REL.inverted(), PV.parent.matrix_world.copy() @ PV.matrix_parent_inverse)
PV.rotation_mode = 'QUATERNION'; L0 = PV.matrix_basis.copy(); prev = None
B = dict(BASE)
for f in range(1777, 1781):
    u = e((f - 1776) / 4); la, qa, sa = BASE[1776].decompose(); lb, qb, sb = BASE[1763].decompose(); B[f] = Matrix.LocRotScale(la.lerp(lb, u), qa.slerp(qb, u), sa.lerp(sb, u))
for f, (m, p) in P.items(): B[f] = p.inverted() @ m
for f in sorted(B):
    l, q, s = B[f].decompose(); q = q if prev is None or q.dot(prev) >= 0 else -q; prev = q
    PV.location = l; PV.rotation_quaternion = q; PV.scale = s; [PV.keyframe_insert(d, frame=f) for d in ('location', 'rotation_quaternion', 'scale')]
# --- short chain on the belt: hangs empty, swings with him, takes the key
import bmesh
def link(i):
    me = bpy.data.meshes.new('S23_chain%d' % i); bm = bmesh.new(); n, k, r, R1, R2 = 14, 6, .0028, .0072, .0118; V = []
    for a_ in range(n):
        t = 2 * math.pi * a_ / n; ring = []
        for b_ in range(k): g = 2 * math.pi * b_ / k; ring.append(bm.verts.new(((R1 + r * math.cos(g)) * math.cos(t), r * math.sin(g), (R2 + r * math.cos(g)) * math.sin(t))))
        V.append(ring)
    for a_ in range(n):
        for b_ in range(k): bm.faces.new((V[a_][b_], V[(a_ + 1) % n][b_], V[(a_ + 1) % n][(b_ + 1) % k], V[a_][(b_ + 1) % k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free(); me.materials.append(O['S23_key_bow'].data.materials[0]); o = bpy.data.objects.new(me.name, me); twin(o, O['S23_key_bow']); o.rotation_mode = 'XYZ'; return o
LK = [link(i) for i in range(NL + 1)]; vx = 0; ang = 0; last = None
for f in range(sc.frame_start if sc.frame_start > 1690 else 1697, 1799):
    sc.frame_set(f); p = belt(f); ax = 0 if last is None else p.x - last.x; last = p.copy(); vx += -.55 * ang - .22 * vx - 6 * (ax if f < 1788 else 0); ang = max(-.7, min(.7, ang + vx * .5)); t = ang if f < 1786 else ang + (theta(f) - ang) * e((f - 1785) / 3)
    for i, o in enumerate(LK):
        d = LINK * i; o.location = p + Vector((math.sin(t) * d, -.004, -math.cos(t) * d)); o.rotation_euler = (0, -t, 1.57 if i % 2 else 0); o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_euler', frame=f)
h = O[C + '_head']; r = Vector((1, 0, 0))
for f in range(1785, 1799):
    sc.frame_set(f); k = .013 * math.sin((f - 1788) * math.pi / 3.5) * e((f - 1788) / 2) if f >= 1788 else 0
    h.delta_location = h.parent.matrix_world.to_3x3().inverted() @ (r * k); h.keyframe_insert('delta_location', frame=f)
import json
for n in ('bow', 'bit', 'shaft', 'pv'): O['S23_key_' + n].name = 'S23_key_%s_beltchain' % n      # the key that ends on the belt chain
sc['details'] = json.dumps([{'shot': 'S23', 'what': 'key goes on the chain at his belt, swings and settles', 'has': 'S23_chain', 'f0': 1787, 'f1': 1798}])
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('S23V3_OK')
