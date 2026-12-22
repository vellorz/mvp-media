"""act_soldiers.py (J1, owner notes of Dec 22): the two soldiers, the gate, the key and the lock, posed by hand for S01-S02.
Push: side-on, legs braced behind them, near hand flat on the wood, far arm hidden; doors move only with the hands and slam at f60; caps jump and
land crooked. Key: a key-shaped key whose bit is the shape of the slot and slightly smaller; it goes in straight, turns a quarter, comes out in
the hand. Then two different exits: L dusts his hands and marches, R tosses the key and strolls, arms swinging against the legs.
  bpyrun.py -- IN.blend act_soldiers.py KIT BARE_HEADS_DIR OUT.blend      (after j1cam.py + travel.py, before act_monk.py)"""
import bpy, sys, os, math, json
from mathutils import Vector, Matrix, Quaternion
HERE = '/home/user/w/9j1jvm/mockrun-assembly/journeys/J1' if not os.path.exists(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])), 'actlib.py')) else os.path.dirname(os.path.abspath(sys.argv[0]))
sys.path.insert(0, os.environ.get('J1DIR', HERE)); from actlib import *
a = [x for x in sys.argv[1:] if x != '--']; KIT, FD, OUT = a[:3]
F0, F1, END = 0, 467, 261; FR = list(range(F0, F1 + 1)); cam = O['cam_S01']; ease = lambda u: (lambda u: u * u * (3 - 2 * u))(max(0., min(1., u)))
P38, SLAM = 38, 60
# ---- S02 f215-260: another monastery by the sea is boarded up (set: track S, coast.py). The left soldier's rig plays that soldier
COAST = a[3] if len(a) > 3 else None; C0, C1 = 215, 261
if COAST:
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(COAST)))); import coast
    coast.install(os.path.abspath(COAST), at=(0, -400, 0), frames=(C0, C1 - 1)); bd = O['COAST_board']; bd.scale = tuple(.9 * v for v in bd.scale); bd.location.z -= .27; bpy.context.view_layer.update(); cd = cam.data; act, dact = cam.animation_data.action, cd.animation_data.action
    def setk(ac, path, i, f, v):
        fc = ac.fcurves.find(path, index=i); k = next((k for k in fc.keyframe_points if abs(k.co[0] - f) < .1), None) or fc.keyframe_points.insert(f, v); k.co[1] = v; k.interpolation = 'LINEAR'
    for f in range(C0, C1):
        loc, y_ = Vector((.79, -405.03, 1.36)), rad(18.3)                    # K's view (camfollow/shots/j1cam.py @095c7fd): close on the soldier, 3 % push-in
        for i in range(3): setk(act, 'location', i, f, loc[i]); setk(act, 'rotation_euler', i, f, (rad(90), 0, y_)[i])
        setk(dact, 'lens', 0, f, 45 * (1 + .03 * (f - C0) / (C1 - 1 - C0)))

# ---- doors
HINGE = {'R': Vector((1.6, 3.55, 0)), 'L': Vector((-1.6, 3.55, 0))}; LEAF = {'R': O['GATE_leafR'], 'L': O['GATE_leafL']}
def theta(f):
    if f < P38:                                                   # two heaves that each win a few degrees, then the run
        return 52. - 5. * ease((f - 8) / 7.) - 5.5 * ease((f - 23) / 7.) - .2 * math.sin(f * 1.3)
    if f <= SLAM: u = (f - P38) / (SLAM - P38); return 41.5 * (1 - (.25 * u + .75 * u ** 2.9))
    if f <= 68: return 2.4 * math.sin(math.pi * (f - SLAM) / 4.) * math.exp(-(f - SLAM) / 4.) if f - SLAM < 4 else 0.
    return 0.
for s_, lf in LEAF.items():
    sg = -float(lf.get('open_sign', -1 if s_ == 'R' else 1)); lf.rotation_mode = 'XYZ'; r0 = lf.rotation_euler.copy(); keys(lf, 'rotation_euler', FR, [(r0.x, r0.y, sg * rad(abs(theta(f)))) for f in FR])
def leaf_pt(s_, f, r, out=0.):
    t = rad(abs(theta(f))); d, n = (Vector((-math.cos(t), -math.sin(t), 0)), Vector((math.sin(t), -math.cos(t), 0))) if s_ == 'R' else (Vector((math.cos(t), -math.sin(t), 0)), Vector((-math.sin(t), -math.cos(t), 0)))
    return HINGE[s_] + d * r + n * (.06 + out)
bpy.context.view_layer.update()

# ---- lock: plate with a keyhole = round hole + slot; the key is the same shape, a little smaller
sc.frame_set(200); LK = O['MARK_lock'].matrix_world.translation.copy(); LK.y = 3.55 - .06 - .012
for n in ('GATE_keyhole', 'GATE_keyhole_top', 'GATE_escutcheon', 'GATE_lockplate', 'GATE_lockrivet', 'GATE_lockrivet.001', 'GATE_lockrivet.002', 'GATE_lockrivet.003', 'KEY_big', 'KEY_bit', 'KEY_bow', 'fx_slamdust'):
    if n in O: vis(O[n], set())
setlike = O['GATE_leafR_strap']; bodylike = O['S01_soldier_btop'] if 'S01_soldier_btop' in O else O['S01_soldier_btop_y+030']
def pbr(name, c, met, ro):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Metallic'].default_value = met; b.inputs['Roughness'].default_value = ro; return m
IRON, BRASS, HOLE, INKM = pbr('lock_iron', (.10, .10, .12), .3, .5), pbr('key_brass2', (.86, .50, .07), .25, .35), ink('lock_hole', (.004, .003, .004)), ink('key_ink', (.028, .017, .022))
def prism(name, pts, y0, y1, mat, like=setlike):
    """outline (x, z) pushed from y0 to y1"""
    n = len(pts); V = [(x, y0, z) for x, z in pts] + [(x, y1, z) for x, z in pts]; Fc = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], Fc); me.validate(); me.update(); me.materials.append(mat); o = bpy.data.objects.new(name, me); link(o, like); return o
def rrect(w, h, r, k=6): return [(sx * (w - r) + r * math.cos(rad(t)), sz * (h - r) + r * math.sin(rad(t))) for sx, sz, t0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)) for t in [t0 + 90 * i / k for i in range(k + 1)]]
RH, SW, SH = .031, .0125, .092            # hole radius, half slot width, slot depth below the hole centre
hole = [(RH * math.sin(rad(t)), RH * math.cos(rad(t))) for t in range(-156, 157, 12)]; hole = hole + [(SW, -SH), (-SW, -SH)]
new = [prism('J1_lockplate', rrect(.12, .185, .034), .0, .014, IRON), prism('J1_lockrim', rrect(.102, .167, .026), -.004, .002, BRASS), prism('J1_lockface', rrect(.090, .155, .02), -.0065, .0, IRON), prism('J1_keyhole', hole, -.0085, -.002, HOLE)]
for o in new: o.location = LK + Vector((0, 0, -.02)) if 'hole' not in o.name else LK
lf = LEAF['R']; bpy.context.view_layer.update(); Mi = lf.matrix_world.inverted()          # frame 200: closed
for o in new: o.parent = lf; o.matrix_parent_inverse = Mi
# key: origin in the middle of the ring, shaft along +y (into the lock), bit down, so it matches the slot when upright
KL, RS = .19, .014; kp = []
def add_key_part(o): kp.append(o); return o
def cyl(name, r, y0, y1, mat): return add_key_part(prism(name, [(r * math.cos(rad(t)), r * math.sin(rad(t))) for t in range(0, 360, 20)], y0, y1, mat, bodylike))
def ring_mesh(name, R, r, mat):
    bpy.ops.mesh.primitive_torus_add(major_radius=R, minor_radius=r, major_segments=36, minor_segments=10, rotation=(0, rad(90), 0)); o = bpy.context.object; bpy.ops.object.transform_apply(rotation=True); o.name = name; o.data.materials.append(mat); link(o, bodylike); bpy.ops.object.select_all(action='DESELECT'); return o
add_key_part(ring_mesh('KEY2_ring', .042, .0115, BRASS)); cyl('KEY2_shaft', RS, .04, KL, BRASS); cyl('KEY2_collar', RS * 1.5, .046, .060, BRASS)
def yz(name, pts, w, mat):
    n = len(pts); V = [(-w, y, z) for y, z in pts] + [(w, y, z) for y, z in pts]; me = bpy.data.meshes.new(name); me.from_pydata(V, [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]); me.materials.append(mat); o = bpy.data.objects.new(name, me); link(o, bodylike); return add_key_part(o)
yz('KEY2_bit', [(KL - .048, 0), (KL - .048, -.076), (KL - .034, -.076), (KL - .034, -.05), (KL - .024, -.05), (KL - .024, -.076), (KL - .008, -.076), (KL - .008, 0)], .0085, BRASS)
import bmesh
for o in kp: bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free(); o.data.update()
for o in list(kp):                          # ink rim: the same shape, fatter, drawn inside out
    k = o.copy(); k.data = o.data.copy(); k.name = o.name + '_ink'; k.data.materials.clear(); k.data.materials.append(INKM); link(k, bodylike); me = k.data; nm = [v.normal.copy() for v in me.vertices]
    for v, n in zip(me.vertices, nm): v.co += n * .0055
    me.flip_normals(); k.visible_shadow = False; kp.append(k)
INKM.use_backface_culling = True; nt = INKM.node_tree; e = next(n for n in nt.nodes if n.type == 'EMISSION'); u = next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL'); g = nt.nodes.new('ShaderNodeNewGeometry'); tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader')
nt.links.new(g.outputs['Backfacing'], mx.inputs[0]); nt.links.new(e.outputs[0], mx.inputs[1]); nt.links.new(tr.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], u.inputs[0])
kroot = bpy.data.objects.new('KEY2', None); link(kroot, bodylike); kroot.rotation_mode = 'QUATERNION'
for o in kp: o.parent = kroot; vis(o, set(range(0, END)))

# ---- roots
RP = 1.28; Z = {}
def gnd(p, step=.02):
    k = (round(p.x / step), round(p.y / step))
    if k not in Z: Z[k] = ground(p.x, p.y)
    return Vector((p.x, p.y, Z[k]))
def push_root(s_, f): h = leaf_pt(s_, min(f, SLAM), RP); m = 1 if s_ == 'R' else -1; t = abs(theta(min(f, SLAM))) / 50.; return h + Vector((m * .50, -.17 - .05 * (1 - t), 0))
rl = Vector((LK.x - .33, LK.y - KL - .15, 0))                    # where R stands to work the lock
def walkpath(p0, way):
    pts = [p0] + way
    def at(d):
        for u_, v_ in zip(pts, pts[1:]):
            L = (v_ - u_).length
            if d <= L or v_ is pts[-1]: return u_.lerp(v_, d / L)
            d -= L
    return at
eL, eR = push_root('L', SLAM), push_root('R', SLAM); G0 = {'L': eL + Vector((-.06, -.22, 0)), 'R': rl + Vector((.10, -.06, 0))}      # guard places
PATH = {'L': walkpath(G0['L'], [Vector((1.3, 1.75, 0)), Vector((9, 1.55, 0))]), 'R': walkpath(G0['R'], [Vector((2.4, 1.45, 0)), Vector((9, 1.25, 0))])}
W0 = {'L': 183, 'R': 198}; SPD = {'L': .046, 'R': .040}; STEP = {'L': 9, 'R': 13}                 # quick stiff march / slow stroll
def going(s_, f): return max(0., (f - W0[s_]) * SPD[s_] - .5 * SPD[s_] * min(4, max(0, f - W0[s_])))
def rootpos(s_, f):
    if f <= SLAM: p = push_root(s_, f)
    elif f < W0[s_]:
        if s_ == 'L': p = eL.lerp(G0['L'], ease((f - 78) / 10.))
        else: p = eR.lerp(rl, ease((f - 65) / 9.)) if f < 104 else rl.lerp(G0['R'], ease((f - 104) / 7.))
    else: p = PATH[s_](going(s_, f))
    return gnd(p)
POS = {s_: {f: rootpos(s_, f) for f in FR} for s_ in 'LR'}
for s_ in 'LR':                                                   # no height pop where the floor steps down
    z = [POS[s_][f].z for f in FR]
    for i, f in enumerate(FR): w = z[max(0, i - 3):i + 4]; POS[s_][f] = Vector((POS[s_][f].x, POS[s_][f].y, sum(w) / len(w)))
ACT = {'R': Actor('S01_soldier', 'soldier', cam, FR, KIT, [FD, KIT + '/face2cards'], hats=FD), 'L': Actor('S01_soldierL', 'soldier', cam, FR, KIT, [FD, KIT + '/face2cards'], hats=FD)}

# ---- feet: planted in the world, moved by steps (frame up, frame down, where)
def feet(s_, w, steps, first):
    """steps [(lift frame, land frame, world point)] -> f -> (point, lift)"""
    def at(f):
        p = first
        for u_, d_, q in steps:
            if f >= d_: p = q; continue
            if f > u_: t = (f - u_) / (d_ - u_); return gnd(p.lerp(q, ease(t))), .075 * math.sin(math.pi * t)
            break
        return gnd(p), 0.
    return at
FOOT = {}
for s_, m in (('R', 1), ('L', -1)):
    A = ACT[s_]; nr = m                                          # near leg while pushing: R faces left -> +1, L faces right -> -1
    def off(f, dx, dy=0.):
        X, Y = A.axes(f, POS[s_][f]); return POS[s_][f] + X * dx + Y * dy
    # back leg = near leg, long and straight; front leg bent under him
    st = {nr: [(9, 14, off(18, m * .28, -.03)), (24, 29, off(34, m * .31, -.03)), (39, 46, off(50, m * .30, -.03)), (51, 59, off(60, m * .27, -.03))], -nr: [(13, 18, off(20, m * .09, .03)), (28, 33, off(35, m * .08, .03)), (45, 52, off(56, m * .06, .03))]}; fst = {nr: off(2, m * .255, -.03), -nr: off(2, m * .09, .03)}
    if s_ == 'R':   # turns to the lock with a step; then back to his guard place, slouched
        st[-1] += [(63, 68, gnd(rl + Vector((-.05, .0, 0))))]; st[1] += [(67, 73, gnd(rl + Vector((.09, .02, 0))))]
        st[-1] += [(103, 107, gnd(G0['R'] + Vector((-.055, .0, 0))))]; st[1] += [(106, 111, gnd(G0['R'] + Vector((.115, .0, 0))))]
    else:
        st[-1] += [(66, 71, off(74, -.10)), (78, 83, gnd(G0['L'] + Vector((-.032, 0, 0))))]; st[1] += [(70, 75, off(76, .03)), (82, 87, gnd(G0['L'] + Vector((.032, 0, 0))))]
    T = STEP[s_]; n = 0; f = W0[s_]; w = -1
    while f < END + 20:                                          # walking: each foot lands half a stride ahead of the body
        st[w].append((f, f + T, gnd(PATH[s_](going(s_, f + T) + SPD[s_] * T * .48)))); f += T; w = -w
    for w in (-1, 1): FOOT[(s_, w)] = feet(s_, w, st[w], fst[w])

# ---- the key's way through the world: (ring centre, direction)
def qdir(d, roll=0.):
    """shaft along d, bit turned by roll about the shaft (0 = bit down)"""
    y = d.normalized(); z = Vector((0, 0, 1)) - y * y.z
    if z.length < .05: z = Vector((0, -1, 0)) - y * (-y.y)
    z.normalize(); x = y.cross(z); return Matrix((x, y, z)).transposed().to_quaternion() @ Quaternion((0, 1, 0), rad(roll))
KIN = LK + Vector((0, -.012 - (KL - .075), 0)); KOUT = KIN + Vector((0, -.105, 0))          # ring centre: bit inside the door / bit clear of the plate
def lockkey(f):
    if f <= 84: return KOUT.lerp(KIN, ease((f - 77) / 7.)), 0.
    if f <= 97: return KIN, -90 * (ease((f - 85) / 6.) - ease((f - 93) / 4.))
    return KIN.lerp(KOUT, ease((f - 97) / 5.)), 0.

# ---- the two performances
seam = {-1: (-.108, -.045), 1: (.108, -.045)}
BR = track([(0, (-.045, -.05, -17)), (7, (-.03, -.07, -13)), (12, (-.066, -.045, -24), 'S'), (19, (-.05, -.055, -19)), (23, (-.03, -.075, -13)), (28, (-.07, -.045, -25), 'S'), (34, (-.025, -.085, -12)), (38, (-.04, -.08, -16)), (44, (-.075, -.045, -24), 'S'), (56, (-.08, -.04, -23)), (61, (-.02, -.02, -10), 'S'), (65, (.01, -.055, -2)), (69, (.0, -.065, 2)), (71, (-.008, -.03, -2), 'S'), (73, (.002, -.03, 3)), (75, (-.004, -.03, 1)),
    (77, (.0, -.035, 3)), (84, (.05, -.035, 10)), (91, (.055, -.055, 14)), (97, (.045, -.04, 9)), (103, (-.02, -.02, -4), 'S'), (109, (.0, -.03, 4)), (120, (.012, -.04, 5)), (135, (.02, -.046, 6)), (150, (.01, -.038, 4)), (165, (.02, -.045, 6)),
    (178, (.0, -.05, 2)), (182, (.0, -.07, 0)), (186, (.0, .005, -3), 'S'), (192, (.0, -.005, -2)), (196, (.0, -.045, 3)), (202, (.0, -.02, 5)), (261, (.0, -.02, 5))])
HR = track([(0, (.0, -.02, 5)), (14, (.0, -.03, 2)), (27, (.0, -.015, 7)), (34, (.02, .012, 14)), (38, (.0, -.01, 6)), (44, (-.01, -.035, -2), 'S'), (57, (-.01, -.03, 0)), (62, (-.075, -.045, -20), 'S'), (67, (.01, .0, 5)), (69, (.01, -.035, 9)), (71, (-.03, -.01, -13), 'S'), (73, (.016, -.008, 11)), (75, (-.012, -.004, -5)), (78, (.02, -.01, 7)), (84, (.03, -.02, 9)), (91, (.03, -.03, 13)),
    (95, (.0, .0, 4)), (103, (-.01, .01, -5), 'S'), (110, (.0, .0, -4)), (135, (-.012, .0, -7)), (150, (-.004, .004, -5)), (170, (-.01, .0, -7)), (180, (.0, -.01, 0)), (186, (-.012, .008, -7), 'S'), (192, (-.012, .006, -7)), (198, (.0, -.01, 4)), (261, (.0, 0, 0))])
YR = track([(0, -60), (62, -60), (64, -30, 'L'), (66, 0, 'L'), (70, 45, 'L'), (100, 45), (104, 30), (178, 30), (182, 0), (194, 0), (199, 60, 'L'), (261, 60)])
BL = track([(0, (.045, -.05, 16)), (8, (.03, -.072, 12)), (13, (.066, -.045, 24), 'S'), (20, (.05, -.055, 18)), (24, (.03, -.075, 12)), (29, (.07, -.045, 25), 'S'), (33, (.025, -.08, 12)), (38, (.04, -.082, 15)), (45, (.075, -.05, 23), 'S'), (57, (.08, -.042, 23)), (62, (.02, -.02, 9), 'S'), (67, (.0, -.06, -3)), (74, (.0, -.045, -2)), (80, (.0, .0, 0)), (166, (.0, .004, 0)), (170, (.0, -.02, 2)), (180, (.0, -.014, 2)), (183, (.0, .012, -2)), (261, (.0, .006, 0))])
HL = track([(0, (.0, -.022, -5)), (12, (.0, -.03, -2)), (26, (.0, -.016, -6)), (33, (-.02, .01, -13)), (38, (.0, -.01, -6)), (45, (.01, -.035, 2), 'S'), (58, (.01, -.03, 0)), (63, (.075, -.045, 19), 'S'), (68, (.0, .0, -6)), (76, (.0, -.01, -4)), (82, (.0, .02, 0)), (166, (.0, .02, 0)), (170, (.0, -.01, 5)), (180, (.0, -.005, 5)), (184, (.0, .010, -3)), (261, (0, .008, 0))])
YL = track([(0, 60), (63, 60), (66, 30, 'L'), (69, 15), (80, 0), (180, 0), (184, 60, 'L'), (261, 60)])
FACER = [(0, 'effort'), (28, 'closed_annoyed'), (38, 'strain_red'), (48, 'effort'), (62, 'startle'), (66, 'phew'), (68, 'closed_annoyed'), (76, 'side_eye'), (84, 'effort'), (92, 'smug_grin'), (108, 'sly'), (128, 'side_eye'), (150, 'smug'), (172, 'smug_grin'), (186, 'grin'), (194, 'smug'), (204, 'whistle')]
FACEL = [(0, 'strain_red'), (20, 'effort'), (28, 'closed_annoyed'), (38, 'effort'), (62, 'startle'), (65, 'phew'), (78, 'stern'), (128, 'blink'), (131, 'stern'), (160, 'determined'), (168, 'annoyed'), (181, 'proud'), (188, 'stern')]
HOP = track([(60, 0), (64, .15, 'S'), (68, .0, 'I'), (70, .02, 'S'), (72, 0, 'I')]); SPINR = track([(60, 0), (65, 30, 'S'), (68, 15), (71, 13)]); SPINL = track([(60, 0), (65, -26, 'S'), (68, -13), (71, -11)])
HANG = track([(0, 200), (62, 200), (77, 90), (102, 90), (108, 60), (114, 172), (124, 188), (134, 174), (146, 184), (160, 178), (182, 178), (185, 156), (188, 202), (191, 162), (194, 190), (198, 178), (261, 178)])
PR, PLl, KK, KQ = {}, {}, {}, {}
def facef(seq, f): return [k for g_, k in seq if g_ <= f][-1]
def gait(s_, f, w):
    """-1..1: how far this side's foot is ahead of the hips"""
    p = ACT[s_].local(f, POS[s_][f], FOOT[(s_, w)](f)[0]).x; return max(-1.2, min(1.2, p / .2))
for f in FR:
    for s_ in 'RL':
        A = ACT[s_]; p = POS[s_][f]; b, h, y = (list(BR(f)), list(HR(f)), YR(f)[0]) if s_ == 'R' else (list(BL(f)), list(HL(f)), YL(f)[0]); m = 1 if s_ == 'R' else -1
        if s_ == 'R' and 111 <= f < 182: am_ = ease((f - 111) / 6.) * ease((182 - f) / 6.); b[0] += .026 * am_ * math.sin((f - 111) * .19); b[2] += 5 * am_ * math.sin((f - 111) * .19 + .4); h[2] -= 5 * am_ * math.sin((f - 114) * .19)      # shifts his weight, bored
        br = .004 * math.sin(f * .115 + m); b[1] += br; h[1] += .5 * br
        if f < 38: b[0] += .004 * math.sin(f * 2.1 + m); h[2] += 1.2 * math.sin(f * 1.9)                     # strain
        ft, lf_ = {}, {}
        for w in (-1, 1): ft[w], l = FOOT[(s_, w)](f); lf_[w] = [l, 0.]
        hd = {-1: seam[-1], 1: seam[1]}; low = False
        if f <= SLAM + 1:
            q = leaf_pt(s_, f, RP, .022); q.z = p.z + .86; hd[m] = tuple(q); hd[-m] = (-.1 * m, .1); lf_[m][1] = .028; low = True
        elif f <= 66:                                             # hands come off the wood, no pop
            q = leaf_pt(s_, SLAM, RP, .022); q.z = p.z + .86; q = A.to_body(A.local(f, p, q), b); e_ = ease((f - 61) / 6.); t_ = (m * .12, .05); hd[m] = (q.x + (t_[0] - q.x) * e_, q.z + (t_[1] - q.z) * e_)
        if s_ == 'L' and f > 66:
            k = ease((f - 66) / 12.); hd = {w: (w * (.13 - .022 * k), .06 - .105 * k) for w in (-1, 1)}
            if 164 <= f < 182:                                                                                 # dusts off his hands, three claps
                c = math.sin((f - 167) * math.pi / 2.5) if f >= 167 else 0; e_ = ease((f - 164) / 3.) * (1 - ease((f - 179) / 3.)); hd = {w: (w * (.108 + (.028 - .108) * e_), -.045 + (.175 + w * .045 * c) * e_) for w in (-1, 1)}
        if s_ == 'R' and f > 66:
            hd[1] = (.12, -.03)
        walk = f >= W0[s_]
        if walk:
            T = STEP[s_]; ph = (f - W0[s_]) / T * math.pi; stiff = s_ == 'L'; am = ease((f - W0[s_]) / 6.)
            b[1] += (.018 if stiff else .022) * (abs(math.sin(ph)) - .5) * am; h[1] += (.010 if stiff else .014) * (abs(math.sin((f - 2 - W0[s_]) / T * math.pi)) - .5) * am; b[2] += (1.5 if stiff else 3.5 * math.sin(ph)) * am; h[2] += (0 if stiff else -3 * math.sin(ph - .5)) * am
            for w in (-1, 1):
                g_ = -gait(s_, f, w) * am; an = rad((34 if stiff else 34) * g_); L_ = .335 if stiff else .30; S_ = w * .031; hd[w] = (S_ + math.sin(an) * L_ + (.0 if stiff else .02), .285 - math.cos(an) * L_)
            for w in (-1, 1): lf_[w][0] *= 1.35 if stiff else .8
        d = dict(pos=p, body=tuple(b), head=tuple(h), yaw=y, hand=hd, foot=ft, lift={w: tuple(v) for w, v in lf_.items()}, low=low, arm=(.232 if f < 55 else .25) if f <= SLAM + 1 else .235 if s_ == 'R' and 73 <= f <= 104 else .18, face=facef(FACER if s_ == 'R' else FACEL, f))
        hop, tl = HOP(f)[0], (SPINR if s_ == 'R' else SPINL)(f)[0]
        if s_ == 'R' and 90 <= f <= 97: hop = .035 * math.sin(math.pi * (f - 90) / 7.)
        if walk: hop += .010 * max(0, math.sin((f - 3 - W0[s_]) / STEP[s_] * 2 * math.pi)) * am
        d['hat'] = (.0022 * tl * .3, hop, tl); (PR if s_ == 'R' else PLl)[f] = d
# R's near hand and the key
A = ACT['R']; A.P = PR
def bodyworld(f, q): p = PR[f]; return A.world(f, p['pos'], A.from_body(Vector(q), p['body']))
def axisdir(f, deg): X, Y = A.axes(f, PR[f]['pos']); return X * math.sin(rad(deg)) + Vector((0, 0, 1)) * math.cos(rad(deg)) + Y * -.02
def qflat(f, deg):
    """key held in the picture plane, teeth always side-on to the camera"""
    X, Y = A.axes(f, PR[f]['pos']); s_, c_ = math.sin(rad(deg)), math.cos(rad(deg)); y = X * s_ + Vector((0, 0, c_)); z = -(X * c_ - Vector((0, 0, s_))); return Matrix((y.cross(z), y, z)).transposed().to_quaternion()
for f in FR:
    p = PR[f]
    if f <= 63: KK[f] = bodyworld(f, (.13, -.06, .0)); KQ[f] = qflat(f, 185 + 6 * math.sin(f * .5)); continue            # hangs from his belt, seen from the first frame
    if f <= 77:
        t = ease((f - 64) / 12.); a0 = bodyworld(f, (-.02, -.09, .02 + .13 * math.sin(math.pi * t))); KK[f] = a0.lerp(KOUT, t); KQ[f] = qflat(f, 185 - 150 * ease((f - 64) / 7.)).slerp(qdir(Vector((0, 1, 0))), ease((f - 69) / 8.))
    elif f <= 102: k_, r_ = lockkey(f); KK[f] = k_; KQ[f] = qdir(Vector((0, 1, 0)), r_)
    else:
        q = {True: (.02, .13)}[True]; hx = track([(102, (.05, .16)), (107, (.03, .20)), (114, (-.02, .09)), (178, (-.02, .09)), (185, (-.13, .15), 'S'), (194, (-.135, .145)), (202, (-.10, -.04))])(f)
        if 111 <= f < 182: am_ = ease((f - 111) / 6.) * ease((182 - f) / 6.); hx = (hx[0] - .05 * am_ * (1 - math.cos((f - 111) * .27)) , hx[1] + .055 * am_ * (1 - math.cos((f - 111) * .27)))      # weighs the key in his hand
        if f >= W0['R']: g_ = p['hand'][-1]; e_ = ease((f - W0['R']) / 5.); hx = (hx[0] * (1 - e_) + g_[0] * e_, hx[1] * (1 - e_) + g_[1] * e_)
        w_ = bodyworld(f, (hx[0], -.070, hx[1])); t = ease((f - 102) / 5.); KK[f] = KOUT.lerp(w_, t); KQ[f] = qdir(Vector((0, 1, 0))).slerp(qflat(f, HANG(f)[0]), t)
        X, Y = A.axes(f, p['pos']); p['hand'][-1] = (hx[0] - .012, hx[1] - .02) if t >= 1 else tuple(KK[f] - Y * .055 * (1 - t) - Y * .016 * t - X * .02 + Vector((0, 0, -.022))); p['held'] = True
        continue
    X, Y = A.axes(f, p['pos']); p['hand'][-1] = tuple(KK[f] - Y * .055 - X * .03 + Vector((0, 0, -.022)))      # the mitten closes over the ring, in front of it
kroot.rotation_quaternion = KQ[0]; qs = []; prev = None
for f in FR:
    q = KQ[f].copy()
    if prev and prev.dot(q) < 0: q.negate()
    qs.append(tuple(q)); prev = q
keys(kroot, 'location', FR, [tuple(KK[f]) for f in FR]); keys(kroot, 'rotation_quaternion', FR, qs)
if COAST:
    outby = lambda f: .088 * (1 - sum(f >= h_ for h_ in HITS) / 4.)                                             # a long nail, a quarter further in with every blow
    B, ham = ACT['L'], O['COAST_hammer']; N0 = O['COAST_nail_0'].matrix_world.translation + Vector((0, -.036, 0)); HL_ = .265; HITS = (223, 232, 241, 249)
    p0 = gnd(Vector((N0.x - .54, -400.42, 0))); FB = {-1: gnd(Vector((N0.x - .72, -400.50, 0))), 1: gnd(Vector((N0.x - .33, -400.36, 0)))}          # one foot up on the step
    def blow(f):
        """0 = hammer on the nail, 1 = drawn back over the shoulder"""
        if f >= HITS[-1]: return 0.
        n = next(h for h in HITS if h > f or h == f); u = (f - (n - 9)) / 9.
        return 0. if f == n else ease(min(1, max(0, u) / .62)) if u < .66 else 1 - ((u - .66) / .34) ** 1.4
    HQ, HK = [], []; dirh = lambda x, z: Vector((x, 0, z)).normalized()
    def hq(shaft, face): z = shaft.normalized(); y = (face - z * face.dot(z)).normalized(); return Matrix((y.cross(z), y, z)).transposed().to_quaternion()
    q_hit, q_up = hq(Vector((.92, .0, .38)), Vector((0, 1, 0))), hq(Vector((-.50, -.25, .85)), Vector((.4, -.9, .1))); q_mid, q_rest = hq(Vector((.25, -.92, .12)), Vector((.9, .3, 0))), hq(Vector((.25, -.05, -.97)), Vector((.9, .3, 0))); ghit = N0 - Vector((.92, 0, .38)).normalized() * HL_ + Vector((0, -.035, 0))
    for f in range(C0, C1):
        k = blow(f); hit = any(0 <= f - h < 3 for h in HITS); last = f > HITS[-1] + 2; b = (.02 - .06 * k, -.045 + .035 * k - (.02 if hit else 0), 9 - 17 * k); h = (.02 - .02 * k, -.02 + .025 * k, 2 + 7 * k)
        d = dict(PLl[f]); bk = ease((f - 233) / 5.); st_ = [(217, 223), (235, 241)]; up_ = max([math.sin(math.pi * (f - a_) / (b_ - a_)) for a_, b_ in st_ if a_ <= f <= b_] or [0.]); FBk = {-1: gnd(FB[-1] + Vector((-.13 * bk, 0, 0))), 1: FB[1]}; pb = gnd(p0 + Vector((-.05 * k + .035 * (1 - k) - .03 * bk, 0, 0))); pb.z = p0.z
        d.update(pos=pb, body=b, yaw=60 if not last or f < HITS[-1] + 5 else 30, foot=FBk, lift={-1: (.05 * math.sin(math.pi * bk), .03 * (1 - k)), 1: (.085 * up_, 0.)}, arm=.21, low=k < .5, face='smug_grin' if last else 'effort' if hit else 'determined')
        if last: e_ = ease((f - HITS[-1] - 2) / 5.); b = (.02 - .03 * e_, -.04 + .03 * e_, 9 - 12 * e_); h = (.0, .01 * e_, 2 - 8 * e_)
        d['body'], d['head'] = b, h; ups = B.world(f, pb, B.from_body(Vector((-.27, -.12, .15)), b)); gh_ = ghit + Vector((0, -outby(f), 0)); g_ = gh_.lerp(ups, k) + Vector((0, -.12 * math.sin(math.pi * k), -.05 * math.sin(math.pi * k))); q_ = q_hit.slerp(q_mid, k * 2) if k < .5 else q_mid.slerp(q_up, k * 2 - 1)      # a flat swing from the side, so hand and hammer never pass his face
        if last: e2 = ease((f - HITS[-1] - 2) / 6.); g_ = ghit.lerp(B.world(f, pb, B.from_body(Vector((-.12, -.09, -.03)), b)), e2); q_ = q_hit.slerp(q_mid, e2 * 2) if e2 < .5 else q_mid.slerp(q_rest, e2 * 2 - 1)
        since = min([f - h_ for h_ in HITS if f >= h_] or [99]); hop = .06 * math.sin(math.pi * min(1, since / 6.)) if since < 6 else 0; d['hat'] = (0., hop, -6 - 9 * (hop / .06))
        X, Y = B.axes(f, pb); d['hand'] = {-1: tuple(g_ - Y * .05), 1: (.12, -.02)}; PLl[f] = d; HK.append(tuple(g_)); HQ.append(tuple(q_))
    ham.parent = None; ham.rotation_mode = 'QUATERNION'; ham.scale = (1.15,) * 3; keys(ham, 'location', list(range(C0, C1)), HK); keys(ham, 'rotation_quaternion', list(range(C0, C1)), HQ)
    nail = O['COAST_nail_0']; mw = nail.matrix_world.copy(); nail.parent = None; nail.matrix_world = mw; y0_ = min((mw @ v.co).y for v in nail.data.vertices); nail.scale.z *= 2.3; bpy.context.view_layer.update(); y1_ = min((nail.matrix_world @ v.co).y for v in nail.data.vertices); mw.translation.y += y0_ - y1_; keys(nail, 'location', list(range(C0, C1)), [tuple(mw.translation + Vector((0, -outby(f), 0))) for f in range(C0, C1)])
SHOWR = [f for f in range(0, END) if not (COAST and C0 <= f < C1)]
for o in kp: vis(o, set(SHOWR))
ACT['R'].build(PR, SHOWR); ACT['L'].build(PLl, range(0, END))
hr = O['S01_soldier_h3-1_hand']

# ---- slam dust: soft cream puffs in the cast's flat style, along the foot of the doors and the seam (the old dust cards smeared black)
import random
rn = random.Random(4); PUFF = ink('puff', (.80, .74, .62)); PUFF2 = ink('puff_edge', (.42, .36, .29))
for k in range(16):
    side = k < 11; x = rn.uniform(-1.5, 1.5) if side else rn.uniform(-.06, .06); z0 = rn.uniform(.03, .10) if side else rn.uniform(.5, 2.6); r = rn.uniform(.07, .13) if side else rn.uniform(.05, .08); t0 = SLAM + rn.randint(0, 2); L_ = rn.randint(11, 16); vx = rn.uniform(-.3, .3) + (.25 if x > 0 else -.25); gz = gnd(Vector((x, 3.3, 0))).z
    for j, (mat, gr, dy) in enumerate(((PUFF2, .011, .004), (PUFF, 0., 0.))):
        V, Fc = [], []
        for cx, cz, cr in ((0, 0, 1), (-.8, -.15, .7), (.85, -.1, .75), (-.35, .5, .65), (.4, .45, .7)):
            i0 = len(V); V += [((cx + cr * math.cos(rad(t))) * r + gr * math.cos(rad(t)), -.0006 * len(Fc), (cz + cr * math.sin(rad(t))) * r + gr * math.sin(rad(t))) for t in range(0, 360, 20)]; Fc.append(tuple(range(i0, i0 + 18)))
        me = bpy.data.meshes.new('puff'); me.from_pydata(V, [], Fc); me.materials.append(mat); o = bpy.data.objects.new(f'J1_puff{k}_{j}', me); link(o, bodylike); o.visible_shadow = False
        Fk = list(range(t0, t0 + L_ + 1)); keys(o, 'location', Fk, [(x + vx * (1 - (1 - (f - t0) / L_) ** 2), 3.30 - .25 * (1 - (1 - (f - t0) / L_) ** 2) + dy - .01 * k, gz + z0 + .22 * (f - t0) / L_) for f in Fk]); sz = [(lambda u: (.35 + .95 * (1 - (1 - min(1, u * 1.6)) ** 2)) * (1 - max(0, (u - .45) / .55) ** 1.5) + .001)((f - t0) / L_) for f in Fk]; keys(o, 'scale', Fk, [(s_, s_, s_) for s_ in sz]); vis(o, set(Fk[:-1]))

# ---- grit shaken out of the arch by the slam: trickles down on R's cap, sits there, flies off when he shakes his head
rg = random.Random(9); GRIT = [ink('grit_a', (.62, .54, .42)), ink('grit_b', (.36, .30, .24))]; A = ACT['R']; A.P = PR; TOPZ = lambda f: A.from_body(Vector((PR[f]['head'][0], 0, .352 + PR[f]['head'][1] + .43)), PR[f]['body'])
for k in range(26):
    on = k < 15; r = rg.uniform(.011, .021); t0 = SLAM + 1 + rg.randint(0, 4); land = 67 + k % 3; gx = rg.uniform(-.12, .12) if on else rg.uniform(-.55, .30); me = bpy.data.meshes.new('grit')
    me.from_pydata([(r * rg.uniform(.7, 1.15) * math.cos(rad(t_)), 0, r * rg.uniform(.7, 1.15) * math.sin(rad(t_))) for t_ in range(0, 360, 60)], [], [tuple(range(6))]); me.materials.append(GRIT[k % 3 == 0]); o = bpy.data.objects.new(f'J1_grit{k}', me); link(o, bodylike); o.visible_shadow = False; o.rotation_mode = 'XYZ'; L_, Q_ = [], []; off_ = 71 + k % 3; end = off_ + 5 if on else land + 9
    Fk = list(range(t0, end))
    for f in Fk:
        X, Y = A.axes(f, PR[f]['pos'])
        if on:
            top = A.world(f, PR[f]['pos'], TOPZ(min(f, off_))) + X * gx - Y * (.10 + .002 * k) - Vector((0, 0, 1.2 * gx * gx))
            if f < land: u = (f - t0) / (land - t0); p = top + Vector((0, 0, 1.25 * (1 - u * u)))
            elif f < off_: p = top
            else: v = f - off_; s_ = 1 if (k + off_) % 2 else -1; p = top + X * s_ * ((.05 if s_ < 0 else .034) * v + .008 * (k % 4)) + Vector((0, 0, .055 * v - .030 * v * v))
        else:
            q = PR[f]['pos'] + X * (gx - .25) - Y * (.12 + .004 * k); u = min(1., (f - t0) / (land - t0)); p = Vector((q.x, q.y, q.z + 2.3 * (1 - u * u) + .02 + (.05 * math.sin(min(1, (f - land) / 5.) * math.pi) if f > land else 0)))
        L_.append(tuple(p)); d_ = -Y; Q_.append((0, .5 * f * (1 if k % 2 else -1), math.atan2(d_.x, -d_.y)))
    keys(o, 'location', Fk, L_); keys(o, 'rotation_euler', Fk, Q_); vis(o, set(Fk))

# ---- the gate's iron ring: drops off after the slam, rolls slowly past the monk, tips flat and lies still
RR = .125; bpy.ops.mesh.primitive_torus_add(major_radius=RR, minor_radius=.020, major_segments=40, minor_segments=10); ring = bpy.context.object; ring.name = 'J1_gate_ring'; ring.data.materials.append(pbr('ring_iron', (.13, .12, .13), .5, .42)); bpy.ops.object.shade_smooth(); link(ring, setlike)
bolt = prism('J1_ring_bolt', [(.035 * math.cos(rad(t)), .035 * math.sin(rad(t))) for t in range(0, 360, 24)], -.05, .01, ring.data.materials[0]); mk = O['S01_monk'].matrix_world.translation.copy()
ld = {f: leaf_pt('L', f, 1.28, .045) for f in FR}; bolt.rotation_mode = 'XYZ'; keys(bolt, 'location', FR, [tuple(leaf_pt('L', f, 1.28, 0.) + Vector((0, 0, 1.60))) for f in FR]); keys(bolt, 'rotation_euler', FR, [(0, 0, -rad(abs(theta(f)))) for f in FR])
start = ld[SLAM].copy(); drop = Vector((start.x + .05, start.y - .30, 0)); stop = Vector((mk.x + .42, mk.y - .30, 0)); RF0, RF1 = 112, 146; RD0, RD1, RL0 = 62, 73, 71; dirv = (stop - drop).normalized(); perp = Vector((dirv.y, -dirv.x, 0)); L_, Q_ = [], []
CTRL = Vector((mk.x - .95, mk.y - .75, 0)); way = lambda t: drop * (1 - t) ** 2 + CTRL * (2 * t * (1 - t)) + stop * t ** 2; WL = sum((way((i + 1) / 40.) - way(i / 40.)).length for i in range(40)); dirv = (CTRL - drop).normalized()      # a bow round his feet, on the camera's side
zr = lambda p: gnd(Vector((p.x, p.y, 0))).z
q_door = Quaternion((1, 0, 0), rad(90)); q_roll = Matrix((dirv, Vector((0, 0, 1)), dirv.cross(Vector((0, 0, 1))))).transposed().to_quaternion(); q_flat = Quaternion((0, 0, 1), .6)
for f in FR:
    if f < RD0: th = -abs(theta(f)); sw = math.radians(16 * math.sin((f - SLAM) * 1.1) * math.exp(-(f - SLAM) / 7.)) if f > SLAM else 0; nl = Vector((-math.sin(rad(-th)), -math.cos(rad(-th)), 0)); L_.append(ld[f] + nl * .02 + Vector((math.sin(sw) * RR, 0, 1.60 - math.cos(sw) * RR))); Q_.append(Quaternion((0, 0, 1), rad(th)) @ q_door); continue
    if f < RD1: u = (f - RD0) / float(RD1 - RD0); p = start.lerp(drop, u); z1 = zr(drop) + RR + .02; z0 = 1.60 - RR; L_.append(Vector((p.x, p.y, max(z1, z0 - (z0 - z1) * (u * 1.25) ** 2) + (.07 * math.sin(math.pi * (u - .8) / .2) if u > .8 else 0)))); Q_.append(q_door.slerp(q_roll, min(1, u * 1.3))); continue
    u = max(0., min(1., (f - RF0) / (RF1 - RF0))); s_ = 1 - (1 - u) ** 1.7; p = way(s_); roll = -s_ * WL / (RR + .02); tg = (way(min(1., s_ + .02)) - way(max(0., s_ - .02))).normalized(); q_roll = Matrix((tg, Vector((0, 0, 1)), tg.cross(Vector((0, 0, 1))))).transposed().to_quaternion(); z = zr(p)
    tip = ease((f - RF1) / 5.) if f > RF1 else 0; wob = math.sin((f - RF1) * 1.7) * .25 * math.exp(-(f - RF1 - 4) / 5.) if f > RF1 + 4 else 0
    ln = .22 * math.sin((f - RD1) * .75) * math.exp(-(f - RD1) / 9.) if f < RF0 else .20 * math.sin((f - 134) * math.pi / 4.) * ((f - 134) / 12.) if 134 < f < RF1 else 0.      # rocks on its edge after the bounce, and again before it tips
    sd_ = tg.cross(Vector((0, 0, 1))); q = Quaternion(tg, ln) @ q_roll @ Quaternion((0, 0, 1), roll); p = p + sd_ * RR * math.sin(ln); L_.append(Vector((p.x, p.y, z + RR * math.cos(tip * math.pi / 2) * math.cos(ln) + .023 + .02 * abs(wob)))); Q_.append(q.slerp(q_flat @ Quaternion((1, 0, 0), wob), tip))
ring.rotation_mode = 'QUATERNION'; qs = []; prev = None
for q in Q_:
    if prev and prev.dot(q) < 0: q = -q
    qs.append(tuple(q)); prev = q
keys(ring, 'location', FR, [tuple(p) for p in L_]); keys(ring, 'rotation_quaternion', FR, qs)
# the camera leaves the lock a touch later, so the key is whole in the picture while it comes out
cam_ = bpy.context.scene.camera; sx = track([(94, 0.), (102, .07), (108, 0.)]); cd = cam_.data; s0 = cd.shift_x; cd.animation_data_create(); fc_ = [c for c in (cd.animation_data.action.fcurves if cd.animation_data.action else []) if c.data_path == 'shift_x']
base_ = {f: (fc_[0].evaluate(f) if fc_ else s0) for f in FR}; keys(cd, 'shift_x', FR, [(base_[f] + (sx(f)[0] if 94 <= f <= 108 else 0.),) for f in FR])
for n in ('COAST_hammer_head', 'COAST_hammer_face'):                                                         # no white flash of sun on the hammer head
    for m_ in (O[n].data.materials if n in O else []):
        for nd in (m_.node_tree.nodes if m_ and m_.use_nodes else []):
            if nd.type == 'BSDF_PRINCIPLED':
                for k_, v_ in (('Roughness', .85), ('Metallic', .1), ('Specular IOR Level', .1)):
                    for lk in list(nd.inputs[k_].links): m_.node_tree.links.remove(lk)
                    nd.inputs[k_].default_value = v_
json.dump({'slam': SLAM, 'cap_land': 68, 'ring_drop': RL0, 'ring_flat': RF1 + 5, 'key_in': 84, 'key_turn': 91, 'key_out': 102, 'key_dangle': [185, 188, 191], 'claps': [167, 170, 175], 'hammer': list(HITS) if COAST else []}, open(os.path.splitext(OUT)[0] + '.sounds.json', 'w'))
bpy.context.view_layer.update(); bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ACT_SOLDIERS_OK', OUT)
