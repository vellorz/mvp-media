"""j2_button.py : S08's brass apron button (owner 21:30Z Dec 22: it must spring and pop off).   bpyrun.py -- X.blend j2_button.py
Order: it strains on the apron with each heave, creases pull at the cloth, the thread snaps at the top of the biggest heave (POP), it shoots off as a smear,
clangs into the door ring next to the monk's nose (HIT, the ring rattles, the monk flinches), springs away tumbling, bounces twice and wobbles flat like a coin.
Runs after j2_details.py and before sleeves_j2.py (the monk leans, so his sleeves are drawn after it). Safe to run twice. Change the timing only here."""
import bpy, math, json
from mathutils import Vector, Matrix, Quaternion
O = bpy.data.objects; sc = bpy.context.scene; M, S = 'S06_monk', 'S06_shopman'; A, B = 467, 748
POP, HIT = 612, 615                                   # snap at the top of the heave; 3 frames to the door
R, TH, INK = .031, .006, .0065                        # radius, half thickness, outline
G, UP, KEEP = .034, .18, (.52, .55)                   # cartoon fall per frame^2, rise after the ring, speed kept at each bounce
FLAT = 5                                              # frames from the last landing to dead still
SPIN = (41, 31, 22)                                   # degrees per frame after the ring, bounce 1, bounce 2
STRAIN = [(596, 0), (601, .45), (603, .12), (606, .72), (608, .30), (610, .95), (611, 1)]
LP = Vector((-.036, -.014, .112)); L = O[S + '_lean']
for o in [o for o in O if o.name.startswith(('J2_button', 'J2_thread', 'J2_crease'))]: bpy.data.objects.remove(o)
ink = O[M + '_n3-1'].material_slots[0].material; COL = O[S + '_n31'].users_collection
def mat(n, c, rough=.45):
    m = bpy.data.materials.get(n) or bpy.data.materials.new(n); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = 0; b.inputs['Roughness'].default_value = rough; return m
def hullmat():                                        # outline: only the far side of a slightly bigger shape is drawn
    m = bpy.data.materials.get('J2_hull') or bpy.data.materials.new('J2_hull'); m.use_nodes = True; t = m.node_tree; t.nodes.clear()
    g, mix, tr, em, out = (t.nodes.new('ShaderNode' + n) for n in ('NewGeometry', 'MixShader', 'BsdfTransparent', 'Emission', 'OutputMaterial')); lp = t.nodes.new('ShaderNodeLightPath'); sw = t.nodes.new('ShaderNodeMixShader')
    em.inputs[0].default_value = (.026, .010, .020, 1); t.links.new(g.outputs['Backfacing'], mix.inputs[0]); t.links.new(em.outputs[0], mix.inputs[1]); t.links.new(tr.outputs[0], mix.inputs[2]); t.links.new(lp.outputs['Is Camera Ray'], sw.inputs[0]); t.links.new(tr.outputs[0], sw.inputs[1]); t.links.new(mix.outputs[0], sw.inputs[2]); t.links.new(sw.outputs[0], out.inputs[0]); return m      # it casts no shadow on the brass
def new(name, vs, fs, mats, idx=None):
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); [me.materials.append(m) for m in mats]
    if idx: me.polygons.foreach_set('material_index', idx)
    o = bpy.data.objects.new(name, me); [c.objects.link(o) for c in COL]; return o
def vis(o, on):
    for f in range(A, B + 1): o.hide_render = not on(f); o.keyframe_insert('hide_render', frame=f)
    for c in o.animation_data.action.fcurves:
        for k in c.keyframe_points: k.interpolation = 'CONSTANT'
def ring(r, y, k=32): return [(r * math.cos(2 * math.pi * i / k), y, r * math.sin(2 * math.pi * i / k)) for i in range(k)]
def drum(r, h, flip=False, k=32):
    v = ring(r, -h) + ring(r, h); f = [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, i + k, (i + 1) % k + k, (i + 1) % k) for i in range(k)]
    return v, [tuple(reversed(q)) for q in f] if flip else f
# the button: a brass drum, both faces with a groove, a shine and two holes, so the tumble can be read
v, fs = drum(R, TH); ix = [0] * len(fs)
def add(P, m, F=None): global v, fs, ix; k = len(v); v = v + P; F = F or [tuple(range(len(P)))]; fs = fs + [tuple(k + i for i in q) for q in F]; ix = ix + [m] * len(F)
for s in (-1, 1):
    y = s * (TH + .0006); a, b = ring(R * .74, y), ring(R * .66, y); add(a + b, 1, [(i, (i + 1) % 32, 32 + (i + 1) % 32, 32 + i) for i in range(32)])
    an = [math.radians(105 + 60 * i / 8) for i in range(9)]; add([(R * .93 * math.cos(t), y, R * .93 * math.sin(t)) for t in an] + [(R * .80 * math.cos(t), y, R * .80 * math.sin(t)) for t in reversed(an)], 2)
    for x in (-.0085, .0085): add([(x + .0048 * math.cos(t * math.pi / 6), y, .0048 * math.sin(t * math.pi / 6)) for t in range(12)], 1)
b = new('J2_button', v, fs, [mat('J2_brass', (.80, .46, .07)), ink, mat('J2_shine', (1, .86, .42))], ix)
v, fs = drum(R + INK, TH + INK * .7); h = new('J2_button_ink', v, fs, [hullmat()]); h.data.flip_normals(); h.parent = b
h.data.update(); c0 = h.data.polygons[0]; assert c0.normal.y * c0.center.y < 0, 'outline shape must face inwards'
# where it is on every frame
def strain(f):
    if f <= STRAIN[0][0]: return 0
    for (a, x), (z, y) in zip(STRAIN, STRAIN[1:]):
        if a <= f <= z: u = (f - a) / (z - a); return x + (y - x) * u * u * (3 - 2 * u)
    return 1
def Ry(d): return Matrix.Rotation(math.radians(d), 4, 'Y')
def Rz(d): return Matrix.Rotation(math.radians(d), 4, 'Z')
mw = {}
for f in range(549, POP + 1):
    sc.frame_set(f); s = strain(f); w = 13 * s * math.sin(f * 2.2); z = 1 + .24 * s if f != POP - 1 else 1.0
    mw[f] = L.matrix_world @ Matrix.Translation(LP + Vector((-.004 * s, -.022 * s, .003 * s))) @ Rz(26 * s) @ Ry(w) @ Matrix.Diagonal((z, z, z, 1))
sc.frame_set(POP); p0 = mw[POP].translation.copy(); cam = sc.camera.matrix_world.translation.copy(); KR = O['shop_ring']; rc = KR.matrix_world.translation.copy()
H = Vector((rc.x + .018, rc.y - .030, rc.z - .012)); FLOOR = max((O['shop_step'].matrix_world @ Vector(c)).z for c in O['shop_step'].bound_box)
def smear(p, d, sx, sz):                             # face to the lens, long side along the flight
    n = (p - cam).normalized(); x = (d - n * d.dot(n)).normalized(); z = x.cross(n); return Matrix.Translation(p) @ Matrix((x, n, z)).transposed().to_4x4() @ Matrix.Diagonal((sx, 1, sz, 1))
d = H - p0
for f, u, sx, sz in ((POP, .20, 1.7, .80), (POP + 1, .50, 2.3, .66), (POP + 2, .80, 2.0, .72)): p = p0.lerp(H, u); p.y = p0.y - .02 + (H.y - p0.y + .02) * u ** 3; p.z += .05 * 4 * u * (1 - u); mw[f] = smear(p, d, sx, sz)
mw[HIT] = smear(H, d, .62, 1.30)                      # squashed on the ring
# springs away: true throw and fall, two bounces, then the coin wobble
rest = [Vector((-.045, 2.33)), Vector((.035, 2.32)), Vector((.065, 2.315))]; p = H.copy(); vz = math.sqrt(2 * G * UP); f0 = float(HIT); ang = 0.; lands = []; tilt = lambda th: FLOOR + (R + INK) * math.sin(th) + (TH + INK * .7) * math.cos(th) + .001; low = tilt(math.radians(60))
segs = []
for i in range(3):
    T = (vz + math.sqrt(vz * vz + 2 * G * max(p.z - (low if i < 2 else tilt(math.radians(42))), 0))) / G; e = Vector((*rest[i], low if i < 2 else tilt(math.radians(42)))); segs.append((f0, T, p.copy(), e, vz, ang)); ang += SPIN[i] * T; lands.append(round(f0 + T)); v_ = vz - G * T; f0 += T; p = e
    if i < 2: vz = -v_ * KEEP[i]
ax = Vector((.80, 0, .60)); base = smear(H, d, 1, 1).to_quaternion()
def tumble(a): return base @ Quaternion(ax, math.radians(a))
F = HIT
while F < B:
    F += 1; s = next((s for s in segs if s[0] < F <= s[0] + s[1]), None)
    if s:
        t = F - s[0]; q = s[2].lerp(s[3], t / s[1]); q.z = s[2].z + s[4] * t - .5 * G * t * t; k = 1.0; sp = abs(s[4] - G * t)
        mw[F] = Matrix.Translation(q) @ tumble(s[5] + SPIN[segs.index(s)] * t).to_matrix().to_4x4() @ Matrix.Scale(k, 4); continue
    t = F - segs[-1][0] - segs[-1][1]; th = math.radians(42) * max(0, 1 - t / FLAT) ** 1.3; ph = .9 * t + .09 * t * t       # tilt dies, the wobble runs faster
    n = Vector((math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th))); q = Vector((*rest[2], tilt(th)))
    mw[F] = Matrix.Translation(q) @ Vector((0, -1, 0)).rotation_difference(n).to_matrix().to_4x4()
def bake(o, D, inter='LINEAR'):
    o.rotation_mode = 'QUATERNION'; last = None
    for f in sorted(D):
        l, q, s = D[f].decompose()
        if last and last.dot(q) < 0: q.negate()
        last = q; o.location, o.rotation_quaternion, o.scale = l, q, s
        for k in ('location', 'rotation_quaternion', 'scale'): o.keyframe_insert(k, frame=f)
    for c in o.animation_data.action.fcurves:
        for k in c.keyframe_points: k.interpolation = inter
bake(b, mw); [vis(o, lambda f: f >= 550) for o in (b, h)]
# creases in the apron, longer the harder it pulls
vs, fs = [], []
for a, l in ((8, .040), (-14, .034), (172, .030), (196, .036), (58, .022), (122, .020)):
    u = Vector((math.cos(math.radians(a)), 0, math.sin(math.radians(a)))); n = Vector((-u.z, 0, u.x)); k = len(vs); p1, p2 = u * (R + .010), u * (R + .010 + l); vs += [tuple(p1 + n * .0026), tuple(p1 - n * .0026), tuple(p2)]; fs.append((k, k + 1, k + 2))
c = new('J2_crease', vs, fs, [ink]); c.parent = L; c.location = LP + Vector((0, .003, 0))
for f in range(STRAIN[0][0], POP + 1): s = strain(f); c.scale = (.36 + .69 * s,) * 3; c.keyframe_insert('scale', frame=f)
vis(c, lambda f: STRAIN[0][0] < f < POP)      # at rest they are hidden under the button, so they grow and never blink on
# thread: taut for two frames, then it whips back and curls up
def strand(name, P, r): 
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; sp = cu.splines.new('NURBS'); sp.points.add(len(P) - 1); sp.use_endpoint_u = True
    for q, x in zip(sp.points, P): q.co = (*x, 1)
    cu.materials.append(ink); o = bpy.data.objects.new(name, cu); [k.objects.link(o) for k in COL]; return o
for i, u in ((0, 1.), (1, .55)):
    sc.frame_set(POP + i); a = L.matrix_world @ LP; z = a.lerp(mw[POP + i].translation, u); o = strand('J2_thread_%d' % i, [a, a.lerp(z, .5) + Vector((0, 0, -.004 - .02 * i)), z], .0024); vis(o, lambda f, i=i: f == POP + i)
t = strand('J2_thread', [(0, 0, 0), (-.005, 0, -.007), (-.006, 0, -.015), (-.002, 0, -.024), (-.003, 0, -.033), (-.010, 0, -.039)], .0026); t.parent = L; t.location = LP; vis(t, lambda f: f > POP + 1)
for f in range(POP + 2, B + 1): u = f - POP - 2; e = math.exp(-u / 5); t.rotation_euler = (0, math.radians(55) * e * math.cos(u * 1.5), 0); t.scale = (1 + 1.1 * e * abs(math.cos(u * 1.1)), 1, 1 + .5 * e * math.sin(u * 1.7)); t.keyframe_insert('rotation_euler', frame=f); t.keyframe_insert('scale', frame=f)
# the ring rattles on its nail: swings out from the door, never into it
if 'j2_ring0' not in KR: KR['j2_ring0'] = [x for r in KR.matrix_world for x in r]
r0 = Matrix([KR['j2_ring0'][i * 4:i * 4 + 4] for i in range(4)]); top = r0.translation + Vector((0, 0, .049)); PI = (KR.parent.matrix_world @ KR.matrix_parent_inverse).inverted(); D = {}
for f in range(HIT - 1, HIT + 31): u = f - HIT; a = 0 if u < 0 or u == 30 else 38 * math.exp(-u / 8) * abs(math.cos(u * .95)) * min(1, (u + 1) / 2); D[f] = PI @ Matrix.Translation(top) @ Matrix.Rotation(math.radians(-a), 4, 'X') @ Matrix.Translation(-top) @ r0
bake(KR, D)
# the monk: flinches back from the clang with his whole body, then follows the button down to the step
def swap(ch, view, a, z, card):
    new_ = O[f'{ch}_d_{card}~{view}']
    for f in range(a, z + 1):
        sc.frame_set(f)
        for o in O:
            if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW') and o.hide_render != (o is not new_): o.hide_render = o is not new_; o.keyframe_insert('hide_render', frame=f)
def freeze(ch):      # one key per frame first, so a swap cannot leak past its span
    for o in O:
        if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW') and o.animation_data and o.animation_data.action:
            c = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None)
            if c:
                for f, x in {f: c.evaluate(f) > .5 for f in range(A, B + 1)}.items(): c.keyframe_points.insert(f, float(x)).interpolation = 'CONSTANT'
if not sc.get('j2_button'):
    freeze(M); swap(M, 'QR', HIT, HIT + 9, 'startle')
    L1, L2 = lands[0], lands[1]
    def path(K, f):
        for (a, x), (z, y) in zip(K, K[1:]):
            if a <= f <= z: u = (f - a) / (z - a); return x + (y - x) * u * u * (3 - 2 * u)
        return 0
    HEAD = [(HIT - 1, 0), (HIT + 2, -11), (HIT + 6, -7), (L1, 5), (L1 + 4, 3), (L2, 6), (L2 + 8, 5), (L2 + 18, 0)]; BODY = [(HIT - 1, 0), (HIT + 2, -3.5), (HIT + 7, -2), (L1, 0), (L2 + 16, 0)]
    for n, K in ((M + '_hp', HEAD), (M + '_lean', BODY)):
        c = next(c for c in O[n].animation_data.action.fcurves if c.data_path == 'rotation_euler' and c.array_index == 1); x = {f: c.evaluate(f) + math.radians(path(K, f)) for f in range(K[0][0], K[-1][0] + 1)}
        for f, y in x.items(): c.keyframe_points.insert(f, y).interpolation = 'LINEAR'
        c.update()
sc['j2_button'] = json.dumps(dict(strain=[STRAIN[0][0], POP - 1], pop=POP, hit=HIT, lands=lands, flat=math.ceil(segs[-1][0] + segs[-1][1] + FLAT)))
d_ = json.loads(sc['details']); d_ = [dict(x, what='apron button strains, snaps off, clangs on the door ring, bounces and wobbles flat; the monk flinches') if x['shot'] == 'S08' else x for x in d_]; sc['details'] = json.dumps(d_)
k_ = [x for x in json.loads(sc.get('clip_ok') or '[]') if 'J2_crease' not in x['b']]; k_.append(dict(a='J2_button(_ink)?', b='J2_crease', who='track B', frames='f597-611', why='the creases start under the button and grow out from it; every frame looked at')); sc['clip_ok'] = json.dumps(k_)
print('BUTTON_OK', sc['j2_button']); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
