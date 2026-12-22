"""S24 final (owner 1:02): nothing goes through anything. Replaces s24_sill. X.blend s24_v3.py OUT"""
import bpy, sys, math
sys.path.insert(0, '/home/user/j78/code'); from armset import *
from mathutils import Matrix, Euler
from bpy_extras.object_utils import world_to_camera_view
a = sys.argv[sys.argv.index('--') + 1:]; sc.frame_set(1799)
def mv(o, d): o.matrix_world = Matrix.Translation(d) @ o.matrix_world
def G(p): return [o for o in O if o.name.startswith(p)]
def box(o): V = [o.matrix_world @ v.co for v in o.data.vertices]; return [(min(v[i] for v in V), max(v[i] for v in V)) for i in range(3)]
def fit(o, ax, lo, hi):
    b = box(o)[ax]; k = (hi - lo) / (b[1] - b[0]); S = Matrix.Identity(4); S[ax][ax] = k; S[ax][3] = lo - b[0] * k; o.matrix_world = S @ o.matrix_world; bpy.context.view_layer.update()
# --- table ends at the oven, not inside it; the sill stops beside the table
fit(O['S2_table_top'], 0, 198.452, 199.9); [mv(O[n], (.13, 0, 0)) for n in ('S2_table_leg', 'S2_table_leg.001')]
s = O['S2_oven_sill']; s.animation_data_clear(); s.delta_location = (0, 0, 0); fit(s, 1, 2.745, 3.36)
D_ = O['S2_oven_dome']; me = bpy.data.meshes.new('S24_oven_liner'); IM = D_.matrix_world.inverted()   # the low cut left a face without a material: a black square at the back of the oven
me.from_pydata([IM @ Vector(v) for v in ((197.4, 3.296, .90), (198.275, 3.296, .90), (198.275, 3.296, 1.122), (197.4, 3.296, 1.122))], [], [(0, 1, 2, 3)]); me.materials.append(D_.data.materials[0]); ln = bpy.data.objects.new(me.name, me); twin(ln, D_); ln.parent = D_.parent; ln.matrix_world = D_.matrix_world
# --- cooling rack beside the table, away from the rolling pin
for o in G('S2_cool_') + G('tartspots_S2_cool_'):
    if not (o.parent and o.parent.name.startswith('S2_cool_')): mv(o, (.12, -.26, 0))
# --- rolling pin with handles
rp = O['S2_rollingpin']; mv(rp, (.05, .06, .001)); bpy.context.view_layer.update(); b = box(rp); cy, cz = (sum(b[1]) / 2, sum(b[2]) / 2); ax = Vector((b[0][1] - b[0][0], 0, 0))
import bmesh
for sd in (0, 1):
    me = bpy.data.meshes.new('S24_pin_handle%d' % sd); bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=.013, radius2=.013, depth=.075); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=.0165, matrix=Matrix.Translation((0, 0, .04 if sd else -.04))); bm.to_mesh(me); bm.free()
    h = bpy.data.objects.new(me.name, me); me.materials.append(rp.data.materials[0]); twin(h, rp); L = [rp.matrix_world @ v.co for v in rp.data.vertices]; e0 = [v for v in L if (v.x > b[0][1] - .03 if sd else v.x < b[0][0] + .03)]; c = sum(e0, Vector()) / len(e0); L1 = [v for v in L if (v.x < b[0][0] + .03 if sd else v.x > b[0][1] - .03)]; d = (c - sum(L1, Vector()) / len(L1)).normalized(); h.matrix_world = Matrix.Translation(c + d * .0382) @ (d if sd else -d).to_track_quat('Z', 'Y').to_matrix().to_4x4()
# --- eggs: three lie in the bowl, two beside it on the table
bw = O['S2_bowl.005']; bb = box(bw); bx, by = sum(bb[0]) / 2, sum(bb[1]) / 2
def put(o, x, y, zmin, tilt=0.):
    c = o.matrix_world.translation.copy(); o.matrix_world = Matrix.Translation(c) @ Matrix.Rotation(tilt, 4, 'Y') @ Matrix.Translation(-c) @ o.matrix_world; bpy.context.view_layer.update(); q = box(o); mv(o, (x - sum(q[0]) / 2, y - sum(q[1]) / 2, zmin - q[2][0])); bpy.context.view_layer.update()
E_ = [O['S2_egg']] + [O['S2_egg.00%d' % i] for i in range(1, 5)]
for i, t in enumerate((.5, 2.6, 4.7)): put(E_[i], bx + .031 * math.cos(t), by + .031 * math.sin(t), .934, .5 if i else -.4)
put(E_[3], bx + .128, by - .012, .9105, 1.45); put(E_[4], bx + .175, by + .055, .9105, 1.35)
# --- back wall: half an item of air between everything
for o in G('SPOONCASE_') + G('SPOON_'):
    pass
mv(O['S24_spooncase'], (.25, 0, 0))
X = 199.72; pans = [O['S2_copperpan']] + [O['S2_copperpan.00%d' % i] for i in (1, 2, 3)]; hooks = [O['S2_pan_hook']] + [O['S2_pan_hook.00%d' % i] for i in (1, 2, 3)]
for p, h in zip(pans, hooks):
    q = box(p); w = q[0][1] - q[0][0]; c = (sum(q[0]) / 2, 0, q[2][1]); T = Matrix.Translation(c) @ Matrix.Scale(.72, 4) @ Matrix.Translation((-c[0], 0, -c[2])); T[1][1] = 1; T[1][3] = 0; p.matrix_world = T @ p.matrix_world; mv(p, (X + w * .36 - c[0], 0, 0)); hq = box(h); mv(h, (X + w * .36 - sum(hq[0]) / 2, 0, 0)); X += w * .72 + .115
fit(O['S2_pan_rail'], 0, 199.62, X - .02)
for n in ('S2_sugarcone', 'S2_sugarcone_wrap'): mv(O[n], (.06, 0, 0)); mv(O[n + '.004'], (.05, 0, 0))
# --- tray: straight out over the sill, up over the table edge, then forward; both hands stay on its edge
t = O['S24_tray']; old = {}
for f in range(1839, 1877): sc.frame_set(f); old[f] = t.matrix_world.copy()
K = {1841: (-2.01, 3.0, .945, 0), 1844: (-1.83, 3.0, .958, 0), 1847: (-1.62, 2.985, .975, 0), 1848: (-1.55, 2.95, .968, .0), 1849: (-1.50, 2.90, .966, .03), 1851: (-1.45, 2.78, .985, .12), 1854: (-1.45, 2.68, 1.016, .27), 1858: (-1.45, 2.655, 1.012, .29), 1876: (-1.45, 2.65, 1.016, .30)}   # low, a small dip when the shelf no longer carries it
for c in t.animation_data.action.fcurves:
    for k in [k for k in reversed(c.keyframe_points) if k.co.x > 1840]: c.keyframe_points.remove(k)
for f, (x, y, z, r) in K.items():
    t.location = (x, y, z); t.rotation_euler = (r, 0, 0); t.keyframe_insert('location', frame=f); t.keyframe_insert('rotation_euler', frame=f)
new = {}
for f in old: sc.frame_set(f); new[f] = t.matrix_world.copy()
for sd in ('1', '-1'):
    H = {}
    for f in old: sc.frame_set(f); H[f] = O['S24_baker2_h3' + sd].matrix_world.translation.copy()
    shift('S24_baker2', sd, lambda f: (new[f] @ old[f].inverted() @ H[f] - H[f]) if f > 1841 else (0, 0, 0), 1840, 1876)
O['S24_baker1'].delta_location.z += .07      # he stands taller at the table, so his arms are seen above the tins
# --- middle baker: one hand holds the tins from the side, the other presses the dough: it domes up, the hand flattens it and stops on it
C = 'S24_baker1'; R = .030; TOP = .949
def tin(i): q = box(O['S2_tin_cup' + ('.00%d' % i if i else '')]); return sum(q[0]) / 2, sum(q[1]) / 2
sc.frame_set(1799); PR = [(1795, 0), (1803, 4), (1811, 6), (1819, 5), (1831, 7), (1839, 2)]; T_ = {i: tin(i) for i in range(8)}; REST = Vector((199.437, 2.655, .91 + R))
def press(f):
    if f >= 1839: u = e((f - 1840) / 6); p = Vector((*T_[2], TOP + R)); return p.lerp(REST, u) + Vector((0, 0, .075 * math.sin(math.pi * u)))
    for (f0, i), (f1, j) in zip(PR, PR[1:]):
        if f0 <= f <= f1: n = f1 - f0; u = e((f - f0 - 1.5) / max(1, n - 3)); return Vector((*T_[i], TOP + R)).lerp(Vector((*T_[j], TOP + R)), u) + Vector((0, 0, .062 * math.sin(math.pi * u)))
for sd in ('1', '-1'):
    for k in ('h3', 'b3', 'b3b'):
        o = O['%s_%s%s' % (C, k, sd)]
        if o.animation_data and o.animation_data.action:
            for c in [c for c in o.animation_data.action.fcurves if c.data_path == 'delta_location']: assert max(abs(k.co.y) for k in c.keyframe_points) < 1e-4, o.name; o.animation_data.action.fcurves.remove(c)
hx = box(O['S2_tin_cup'])[0][0]
def pressarm(f):                                                                      # elbow out to his side and up: over the tins, never folded under his chin
    s = O[C + '_ap1'].matrix_world.translation; h = Vector(press(f)); return h, s.lerp(h, .45) + Vector((.24, 0, .03))
bend(C, '1', pressarm, W(1799, 0, 1876, 0)); pose(C, '-1', lambda f: (hx - R - .003, 2.595, .962), W(1799, 0, 1876, 0), -.13)
DT = [O['S2_tin_dough_top' + ('.00%d' % i if i else '')] for i in range(8)]; HH = {}
for f in range(1799, 1877): sc.frame_set(f); HH[f] = O[C + '_h31'].matrix_world.translation.copy()
for i, d in enumerate(DT):
    b0 = box(d)[2]; h0 = b0[1] - b0[0]; s0 = d.scale.z; z0 = d.location.z; k = 1.9       # a dome that never gets higher than the underside of his fist, and only half comes back
    for f in range(1799, 1877):
        near = math.hypot(HH[f].x - T_[i][0], HH[f].y - T_[i][1]) < .036 + R; room = (HH[f].z - R - .002 - b0[0]) / h0 if near else 9
        if room < k: k = max(1., room)
        d.scale.z = s0 * k; d.location.z = z0 + h0 / 2 * (k - 1); d.keyframe_insert('scale', frame=f); d.keyframe_insert('location', frame=f)
shift('S24_baker2', '1', lambda f: (0, 0, .038 * math.sin(math.pi * max(0, min(1, (f - 1831) / 8)))), 1830, 1839)
# --- every baker wears his work: custard handprint on the tall hat, flour on the hair, batter on a cheek
def pin(card, f, px, py):
    """local x, z on the card under the picture point (fractions, y from the top)"""
    sc.frame_set(f); cm = O['cam_S24']; fr = [cm.matrix_world @ v for v in cm.data.view_frame(scene=sc)]; p = fr[3] + (fr[0] - fr[3]) * px + (fr[2] - fr[3]) * py; o = cm.matrix_world.translation; Q = card.matrix_world.inverted(); q0 = Q @ o; q1 = Q @ p; k = -q0.y / (q1.y - q0.y); r = q0.lerp(q1, k); print('PIN', card.name, [round(x, 3) for x in r], 'cam side y', round(q0.y, 2)); return (r.x, r.z), (-1 if q0.y < 0 else 1)
sc.render.resolution_x, sc.render.resolution_y = 1080, 1920
def patch(n, card, polys, rgb, px, py, size, rot=0.): at, sg = pin(card, 1812, px, py); return flat(n, polys, rgb, card, at, size, .02 * sg, rot=rot)
Y = lambda v: (.38 * 1920 + v) / 1920
patch('S24_print_hat', O['S24_baker1_hat_F'], HANDPRINT, (.62, .27, .04), 598 / 1080, Y(119), .050, -.25)
FL = [disc2(-.34, -.06, .10, .46, .35), disc2(0, .06, .11, .56, .35), disc2(.34, -.02, .10, .44, .35)]      # three floury finger strokes: he wiped his brow
vis2 = [o for o in O if o.name.startswith('S24_baker2_d_sigh~QL') and 'SHW' not in o.name][0]; patch('S24_flour_hair', vis2, FL, (.86, .82, .74), 215 / 1080, Y(82), .050, .2)
for m in {m for o in O if o.type == 'MESH' and 'egg' in o.name.lower() for m in o.data.materials if m}:       # brown eggs: the pale ones and the dough looked the same
    m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.50, .22, .09, 1); print('EGG', m.name)
import json
sc['details'] = json.dumps([{'shot': 'S24', 'what': 'flour on each baker; his own handprint on the hat', 'has': x, 'f0': 1799, 'f1': 1836} for x in ('S24_print_hat', 'S24_flour_hair')])
bpy.ops.wm.save_as_mainfile(filepath=a[0]); print('S24V3_OK')
