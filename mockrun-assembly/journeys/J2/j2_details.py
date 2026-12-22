"""j2_details.py : supporting details of the final version (owner's Part 2) + framing after K's j2cam.   bpyrun.py -- X.blend j2_details.py
1 S06-S09: a corner of the recipe sticks out of the monk's collar.   2 S08: a brass apron button pops off in the belly laugh (f630), hits the door
leaf (f635, sound), drops on the step, bounces and lies there; a loose thread stays on the apron. The monk looks, the shop man doesn't notice.
3 lens shift so both men stay whole in the two-shots after j2cam's wider lens. Safe to run twice."""
import bpy, math, json
from mathutils import Vector, Matrix
from bpy_extras.object_utils import world_to_camera_view as W2V
O = bpy.data.objects; sc = bpy.context.scene; M, S = 'S06_monk', 'S06_shopman'; A, B = 467, 748
POP, HIT = 630, 635
for n in ('J2_recipe_lines', 'J2_recipe', 'J2_recipe_ink', 'J2_button', 'J2_button_ink', 'J2_thread'):
    if n in O: bpy.data.objects.remove(O[n])
ink = O[M + '_n3-1'].material_slots[0].material
def mat(n, c, metal=0, rough=.8):
    m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = metal; b.inputs['Roughness'].default_value = rough; return m
def flat(name, pts, y, m, faces=None):
    me = bpy.data.meshes.new(name); me.from_pydata([(x, y, z) for x, z in pts], [], faces or [tuple(range(len(pts)))]); me.materials.append(m); o = O.get(name) or bpy.data.objects.new(name, me)
    for c in O[M + '_spoon'].users_collection: c.objects.link(o)
    return o
def vis(o, on):
    for f in range(A, B + 1): o.hide_render = not on(f); o.keyframe_insert('hide_render', frame=f)
    for c in o.animation_data.action.fcurves:
        if c.data_path == 'hide_render':
            for k in c.keyframe_points: k.interpolation = 'CONSTANT'
# 1 recipe: slanted sheet, its foot ends on the seam of the robe, its top is under the chin
R = [(.012, .262), (.078, .272), (.098, .318), (.088, .352), (.030, .345)]
def grow(P, d):
    c = Vector((sum(p[0] for p in P) / len(P), sum(p[1] for p in P) / len(P))); return [tuple(c + (Vector(p) - c) * (1 + d / (Vector(p) - c).length)) for p in P]
for n, P, y, m in (('J2_recipe_ink', grow(R, .007), -.0055, ink), ('J2_recipe', R, -.0065, mat('J2_paper', (.95, .78, .46)))):
    o = flat(n, P, y, m); o.parent = O[M + '_lean']; o['holds'] = 'worn'
w = flat('J2_recipe_lines', [q for z in (.290, .302) for q in ((.040, z - .0016), (.076, z - .0016 + .004), (.076, z + .0016 + .004), (.040, z + .0016))], -.0072, ink, [(0, 1, 2, 3), (4, 5, 6, 7)]); w.parent = O[M + '_lean']
# 2 button
def disc(r, k=28): return [(r * math.cos(2 * math.pi * i / k), r * math.sin(2 * math.pi * i / k)) for i in range(k)]
b = flat('J2_button', disc(.021), -.004, mat('J2_brass', (.78, .47, .10), 0, .45)); i = flat('J2_button_ink', disc(.028), 0, ink); i.parent = b
hm = O[S + '_n31'].material_slots[0].material; me = b.data; me.materials.append(hm); vs = [tuple(v.co) for v in me.vertices]; fs = [tuple(p.vertices) for p in me.polygons]
for sx in (-.0055, .0055):
    k = len(vs); vs += [(sx * 1.2 + .004 * math.cos(t * math.pi / 5), -.006, .004 * math.sin(t * math.pi / 5)) for t in range(10)]; fs.append(tuple(range(k, k + 10)))
me.clear_geometry(); me.from_pydata(vs, [], fs); me.polygons[1].material_index = me.polygons[2].material_index = 1
LP = Vector((-.036, -.012, .112)); L = O[S + '_lean']; mw = {}
for f in range(549, POP + 1): sc.frame_set(f); mw[f] = L.matrix_world @ Matrix.Translation(LP)
p0 = mw[POP].translation.copy(); rot0 = mw[POP].to_quaternion(); H = Vector((-.10, 2.535, 1.16)); FLOOR = O[S].matrix_world.translation.z + .004; G = 9.8 / 900
from mathutils import Quaternion
def spin(f, a): return rot0 @ Quaternion((0, 1, 0), a) 
T = HIT - POP
for f in range(POP + 1, HIT + 1): u = (f - POP) / T; p = p0.lerp(H, u); p.z += .10 * 4 * u * (1 - u); mw[f] = Matrix.Translation(p) @ spin(f, u * 7).to_matrix().to_4x4()
p = H.copy(); v = Vector((.012, -.0165, .012)); f = HIT; bounces = 0
while f < B:
    f += 1; v.z -= G if bounces <= 3 else 0; p = p + v
    if bounces <= 3 and p.z < FLOOR + .021 and v.z < 0: p.z = FLOOR + .021; v.z *= -.42; v.x *= .6; v.y *= .55; bounces += 1; print('BUTTON_LAND', f, [round(x, 2) for x in p])
    if bounces > 3: v = Vector((0, 0, 0)); p.z = FLOOR + .006
    q = spin(f, 7 + (f - HIT) * .7) if bounces <= 3 else Quaternion((1, 0, 0), math.radians(-78)); mw[f] = Matrix.Translation(p) @ q.to_matrix().to_4x4()
b.rotation_mode = 'QUATERNION'; last = None
for f in sorted(mw):
    l, q, s = mw[f].decompose()
    if last and last.dot(q) < 0: q.negate()
    last = q; b.location, b.rotation_quaternion, b.scale = l, q, s
    for d in ('location', 'rotation_quaternion', 'scale'): b.keyframe_insert(d, frame=f)
for c in b.animation_data.action.fcurves:
    for k in c.keyframe_points: k.interpolation = 'LINEAR'
show = [f for f in range(A, B + 1) if not O[S + '_head'].evaluated_get(bpy.context.evaluated_depsgraph_get()) is None and f >= 550]
for o in (b, i): vis(o, lambda f: f >= 550)
cu = bpy.data.curves.new('J2_thread', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .0022; sp = cu.splines.new('NURBS'); T_ = [(0, 0), (-.010, .008), (-.016, -.004), (-.006, -.012), (-.013, -.024)]; sp.points.add(len(T_) - 1); sp.use_endpoint_u = True
for q, (x, z) in zip(sp.points, T_): q.co = (LP.x + x, -.012, LP.z + z, 1)
cu.materials.append(ink); t = bpy.data.objects.new('J2_thread', cu); [c.objects.link(t) for c in O[S + '_n31'].users_collection]; t.parent = L; vis(t, lambda f: f > POP)
# the monk sees it: wide eyes and a small head turn up at the ring
def swap(ch, view, a, z, card):
    new = O[f'{ch}_d_{card}~{view}']
    for f in range(a, z + 1):
        sc.frame_set(f)
        for o in O:
            if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW'):
                h = o is not new
                if o.hide_render != h: o.hide_render = h; o.keyframe_insert('hide_render', frame=f)
def freeze(ch):      # one key per frame first, so a swap cannot leak past its span
    for o in O:
        if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW') and o.animation_data and o.animation_data.action:
            c = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None)
            if c:
                v = {f: c.evaluate(f) > .5 for f in range(A, B + 1)}
                for f, x in v.items(): c.keyframe_points.insert(f, float(x)).interpolation = 'CONSTANT'
freeze(M); swap(M, 'QR', HIT + 1, HIT + 7, 'startle')
hr = next(c for c in O[M + '_hp'].animation_data.action.fcurves if c.data_path == 'rotation_euler' and c.array_index == 1)
if not sc.get('j2_details'):
    e = lambda f: max(0, 1 - abs(f - (HIT + 4)) / 6); add = {f: hr.evaluate(f) - math.radians(7) * e(f) ** .6 for f in range(HIT - 2, HIT + 11)}
    for f, x in add.items(): hr.keyframe_points.insert(f, x).interpolation = 'LINEAR'
# 3 framing
C = sc.camera; cd = C.data; k = sc.render.resolution_x / sc.render.resolution_y; two = [(562, 578), (590, 640), (690, 748)]; want = {}
sf = next(c for c in cd.animation_data.action.fcurves if c.data_path == 'shift_x')
base = {f: sf.evaluate(f) for f in range(A, B + 1)}
HWID = .185
def span():
    xs = []
    for ch in (M, S):
        q = W2V(sc, C, O[ch + '_hp'].matrix_world @ Vector((0, 0, .08))); e = W2V(sc, C, O[ch + '_hp'].matrix_world @ Vector((.19, 0, .08))); r = abs(e.x - q.x) * HWID / .19; xs += [q.x - r, q.x + r]
    return min(xs), max(xs)
fr = [f for a, z in two for f in range(a, z + 1)]; rr = {}
for f in fr: sc.frame_set(f); lo, hi = span(); rr[f] = min(1, .90 / (hi - lo))
lf = next(c for c in cd.animation_data.action.fcurves if c.data_path == 'lens'); own = {f: lf.evaluate(f) for f in range(A, B + 1)}
wmin = {f: min(rr.get(g, 1) for g in range(f - 5, f + 6)) for f in range(552, B + 1)}
for f in wmin: x = [wmin.get(g, 1) for g in range(f - 5, f + 6)]; lf.keyframe_points.insert(f, own[f] * sum(x) / len(x)).interpolation = 'LINEAR'
lf.update(); m = .045
for it in range(4):
    want = {}
    for f in fr:
        sc.frame_set(f); lo, hi = span(); d = 0
        if hi - lo > 1 - 2 * m: d = .5 - (lo + hi) / 2
        elif lo < m: d = m - lo
        elif hi > 1 - m: d = 1 - m - hi
        want[f] = d
    base = {f: sf.evaluate(f) for f in range(A, B + 1)}; near = lambda g: want.get(g, want[748] if g > 748 else 0)
    for f in range(556, B + 1): sf.keyframe_points.insert(f, base[f] - k * sum(near(g) for g in range(f - 4, f + 5)) / 9).interpolation = 'LINEAR'
    sf.update()
bad = {}
for f in fr: sc.frame_set(f); lo, hi = span(); bad.update({f: (round(lo, 3), round(hi, 3))} if lo < .01 or hi > .99 else {})
print('FRAMING_OK' if not bad else 'FRAMING FAIL', bad)
for n in ('fx_dust', 'fx_dust.001'):      # at full size the specks sit on faces and look like faults
    if n in O: O[n].hide_render = True; O[n].animation_data and [O[n].animation_data.action.fcurves.remove(c) for c in list(O[n].animation_data.action.fcurves) if c.data_path == 'hide_render'] if O[n].animation_data and O[n].animation_data.action else None
sc['details'] = json.dumps([dict(shot='S06', what='recipe corner in the collar, wide sleeves swing late', has='recipe', f0=467, f1=526), dict(shot='S07', what='sleeve slides down as he raises the spoon', has='sleeve', f0=527, f1=582),
    dict(shot='S08', what='apron button pops off, rings on the door', has='button', f0=583, f1=670), dict(shot='S09', what='spoon pulled up the sleeve; loose thread where the button was', has='thread', f0=671, f1=748)])
sc['j2_details'] = 1; print('DETAILS_OK', POP, HIT); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
