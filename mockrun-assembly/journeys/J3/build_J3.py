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
FX, FY = -0.80, 3.00
bpy.ops.mesh.primitive_cube_add(size=1); step = bpy.context.object; step.name = 'woodstep'
step.scale = (0.62, 0.46, 0.38); step.location = (FX, FY, 0.19)   # limbroot arm band (0.30-0.375 m shoulder->mitten): shoulder ~0.38 m over the table top; bpy.ops.object.transform_apply(scale=True)
step.data.materials.append(O['S2_table_top'].data.materials[0])
for c in step.users_collection: c.objects.unlink(step)
PROPS.objects.link(step)
bev = step.modifiers.new('bev', 'BEVEL'); bev.width = 0.012; bev.segments = 2
FACES = ['neutral', 'determined', 'eager', 'happy', 'proud', 'smug', 'grin', 'innocent', 'blink', 'back', 'talkA', 'talkB', 'talkC', 'talkD']
mk = add_char('S10_monk', 'monk', cam, (FX, FY, jlib.ground(FX, FY)), FACES)
print('MONK on step z %.3f' % mk['root'].location.z)
show_char(mk, S10)
face_seq(mk, [(S10[0], 'determined'), (762, 'eager'), (778, 'determined'), (796, 'happy'), (808, 'eager'), (840, 'determined'),
              (866, 'proud'), (881, 'happy')], S10[1])
lean = mk['objs']['S10_monk_lean']; h = mk['objs']['S10_monk_h31']; hl = mk['objs']['S10_monk_h3-1']
q0, l0 = h.location.copy(), hl.location.copy()
sc.frame_set(S10[0]); bpy.context.view_layer.update()
LW = lean.matrix_world.copy()
def W(p):   # lean-local point -> world (build-time card orientation)
    return LW @ Vector(p)
TZ = 0.912 - LW.translation.z   # table top in lean-local z
print('lean z %.3f table top local %.3f' % (LW.translation.z, TZ))
# hero props on the table's back edge, in front of the hands (lean-local x, z; depth = table back edge)
def at_table(xl, zl=None):
    w = W((xl, 0, TZ if zl is None else zl)); return Vector((w.x, 2.62, w.z))
for n_ in ('S2_bowl.004', 'S2_bowl_fill', 'S2_whisk_handle', 'S2_tin_cup.008', 'S2_tin_cup.009', 'S2_tin_cup.010'):   # set copies of the hero props: hidden, one readable bowl/whisk/tin set
    for o_ in [O[n_]] + list(O[n_].children_recursive): o_.hide_render = True; o_.hide_viewport = True
for o_ in [O['S2_bowl.005']] + [o for o in O if o.name.split('.')[0] == 'S2_egg']: o_.matrix_world.translation.x += 0.17
bowl = dup('S2_bowl.004', 'S10_bowl', coll=PROPS); bowl.scale = [0.8 * v for v in bowl.scale]; bowl.matrix_world.translation = at_table(0.28) + Vector((0, 0, 0.0))
fill = dup('S2_bowl_fill', 'S10_bowl_fill', coll=PROPS); fill.scale = [0.78 * v for v in fill.scale]; fill.matrix_world.translation = at_table(0.28) + Vector((0, 0, 0.060))
egg_t = dup('S2_egg', 'S10_egg_table', coll=PROPS); egg_t.matrix_world.translation = at_table(0.09) + Vector((0, 0, 0.03))
egg_h = dup('S2_egg', 'egg_S10', coll=PROPS)   # held props end in _S10: contactcheck/blcollide skip shot props
wh_t = dup('S2_whisk_handle', 'S10_whisk_table', coll=PROPS); wh_t.matrix_world.translation = at_table(0.09) + Vector((0, -0.17, 0.03))
wh_t.scale = [0.75 * v for v in wh_t.scale]
wh_h = dup('S2_whisk_handle', 'whisk_S10', coll=PROPS)
for i_, c_ in enumerate(wh_h.children): c_.name = 'whiskwire%02d_S10' % i_
wh_h.scale = [0.75 * v for v in wh_h.scale]
# tray of 6 dough tins (K camera plan subject 'tray' = S10_tray)
tray = bpy.data.objects.new('S10_tray', None); PROPS.objects.link(tray); tray.location = at_table(-0.22) + Vector((0, -0.02, 0.004))
bpy.ops.mesh.primitive_cube_add(size=1); sheet = bpy.context.object; sheet.name = 'S10_tray_sheet'; sheet.scale = (0.30, 0.20, 0.012)
bpy.ops.object.transform_apply(scale=True); sheet.data.materials.append(bpy.data.materials['S2_tin'])
for c in sheet.users_collection: c.objects.unlink(sheet)
PROPS.objects.link(sheet); sheet.parent = tray; sheet.location = (0, 0, 0.006)
TINS = []
for i, (dx, dy) in enumerate([(-0.08, -0.05), (0, -0.05), (0.08, -0.05), (-0.08, 0.05), (0, 0.05), (0.08, 0.05)]):
    for part in ('S2_tin_cup', 'S2_tin_dough', 'S2_tin_dough_top'):
        p = dup(part, 'S10_tin%d_%s' % (i, part.split('_')[-1]), coll=PROPS); z = p.matrix_world.translation.z - 0.91
        p.parent = tray; p.matrix_parent_inverse = Matrix.Identity(4); p.location = (dx, dy, 0.012 + z)
    TINS.append(Vector((dx, dy, 0.012)))
for o_ in PROPS.objects: o_.hide_viewport = False
bpy.context.view_layer.update()
key_hide(sheet, [S10]); [key_hide(o, [S10]) for o in tray.children if o is not sheet]
for o in (bowl, fill, step): key_hide(o, [S10])
key_hide(wh_t, [(S10[0], 804), (836, S10[1])]); [key_hide(c, [(S10[0], 804), (836, S10[1])]) for c in wh_t.children]
key_hide(egg_t, [(S10[0], 778)])
# ---------------- right hand: egg -> crack -> whisk -> thumbs in tins -> push tray toward the oven ----------------
f_baked = wf('baked', 760)
def to_h(p_world, f): return jlib.hand_world_to_local(h, p_world, f)
EGG = to_h(egg_t.matrix_world.translation + Vector((0, 0.30, 0.01)), 778)   # mitten on the card plane over the egg
BOWL = to_h(bowl.matrix_world.translation + Vector((0, 0.32, 0.09)), 788)
WHK = to_h(wh_t.matrix_world.translation + Vector((0, 0.36, 0.03)), 804)
kloc(h, S10[0], q0); kloc(h, f_baked + 3, q0); kloc(h, 776, EGG + Vector((0, 0, 0.03))); kloc(h, 778, EGG)
kloc(h, 788, BOWL); kloc(h, 791, BOWL + Vector((0, 0, -0.035)), 'LINEAR'); kloc(h, 793, BOWL); kloc(h, 795, BOWL + Vector((0, 0, -0.04)), 'LINEAR')
kloc(h, 798, BOWL + Vector((0, 0, 0.02)))
kloc(h, 802, WHK + Vector((0, 0, 0.04))); kloc(h, 804, WHK)
WB = BOWL + Vector((0, 0, -0.02))
f = 808
for i in range(4):   # whisk loops over the bowl (card plane: x/z ellipse), ~6 f each
    for k, (dx, dz) in enumerate(((0.025, 0), (0, -0.015), (-0.025, 0), (0, 0.015))):
        kloc(h, f + int(k * 1.5), WB + Vector((dx, 0, dz)), 'LINEAR')
    f += 6
kloc(h, 834, WHK + Vector((0, 0, 0.03))); kloc(h, 836, WHK)
kloc(h, 842, q0); kloc(h, S10[1], q0)
# left hand: thumbs two tins, then pushes the tray toward the oven (its reach covers the oven side of the table)
def to_l(p, f): return jlib.hand_world_to_local(hl, p, f)
kloc(hl, S10[0], l0); kloc(hl, 780, l0); kloc(hl, 786, l0 + Vector((0.03, 0, 0.05))); kloc(hl, 828, l0 + Vector((0.03, 0, 0.05)))
for i, t in enumerate((TINS[2], TINS[1], TINS[2])):
    p = to_l(tray.matrix_world @ t + Vector((0, 0.28, 0.04)), 840)
    kloc(hl, 838 + 8 * i, p + Vector((0, 0, 0.05))); kloc(hl, 841 + 8 * i, p, 'LINEAR'); kloc(hl, 843 + 8 * i, p + Vector((0, 0, 0.03)))
PUSH = 0.14; tw = tray.matrix_world.translation.copy()
EDGE = to_l(tw + Vector((0.16, 0.28, 0.03)), 864); E2 = to_l(tw + Vector((0.16 - PUSH, 0.28, 0.03)), 864)
kloc(hl, 864, EDGE); kloc(hl, 868, EDGE); kloc(hl, 881, E2); kloc(hl, S10[1], E2)
t0 = tray.location.copy(); kloc(tray, 868, t0); kloc(tray, 881, t0 + Vector((-PUSH, 0, 0)))
hold(egg_h, h, (778, 796), off=(0.0, 0.006, 0.035)); hold(wh_h, h, (804, 836), off=(0.0, 0.006, 0.05))
for c in wh_h.children: key_hide(c, [(804, 836)])
# body joins the hand beats (fix 11): dip into each crack/press, lean into the push
w0 = lean.location.copy()
for f_, d in ((S10[0], (0, 0, 0)), (777, (0.01, 0, -0.012)), (791, (0, 0, -0.015)), (796, (0, 0, 0)), (812, (0.008, 0, -0.006)), (820, (-0.008, 0, -0.004)),
              (828, (0.008, 0, -0.006)), (843, (0.01, 0, -0.015)), (850, (0.01, 0, -0.015)), (857, (0.012, 0, -0.015)), (866, (0, 0, 0)),
              (878, (-0.025, 0, -0.01)), (S10[1], (-0.02, 0, -0.005))):
    kloc(lean, f_, w0 + 0.7 * Vector(d))
CONTACTS = [{'shot': 'S10', 'char': 'S10_monk', 'hand': 'h31', 'prop': 'egg_S10', 'grab': 778, 'release': 796, 'kind': 'hold'},
            {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h31', 'prop': 'whisk_S10', 'grab': 804, 'release': 836, 'kind': 'hold'},
            {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h3-1', 'prop': 'S10_tray_sheet', 'grab': 868, 'release': 881, 'kind': 'push'}]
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
