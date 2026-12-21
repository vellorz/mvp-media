# build_J3.py (interiors swarm): J3 = S10 (f749-888) + S11 (f888-931) in the SHOP bakery, one journey camera cam_S10.
#   python build_J3.py SHOP.blend RIG.blend KIT WORDS OUT.blend
# S10: monk on a low step behind the work table (table top 0.91 m vs a 1.23 m bean: the step brings his hands to the top)
#      cracks an egg into the bowl, whisks, thumbs dough into tins, pushes the tray of tins toward the oven (K follow 'tray').
# S11: insert (K crash 'oven' f892): the oven tray of black-spot tarts slides out of the oven mouth on a peel; no character.
import sys, os, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy, jlib
from jlib import key_hide, kloc, face_seq, show_char, add_char, wf, hold, M
from mathutils import Vector, Matrix
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
SHOP, RIG, KIT, WORDS, OUT = [os.path.abspath(x) for x in A[:5]]
S10, S11 = (749, 888), (888, 931)
sc = jlib.setup(SHOP, RIG, KIT, WORDS, S10[0], S11[1]); O = bpy.data.objects
cam = jlib.camera('cam_S10', 'S2_CAM_S10_A', 24.0)
cam.rotation_mode = 'XYZ'; cam.location = (-0.42, 0.86, 1.41); cam.rotation_euler = (math.pi / 2, 0, math.radians(10))   # K rickframe's solved S10 pose: cards already face it, so hand/prop placement holds after the chain
for k, (a, b) in (('S10', S10), ('S11', S11)):
    m = sc.timeline_markers.new(k, frame=a); m.camera = cam

def dup(name, new, delta=Vector((0, 0, 0)), coll=None):
    """copy a set object (and its children) as a shot prop, shifted by delta (world)"""
    src = O[name]; o = src.copy(); o.data = src.data.copy() if src.data else None; o.name = new
    (coll or bpy.context.scene.collection).objects.link(o); o.parent = None
    o.matrix_world = Matrix.Translation(delta) @ src.matrix_world
    for ch in src.children:
        c = dup(ch.name, new + '_' + ch.name.split('_')[-1].split('.')[0] + '%02d' % len(o.children), delta, coll)
        mw = c.matrix_world.copy(); c.parent = o; c.matrix_parent_inverse = o.matrix_world.inverted(); c.matrix_world = mw
    return o

PROPS = bpy.data.collections.new('PROPS_S10'); sc.collection.children.link(PROPS)
# ---------------- monk on a step behind the table ----------------
FX, FY = -0.80, 2.90
bpy.ops.mesh.primitive_cube_add(size=1); step = bpy.context.object; step.name = 'woodstep'
step.scale = (0.62, 0.30, 0.35); step.location = (FX, FY + 0.03, 0.175)   # limbroot arm band (0.30-0.375 m shoulder->mitten): shoulder ~0.38 m over the table top; bpy.ops.object.transform_apply(scale=True)
step.data.materials.append(O['S2_table_top'].data.materials[0])
for c in step.users_collection: c.objects.unlink(step)
PROPS.objects.link(step)
bev = step.modifiers.new('bev', 'BEVEL'); bev.width = 0.012; bev.segments = 2
FACES = ['neutral', 'determined', 'eager', 'happy', 'proud', 'smug', 'grin', 'innocent', 'blink', 'back', 'talkA', 'talkB', 'talkC', 'talkD']
mk = add_char('S10_monk', 'monk', cam, (FX, FY, jlib.ground(FX, FY)), FACES)
print('MONK on step z %.3f' % mk['root'].location.z)
show_char(mk, S10)
face_seq(mk, [(S10[0], 'happy'), (758, 'eager'), (770, 'innocent'), (781, 'grin'), (796, 'happy'), (806, 'eager'), (836, 'innocent'), (862, 'happy')], S10[1])
lean = mk['objs']['S10_monk_lean']; h = mk['objs']['S10_monk_h31']; hl = mk['objs']['S10_monk_h3-1']
q0, l0 = h.location.copy(), hl.location.copy()
sc.frame_set(S10[0]); bpy.context.view_layer.update()
LW = lean.matrix_world.copy()
def W(p):   # lean-local point -> world (build-time card orientation)
    return LW @ Vector(p)
TZ = 0.912 - LW.translation.z   # table top in lean-local z
print('lean z %.3f table top local %.3f' % (LW.translation.z, TZ))
# hero props on the table's back edge, in front of the hands (lean-local x, z; depth = table back edge)
PY = 2.63   # prop row: 9 cm in from the table's back edge, inside true 3D arm reach
def at_table(xl, zl=None):
    w = W((xl, 0, TZ if zl is None else zl)); return Vector((w.x, PY, w.z))
for n_ in ('S2_bowl.004', 'S2_bowl_fill', 'S2_whisk_handle', 'S2_tin_cup.008', 'S2_tin_cup.009', 'S2_tin_cup.010'):   # set copies of the hero props: hidden, one readable bowl/whisk/tin set
    for o_ in [O[n_]] + list(O[n_].children_recursive): o_.hide_render = True; o_.hide_viewport = True
for o_ in [O['S2_bowl.005']] + [o for o in O if o.name.split('.')[0] == 'S2_egg']: o_.matrix_world.translation.x += 0.17
bowl = dup('S2_bowl.004', 'S10_bowl', coll=PROPS); bowl.scale = [0.64 * v for v in bowl.scale]; bowl.matrix_world.translation = at_table(0.25) + Vector((0, -0.03, 0.0))
fill = dup('S2_bowl_fill', 'S10_bowl_fill', coll=PROPS); fill.scale = [0.62 * v for v in fill.scale]; fill.matrix_world.translation = at_table(0.25) + Vector((0, -0.03, 0.050))
BW = bowl.matrix_world.translation.copy(); RIM, CREAM = 0.996, 0.964
egg_t = dup('S2_egg', 'S10_egg_table', coll=PROPS); egg_t.matrix_world.translation = at_table(0.06) + Vector((0, 0, 0.03))
egg_h = dup('S2_egg', 'egg_S10', coll=PROPS)   # held props end in _S10: contactcheck/blcollide skip shot props
def link(o):
    for c in list(o.users_collection): c.objects.unlink(o)
    PROPS.objects.link(o); return o
def half(name, side):   # one half of a cracked shell: the set's egg cut at its middle, open edge up/inward
    import bmesh
    o = O['S2_egg'].copy(); o.data = O['S2_egg'].data.copy(); o.name = name; PROPS.objects.link(o); o.parent = None; o.matrix_world = Matrix.Diagonal((*O['S2_egg'].matrix_world.to_scale(), 1))
    bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 0, side), clear_inner=True)
    bm.to_mesh(o.data); bm.free(); sm_ = o.modifiers.new('shell', 'SOLIDIFY'); sm_.thickness = 0.06 * max(o.data.vertices[0].co.length, 0.001); return o
sh_h = [half('shellA_S10', 1), half('shellB_S10', -1)]; sh_t = [half('S10_shell_tableA', -1), half('S10_shell_tableB', -1)]
yolkm = jlib.mat('yolk', (0.95, 0.42, 0.03), 0.25)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.022, segments=24, ring_count=12); yolk = link(bpy.context.object); yolk.name = 'yolk_S10'; yolk.data.materials.append(yolkm); bpy.ops.object.shade_smooth()
# own whisk: oak handle, 5 steel wire loops hanging from it (the set's whisk has its wires off the handle axis); origin = grip
def whisk(name, suf):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.0085, depth=0.10, vertices=16); w = link(bpy.context.object); w.name = name; w.data.materials.append(O['S2_whisk_handle'].data.materials[0]); bpy.ops.object.shade_smooth()
    for i in range(5):
        cu = bpy.data.curves.new(name + 'w', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = 0.0016; sp = cu.splines.new('BEZIER'); sp.bezier_points.add(4)
        for bp, (x, z) in zip(sp.bezier_points, ((0.004, -0.045), (0.027, -0.105), (0, -0.140), (-0.027, -0.105), (-0.004, -0.045))):
            bp.co = (x, 0, z); bp.handle_left_type = bp.handle_right_type = 'AUTO'
        cu.materials.append(bpy.data.materials['S2_tin']); c = O.new('whiskwire%s%d%s' % (name[:3], i, suf), cu); PROPS.objects.link(c); c.parent = w; c.rotation_euler.z = math.pi * i / 5
    return w
wh_t = whisk('S10_whisk_rest', '_rest'); wh_h = whisk('whisk_S10', '_S10')
wh_t.rotation_euler = (math.radians(-8), math.radians(38), 0); bpy.context.view_layer.update()
wh_t.location = Vector((BW.x - 0.010, BW.y, CREAM - 0.002)) - wh_t.rotation_euler.to_matrix() @ Vector((0, 0, -0.128))
# tray of 3 big dough tins (K camera plan subject 'tray' = S10_tray)
tray = bpy.data.objects.new('S10_tray', None); PROPS.objects.link(tray); tray.location = at_table(-0.18) + Vector((0, 0, 0.004))
bpy.ops.mesh.primitive_cube_add(size=1); sheet = link(bpy.context.object); sheet.name = 'S10_tray_sheet'; sheet.scale = (0.34, 0.15, 0.012)
bpy.ops.object.transform_apply(scale=True); sheet.data.materials.append(bpy.data.materials['S2_tin']); sheet.parent = tray; sheet.location = (0, 0, 0.006)
TINS, BALLS, LINE = [], [], []
for i, dx in enumerate((-0.105, 0, 0.105)):
    for part in ('S2_tin_cup', 'S2_tin_dough'):
        p = dup(part, 'S10_tin%d_%s' % (i, part.split('_')[-1]), coll=PROPS); z = p.matrix_world.translation.z - 0.91
        p.parent = tray; p.matrix_parent_inverse = Matrix.Identity(4); p.scale = [1.2 * v for v in p.scale]; p.location = (dx, 0, 0.012 + 1.2 * z)
        if part.endswith('dough'): LINE.append(p)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.034, segments=24, ring_count=12); b_ = link(bpy.context.object); b_.name = 'S10_doughball%d' % i; bpy.ops.object.shade_smooth()
    b_.data.materials.append(O['S2_tin_dough'].data.materials[0]); b_.parent = tray; b_.matrix_parent_inverse = Matrix.Identity(4); b_.location = (dx, 0, 0.050); BALLS.append(b_)
    TINS.append(Vector((dx, 0, 0.056)))
for o_ in PROPS.objects: o_.hide_viewport = False
bpy.context.view_layer.update()
PRESS = (811, 821, 831)
key_hide(sheet, [S10]); [key_hide(o, [S10]) for o in tray.children if o not in BALLS and o not in LINE and o is not sheet]
for b_, l_, pf in zip(BALLS, LINE, PRESS):   # ball of dough -> pressed flat by the thumb -> thin lining in the tin
    key_hide(b_, [(S10[0], pf + 3)]); key_hide(l_, [(pf + 2, S10[1])])
    for f_, sc_, dz in ((pf - 1, (1.06, 0.98, 0.62), -0.006), (pf + 2, (1.12, 1.12, 0.30), -0.022)):
        b_.scale = sc_; b_.keyframe_insert('scale', frame=f_); b_.location.z = 0.056 + dz; b_.keyframe_insert('location', frame=f_)
for o in (bowl, fill, step): key_hide(o, [S10])
WG = 844   # right hand takes the whisk out of its lean in the bowl
key_hide(wh_t, [(S10[0], WG)]); [key_hide(c, [(S10[0], WG)]) for c in wh_t.children]
key_hide(egg_t, [(S10[0], 758)])
# ---------------- right hand: egg -> two taps on the rim -> crack, yolk drops -> shells on the table -> whisk in the cream ----------------
def to_h(p_world, f): return jlib.hand_world_to_local(h, p_world, f)
EG = Vector((0, -0.035, -0.022))   # egg in front of the mitten (hand axes = card axes)
EGG = to_h(egg_t.matrix_world.translation + Vector((0, 0.035, 0.022)), 758)
TAP = to_h(Vector((BW.x - 0.105, BW.y + 0.05, RIM + 0.052)), 770); OVER = to_h(Vector((BW.x - 0.02, BW.y + 0.035, RIM + 0.095)), 778)
SHP = at_table(0.06); SHELL = to_h(SHP + Vector((0, 0.04, 0.045)), 798); RESTR = to_h(Vector((BW.x - 0.135, BW.y + 0.07, 0.962)), 812)
UPV = Vector((0, 0, 0.035))
kloc(h, S10[0], EGG + UPV * 2); kloc(h, 755, EGG + UPV); kloc(h, 758, EGG); kloc(h, 759, EGG); kloc(h, 766, TAP + UPV); kloc(h, 769, TAP, 'LINEAR'); kloc(h, 771, TAP + UPV * 0.8)
kloc(h, 774, TAP, 'LINEAR'); kloc(h, 778, OVER); kloc(h, 791, OVER); kloc(h, 797, SHELL); kloc(h, 799, SHELL); kloc(h, 804, RESTR); kloc(h, 838, RESTR)
GRIP = to_h(wh_t.matrix_world.translation + Vector((0, 0.022, 0.0)), WG); kloc(h, WG, GRIP); kloc(h, WG + 1, GRIP)
wt = 0.128 * math.cos(math.radians(14)); WB = to_h(Vector((BW.x + 0.012, BW.y + 0.030, CREAM + wt)), 852)
f, n_ = 850, 0
while f <= S10[1]:   # stirring circles, 10 f a turn, wires stay in the cream
    an = 2 * math.pi * n_ / 5.0; kloc(h, f, WB + Vector((0.034 * math.cos(an), 0.026 * math.sin(an), 0.004 * math.sin(an))), 'LINEAR'); f += 2; n_ += 1
# left hand: rests on the tray edge, thumbs the three tins, rests again
def to_l(p, f): return jlib.hand_world_to_local(hl, p, f)
tw = tray.matrix_world.translation.copy()
RESTL = to_l(tw + Vector((0.0, 0.085, 0.045)), 760)
kloc(hl, S10[0], RESTL); kloc(hl, 802, RESTL)
for t, pf in zip((TINS[0], TINS[1], TINS[2]), PRESS):
    p = to_l(tw + t + Vector((0, 0.012, 0.030)), pf)
    kloc(hl, pf - 3, p + Vector((0, 0, 0.045))); kloc(hl, pf, p + Vector((0, 0, 0.012)), 'LINEAR'); kloc(hl, pf + 2, p + Vector((0, 0, -0.012))); kloc(hl, pf + 5, p + Vector((0, 0, 0.040)))
kloc(hl, 842, RESTL); kloc(hl, S10[1], RESTL)
hold(egg_h, h, (758, 778), off=tuple(EG)); hold(wh_h, h, (WG, S10[1]), off=(0.0, -0.022, 0.0)); wh_h.rotation_euler = (math.radians(4), math.radians(14), 0)
for c in wh_h.children: key_hide(c, [(WG, S10[1])])
for o_, sx in zip(sh_h, (-1, 1)):   # halves swing apart in the fingers
    hold(o_, h, (778, 798), off=tuple(EG)); o_.location = EG
    for f_, d, r in ((778, 0.0, 90), (781, 0.022, 130), (798, 0.022, 130)):
        o_.location = EG + Vector((sx * d, 0, 0)); o_.keyframe_insert('location', frame=f_); o_.rotation_euler = (0, math.radians(r if sx < 0 else r), 0); o_.keyframe_insert('rotation_euler', frame=f_)
for o_, dx, rz in zip(sh_t, (-0.030, 0.030), (0.4, -0.7)):
    o_.location = SHP + Vector((dx, 0.0, 0.029)); o_.rotation_euler = (0.25, 0.2 if dx < 0 else -0.25, rz); key_hide(o_, [(798, S10[1])])
YT = Vector((BW.x - 0.02, BW.y, RIM + 0.060)); YB = Vector((BW.x - 0.02, BW.y - 0.005, CREAM + 0.006))
key_hide(yolk, [(779, 854)]); kloc(yolk, 779, YT, 'LINEAR'); kloc(yolk, 781, YT, 'QUAD'); kloc(yolk, 787, YB); kloc(yolk, 848, YB)
for f_, z in ((779, 1.0), (783, 1.35), (787, 0.45), (789, 0.65), (848, 0.60), (854, 0.15)):
    yolk.scale = (1 / z ** 0.5, 1 / z ** 0.5, z) if z > 0.2 else (2.2, 2.2, z); yolk.keyframe_insert('scale', frame=f_)
# body joins the hand beats (fix 11): dip into each crack/press, lean into the push
w0 = lean.location.copy()
for f_, d in ((S10[0], (0, 0, 0)), (758, (0.006, 0, -0.012)), (769, (0.01, 0, -0.006)), (774, (0.01, 0, -0.01)), (790, (0.008, 0, 0)), (803, (0, 0, 0)),
              (811, (-0.012, 0, -0.012)), (816, (-0.006, 0, 0)), (821, (-0.006, 0, -0.012)), (826, (0, 0, 0)), (831, (0, 0, -0.012)), (842, (0.006, 0, 0)),
              (S10[1], (0.01, 0, -0.004))):
    kloc(lean, f_, w0 + 0.7 * Vector(d))
CONTACTS = [{'shot': 'S10', 'char': 'S10_monk', 'hand': 'h31', 'prop': 'egg_S10', 'grab': 758, 'release': 778, 'kind': 'hold'},
            {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h31', 'prop': 'whisk_S10', 'grab': WG, 'release': S10[1], 'kind': 'hold'}] + [
            {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h3-1', 'prop': 'S10_doughball%d' % i, 'grab': pf, 'release': pf + 2, 'kind': 'push'} for i, pf in enumerate(PRESS)]
# ---------------- S11 insert: oven tray out of the mouth on a peel ----------------
ot = O['S2_oven_tray']; o0 = ot.location.copy()
kloc(ot, S10[0], o0); kloc(ot, 903, o0); kloc(ot, 925, o0 + Vector((0.66, 0, 0.0))); kloc(ot, S11[1], o0 + Vector((0.66, 0, 0.0)))   # blade lands on the sill
bpy.ops.mesh.primitive_cube_add(size=1); blade = bpy.context.object; blade.name = 'S11_peel_blade'; blade.scale = (0.50, 0.36, 0.008)
bpy.ops.object.transform_apply(scale=True); blade.data.materials.append(O['S2_paddle_blade'].data.materials[0])
bpy.ops.mesh.primitive_cylinder_add(radius=0.017, depth=1.6, vertices=12); hdl = bpy.context.object; hdl.name = 'S11_peel_handle'
hdl.data.materials.append(O['S2_paddle_handle'].data.materials[0])
for o in (blade, hdl):
    for c in o.users_collection: c.objects.unlink(o)
    PROPS.objects.link(o); o.parent = ot; o.matrix_parent_inverse = Matrix.Identity(4)
blade.location = (0, 0, -0.016); hdl.location = (1.03, 0, 0.18); hdl.rotation_euler = (0, math.radians(90 - 12.5), 0)
key_hide(blade, [S11]); key_hide(hdl, [S11])
sub = bpy.data.objects.new('S11_oven', None); PROPS.objects.link(sub); sub.location = (-1.80, 3.0, 1.10)   # K subject 'oven' (mouth)
ref = bpy.data.meshes.new('S11_oven_ref'); ref.from_pydata([(x, y, z) for x in (0, .01) for y in (-.35, .35) for z in (-.25, .35)], [], [])   # points only: gives K's rickframe the oven mouth's size, renders nothing
ro = bpy.data.objects.new('S11_oven_ref', ref); PROPS.objects.link(ro); ro.location = sub.location
bpy.ops.mesh.primitive_cube_add(size=1); ln = bpy.context.object; ln.name = 'oven_liner'; ln.scale = (0.17, 0.03, 0.32); ln.location = (-1.855, 3.290, 1.07)
bpy.ops.object.transform_apply(scale=True); ln.data.materials.append(bpy.data.materials['S2_brick_soot'])   # plugs the open slot between oven face and dome (read as a black hole in S11)
key_hide(bpy.data.objects['S2_oven_shimmer'], [S10])   # the heat-shimmer glass tears the flames in the S11 close-up
for c in ln.users_collection: c.objects.unlink(ln)
PROPS.objects.link(ln)
wk = bpy.data.objects.new('S10_work', None); PROPS.objects.link(wk); wk.location = (tray.location * 0.45 + bowl.matrix_world.translation * 0.55)   # K crash target: between tray and bowl
# S11 insert sits at the oven mouth: the fire lights clip to white there under Standard; x0.22 so the tarts and their black spots read
for n_ in ('S2_oven_fire_CHR', 'S2_oven_fire_in'):
    L_ = O[n_].data; ds = [d for d in (L_.animation_data.drivers if L_.animation_data else []) if d.data_path == 'energy']
    if ds: ds[0].driver.expression = '(%s if frame >= %d else 1.0)*(%s)' % (0.05 if n_.endswith('CHR') else 0.22, S11[0], ds[0].driver.expression)
    else:
        e_ = L_.energy
        for f_, v_ in ((S11[0] - 1, e_), (S11[0], e_ * 0.22)): L_.energy = v_; L_.keyframe_insert('energy', frame=f_)
    print('S11 FIRE', n_, 'driver' if ds else 'keys')
TURN = {'S10_monk': {'keys': [[S10[0], 0], [S10[1], 0]], 'kind': 'A'}}
jlib.finish(sc, OUT, TURN, CONTACTS, {'S10': [S10[0], S11[1]]}, cam)
