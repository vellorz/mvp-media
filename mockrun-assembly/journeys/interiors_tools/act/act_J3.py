# act_J3.py: S10 + S11 acting for the owner's revision notes of Dec 22 (plans_v2/SCENE_PLANS_v2.md C). Run on J3 before shadowfix.
import sys, bpy, math, json, bmesh
sys.path.insert(0, '/home/user/j'); sys.path.insert(0, '/home/user/j/act')
import jlib, actlib as A, setclean
from actlib import T, W, B, between, vis, Track
from mathutils import Vector, Matrix
O = A.bind(); setclean.run(O); jlib.O = O; F0, C11, F1 = 749, 888, 931; jlib.G.update(F0=F0, F1=F1); sc = bpy.context.scene; P = bpy.data.collections['PROPS_S10']
sc.frame_set(760); wl = lambda n: O[n].matrix_world.translation.copy()
for n in ('S2_bigoven1_fire_CHR_S19', 'S2_bigoven2_fire_CHR_S19'): O[n].hide_render = True
m = A.Actor('S10_monk', 'monk', F0, F1); mk = O['S10_monk']; R0 = Vector((-0.80, 2.90, 0.35))
BW, EGt, TR = wl('S10_bowl'), wl('S10_egg_table'), wl('S10_tray'); RIM, CREAM = 0.996, 0.964
# ---- props: new times ----
GR, T1, T2, CR, SH = 772, 778, 783, 787, 798      # egg: grab, two taps, crack, shells down
PRESS = (809, 817, 825); WG = 845                  # thumb into each tin; spoon taken
def rekey(o, path, mp):   # move old keys to new frames
    for fc in o.animation_data.action.fcurves:
        if fc.data_path == path:
            for k in fc.keyframe_points: k.co.x = mp(k.co.x)
            fc.update()
def child(o, hand):
    for c in o.constraints:
        if c.type == 'CHILD_OF': c.target = O[hand]
OP = (811, 821, 831)
for i, (a, b) in enumerate(zip(OP, PRESS)):
    for n in ('S10_doughball%d' % i, 'S10_tin%d_dough' % i):
        o = O[n]; A.own_action(o)
        for p in ('scale', 'location'): rekey(o, p, lambda x, d=b - a: x + d if x > F0 else x)
    vis(O['S10_doughball%d' % i], [(F0, b + 3)], F0, F1); vis(O['S10_tin%d_dough' % i], [(b + 2, C11)], F0, F1)
for o in list(O['S10_tray'].children):
    if 'cup' in o.name or 'sheet' in o.name: vis(o, [(F0, C11)], F0, F1)
hN = 'S10_monk_h3-1'
vis(O['S10_egg_table'], [(F0, GR)], F0, F1); vis(O['egg_S10'], [(GR, CR)], F0, F1); child(O['egg_S10'], hN)
for n in ('shellA_S10', 'shellB_S10'):
    o = O[n]; child(o, hN); vis(o, [(CR, SH)], F0, F1)
    for p in ('location', 'rotation_euler'): rekey(o, p, lambda x: x + CR - 778 if x < 790 else x)
y = O['yolk_S10']; vis(y, [(CR + 1, 857)], F0, F1)
for p in ('location', 'scale'): rekey(y, p, lambda x: x + CR - 778 if x < 800 else x + 2)
for n in [o.name for o in O if 'whisk' in o.name.lower() and 'S10' in o.name] + ['whiskwireS10%d_rest' % i for i in range(5)]: vis(O[n], [], F0, F1)
for o in [o for o in O if 'whisk' in o.name.lower() and o.name.endswith('_rest')]: bpy.data.objects.remove(o)   # never used, lay in the spoon
# wooden spoon (his spoon): grip at the origin, bowl end 15 cm below, a little cream on it
def ball(bm, z, s, y=0): bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1, matrix=Matrix.Translation((0, y, z)) @ Matrix.Diagonal((*s, 1)))
def mesh(name, bm, mat):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat); [setattr(p, 'use_smooth', True) for p in me.polygons]; o = O.new(name, me); P.objects.link(o); return o
def spoon(name):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=.0075, radius2=.0095, depth=.23, matrix=Matrix.Translation((0, 0, -.02))); ball(bm, -.145, (.026, .011, .036))
    return mesh(name, bm, O['S2_whisk_handle'].data.materials[0])
sr, sh = spoon('S10_spoon_rest'), spoon('spoon_S10')
TIP = Vector((BW.x + .005, BW.y, CREAM + .012)); rr = Matrix.Rotation(math.radians(-36), 3, 'Y'); sr.rotation_euler = (0, math.radians(-36), 0); sr.location = TIP - rr @ Vector((0, 0, -.165))
vis(sr, [(F0, WG)], F0, F1); jlib.hold(sh, O[hN], (WG, C11), off=(0, -.022, 0)); vis(sh, [(WG, C11)], F0, F1)
# he fills the three tins (checks thread 21:40Z: no cream ever went into a cup): scoops, tips the spoon over one tin after the other
FILL = ((2, 863), (1, 867), (0, 871)); ANG = Track([(WG, -36.), (WG + 6, -14.), (859, -14.), (861, 25.), *[k for i, f in FILL for k in ((f, 66.), (f + 2, 66.), (f + 3, 42.))], (881, 192.), (C11, 188.)])
for f in range(WG, C11 + 1): sh.rotation_euler = (0, math.radians(ANG(f)), 0); sh.keyframe_insert('rotation_euler', frame=f)
bm = bmesh.new(); ball(bm, -.153, (.027, .012, .029), -.004); cr = mesh('spooncream_S10', bm, O['S10_bowl_fill'].data.materials[0]); cr.parent = sh; vis(cr, [(WG + 6, C11)], F0, F1)
for f, k in ((WG, 1.), (863, 1.), (865, .86), (867, .86), (869, .70), (871, .70), (873, .5), (C11, .5)): cr.scale = (k, 1, k); cr.location = (0, -.001, -.153 * (1 - k)); cr.keyframe_insert('scale', frame=f); cr.keyframe_insert('location', frame=f)
TINX = lambda i: TR + Vector((-.105 + .105 * i, 0, 0))
for i, f in FILL:
    bm = bmesh.new(); ball(bm, 0, (.036, .036, .016)); o = mesh('S10_tin%d_cream' % i, bm, O['S10_bowl_fill'].data.materials[0]); o.location = TINX(i) + Vector((0, 0, .049))
    for g, k in ((f, .25), (f + 1, .7), (f + 2, 1.), (f + 3, 1.08), (f + 5, 1.)): o.scale = (min(k, 1.), min(k, 1.), k); o.keyframe_insert('scale', frame=g)
    vis(o, [(f + 1, C11)], F0, F1)
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=14, radius1=.0065, radius2=.011, depth=.05, matrix=Matrix.Translation((0, 0, .025))); q = mesh('S10_pour%d' % i, bm, O['S10_bowl_fill'].data.materials[0]); q.location = TINX(i) + Vector((0, 0, .058)); vis(q, [(f, f + 3)], F0, F1)
# ---- S11: peel ----
TX0 = -2.25; ot = O['S2_oven_tray']; PULL = Track([(888, 0.), (894, 0.), (899, .30), (904, .60), (F1, .60)]); o0 = ot.location.copy(); A.own_action(ot); A.clear(ot, ('location',))
A.bake(ot, 'location', {f: tuple(o0 + Vector((PULL(f), 0, .010) if f >= 888 else (0, 0, 0))) for f in range(F0, F1)})
hd = O['S11_peel_handle']; SL = 3.0; hd.rotation_euler = (0, math.radians(90 - SL), 0); hd.location = (1.03, 0, .050)   # flat handle: crosses his belly, not his face
GO = .60; gz = .955 + .050 + (GO - 1.03) * math.tan(math.radians(SL)); ZS = .24
st = O['woodstep'].copy(); st.data = O['woodstep'].data.copy(); st.animation_data_clear(); st.name = 'S11_step'; P.objects.link(st); st.scale = (st.scale[0] * .84 / .62, st.scale[1], st.scale[2] * ZS / .35); st.location = (-1.09, 3.19, ZS / 2); vis(st, [(C11, F1)], F0, F1); vis(O['woodstep'], [(F0, C11)], F0, F1)
gl = bpy.data.lights.new('S11_glow', 'POINT'); gl.color = (1, .50, .20); gl.shadow_soft_size = .15; go = O.new('S11_glow', gl); P.objects.link(go); go.location = (-1.60, 2.80, 1.22)
for f, e in ((C11 - 1, 0), (C11, 9), (896, 9), (904, 5), (F1, 5)): gl.energy = e; gl.keyframe_insert('energy', frame=f)
SLIDE = Track([(888, .165), (891, .155), (897, .13), (904, 0.), (F1, 0.)])   # he stands clear of the brick arch, so he starts further back on the handle
bl_ = bpy.data.lights.new('S11_counter', 'POINT'); bl_.color = (1, .78, .55); bl_.shadow_soft_size = .30; bo = O.new('S11_counter', bl_); P.objects.link(bo); bo.location = (-.75, 3.70, 1.15); rc = bpy.data.collections.new('S11_counter_only'); bo.light_linking.receiver_collection = rc
for o_ in list(O):
    if o_.name.startswith('S2_counter'): rc.objects.link(o_)
#   # lifts the counter behind him, so his dark arms read; not on the cards
for f, e in ((C11 - 1, 0), (C11, 45)): bl_.energy = e; bl_.keyframe_insert('energy', frame=f)
for fc in bl_.animation_data.action.fcurves: [setattr(k, 'interpolation', 'CONSTANT') for k in fc.keyframe_points]
def GRIP(f, M): return M.inverted() @ Vector((TX0 + PULL(f) + GO + SLIDE(f), 2.948, gz + .004 + SLIDE(f) * math.tan(math.radians(SL))))
lf = O['S2_oven_fire_CHR'].data; dr = [d for d in (lf.animation_data.drivers if lf.animation_data else []) if d.data_path == 'energy']   # burnt out the dough and the table edge once the camera looks that way
if dr: dr[0].driver.expression = '(0.30 if frame < %d else 1.0)*(%s)' % (C11, dr[0].driver.expression); print('FIRE', dr[0].driver.expression)
else: print('FIRE no driver', lf.energy, lf.animation_data)
# ---- body ----
m.marks = [(832, 'flour'), (897, 'soot')]   # wipes his hand on the robe, looks into the oven
m.turns([(749, 0), (768, 15), (770, 30), (800, 15), (801, 0), (802, -15), (804, -30), (838, -15), (839, 0), (841, 15), (842, 30), (858, 15), (859, 0), (861, -15), (875, 0), (888, -45), (917, -30), (919, 0)])
m.opens(1, [(921, F1)])
m.faces([(749, 'sly@F'), (755, 'determined@F'), (766, 'grin@F'), (769, 'eager@QR'), (776, 'focus@QR'), (787, 'surprise@QR'), (791, 'beam_open@QR'), (800, 'happy@F'), (803, 'focus@QL'),
         (827, 'content@QL'), (838, 'eager@F'), (841, 'determined@QR'), (849, 'focus@QR'), (859, 'focus@F'), (861, 'focus@QL'), (870, 'happy@QL'), (875, 'happy@F'), (878, 'proud@F'),
         (888, 'hope@QL'), (892, 'heat_blast@QL'), (897, 'determined@QL'), (904, 'happy@QL'), (906, 'content@QL'), (911, 'surprise@QL'), (916, 'skeptical@QL'), (919, 'skeptical@F'), (922, 'smug_grin@F')], blinks=(814, 853, 883))
z = Track([(749, 0.), (767, 0.), (770, .025), (773, 0.), (800, 0.), (803, .025), (806, 0.), (838, 0.), (841, .025), (844, 0.), (857, 0.), (860, .022), (863, 0.), (F1, 0.)])   # S11: planted, only the body works
x = Track([(749, 0.), (766, -.012), (773, .10), (799, .10), (806, -.12), (811, -.12), (817, -.08), (825, -.04), (837, -.05), (844, .11), (857, .11), (863, .0), (874, -.015), (881, .0), (F1, .0)])
whole = lambda f: Vector((x(f), 0, z(f)))
RT = Track([(888, -1.115), (F1, -1.115)])   # both feet stay where they are, he leans in and heaves back
root = lambda f: R0 if f < C11 else Vector((RT(f), 3.16, ZS))
def stir(f):   # one turn of the spoon in 9 f, hips go the other way
    u = max(0, min(1, (f - 849) / 3.0)) * max(0, min(1, (860 - f) / 3.0)); a = 2 * math.pi * (f - 849) / 9.0; return u * math.cos(a), u * math.sin(a)
Lx = T((749, (0, 0, 0)), (752, (-.012, 0, -.006)), (758, (.012, 0, -.004)), (763, (.016, 0, 0)), (768, (-.02, 0, -.012)), (GR, (.03, 0, -.045)), (775, (.0, 0, 0)), (T1, (.035, 0, -.02), 'L'), (780, (.0, 0, .006)), (T2, (.04, 0, -.028), 'L'),
       (785, (.03, 0, -.01)), (CR + 1, (.02, 0, .012)), (794, (-.01, 0, .004)), (SH, (.02, 0, -.045)), (802, (.0, 0, .0)),
       *[k for p in PRESS for k in ((p - 4, (-.005, 0, .008)), (p, (-.03, 0, -.045), 'L'), (p + 2, (-.03, 0, -.048)))], (832, (.02, 0, .006)), (838, (.02, 0, .0)), (WG, (.03, 0, -.02)), (850, (.02, 0, -.012)), (857, (.02, 0, -.02)), (863, (-.015, 0, -.022)), (871, (-.022, 0, -.026)), (874, (-.018, 0, -.022)), (877, (.0, 0, -.02)), (882, (0, 0, .014)), (887.4, (0, 0, .01)),
       (887.6, (-.05, 0, -.05)), (893, (-.10, 0, -.09)), (896, (-.10, 0, -.045)), (900, (.05, 0, -.01)), (904, (.03, 0, 0)), (907, (-.12, 0, -.07)), (908, (-.10, 0, -.055)), (910, (-.13, 0, -.075)), (913, (-.02, 0, .02)), (917, (.0, 0, 0)), (921, (0, 0, -.012)), (924, (0, 0, .014)), (F1, (0, 0, .010)))
lean = lambda f: Lx(f) + Vector((-.026 * stir(f)[0], 0, -.010 * stir(f)[1]))
tl = Track([(749, -2.), (753, -5.), (758, 3.), (763, 6.), (767, -4.), (GR, 9.), (775, 1.), (T1, 8., 'L'), (780, 0.), (T2, 10., 'L'), (CR + 1, 2.), (794, -5.), (SH, 8.), (802, 0.),
            *[k for p in PRESS for k in ((p - 4, 1.), (p, -9., 'L'), (p + 2, -9.))], (832, 5.), (838, 4.), (WG, 7.), (850, 4.), (857, 5.), (863, -5.), (871, -7.), (874, -5.), (877, 0.), (882, -4.), (887.4, -3.),
            (887.6, -9.), (893, -20.), (896, -20.), (900, 9.), (904, 4.), (907, -19.), (908, -16.), (910, -23.), (913, 3.), (917, 3.), (921, 0.), (924, 5.), (F1, 4.)])
tilt = lambda f: tl(f) - 4.5 * stir(f)[0]
head = T((749, (0, 0, 0)), (GR, (.02, 0, -.02)), (775, (0, 0, 0)), (T1, (.03, 0, -.015), 'L'), (780, (.01, 0, 0)), (T2, (.03, 0, -.02), 'L'), (CR + 1, (0, 0, .02)), (SH, (.02, 0, -.015)), (802, (0, 0, 0)), *[k for p in PRESS for k in ((p - 4, (-.01, 0, 0)), (p, (-.035, 0, -.02), 'L'))],
         (832, (.0, 0, .01)), (WG, (.02, 0, -.01)), (873, (.02, 0, -.01)), (882, (0, 0, .015)), (887.4, (0, 0, .01)), (887.6, (-.05, 0, -.01)), (896, (-.06, 0, -.015)), (900, (.03, 0, 0)), (907, (-.05, 0, -.015)), (910, (-.06, 0, -.02)), (913, (.02, 0, .012), 'L'), (917, (.01, 0, .0)), (921, (0, 0, -.005)), (924, (0, 0, .022)), (F1, (0, 0, .020)))
ht = Track([(749, -3.), (758, -6.), (763, 6.), (768, 0.), (GR, 6.), (T2, 5.), (CR + 1, -4.), (SH, 5.), (802, 0.), (811, -6.), (820, -3.), (832, 7.), (838, 0.), (850, 5.), (857, 2.), (863, -5.), (867, -3.), (871, -6.), (874, -2.), (882, -6.), (887.4, -5.), (887.6, -5.), (896, -6.), (900, 3.), (907, -6.), (913, 5., 'L'), (917, -8.), (921, 0.), (925, 11.), (F1, 10.)])
# ---- hands ----
eg = EGt + Vector((0, .035, .022)); tap = Vector((BW.x - .100, BW.y + .05, RIM + .050)); over = Vector((BW.x - .02, BW.y + .035, RIM + .100)); shell = EGt + Vector((0, .01, .015)); up = Vector((0, 0, .06))
REL, RER = B(-.105, -.115, .055), B(.128, -.075, -.085); HIP = B(.155, -.05, .015); PICK = W(sr.location + Vector((0, .022, 0)))   # near hand on the rope belt, the other one hangs: never two mirrored arms
def stirp(f, M):
    c, s = stir(f); t = Vector((BW.x + .012 + .036 * c, BW.y + .012 + .026 * s, CREAM + .010)); return M.inverted() @ (t + Vector((-.145 * math.sin(math.radians(14)), .022, .145 * math.cos(math.radians(14)))))
TIPT = T((859, tuple(Vector((BW.x + .012, BW.y + .012, CREAM + .012)))), (861, (BW.x - .13, BW.y + .02, 1.085)), *[k for i, f in FILL for k in ((f, tuple(TINX(i) + Vector((0, 0, .112)))), (f + 2, tuple(TINX(i) + Vector((0, 0, .110)))), (f + 3, tuple(TINX(i) + Vector((-.045, 0, .125)))))][:-1], (874, tuple(TINX(0) + Vector((-.02, 0, .13)))))
def pourp(f, M):
    a = math.radians(ANG(f)); return M.inverted() @ (TIPT(f) + Vector((.153 * math.sin(a), .022, .153 * math.cos(a))))
# sleeves: 0 = down to 3/4 of the arm, 1 = rolled above the elbow; each arm goes up in two pulls while the other hand holds the hem (SLEEVE is written to the scene for sleeves.py)
ROLL = {-1: (752, 757), 1: (763, 768)}   # the same three folds as track C's sleeves.py --roll "-1=752:0,757:1;1=762:0,767:1"
def SLEEVE(d, f):
    a, b = ROLL[d]; r = max(0., min(1., (f - a) / (b - a))); n = math.floor(r * 3 + 1e-6); q = r * 3 - n; return 1. if r >= 1 else (n + (3 * (q / .7) ** 2 - 2 * (q / .7) ** 3 if q < .7 else 1.)) / 3
HEM = lambda d, f: .69 - .28 * SLEEVE(d, f)
UPL, UPR = B(-.235, -.16, .225), B(.245, -.16, .195)
def pull(d): return lambda f, M: m.armpt(d, f, M, HEM(d, f), {-1: UPL, 1: UPR}[d]) + Vector((0, -.028, 0))
left = between((749, B(-.205, -.15, .165)), (752, UPL), (757, UPL), (759, B(-.212, -.18, .14)), (761, B(-.155, -.20, .055)), (763, pull(1)), (767, pull(1)), (770, W(eg + up)), (GR, W(eg)), (775, W(tap + up)), (T1, W(tap), 'L'), (780, W(tap + up)), (T2, W(tap), 'L'), (785, W((tap + over) / 2 + Vector((0, -.075, .02)))), (CR, W(over)), (794, W(over)),
               (SH, W(shell)), (SH + 1, W(shell)), (801, REL), (840, REL), (WG, PICK), (WG + 1, PICK), (851, stirp), (859, stirp), (861, pourp), (873, pourp), (875, B(-.215, -.145, .045)), (878, B(-.26, -.13, .115)), (881, B(-.262, -.12, .175)), (C11, B(-.262, -.12, .18)))
WIPE = lambda dz: B(-.004, -.145, .165 + dz)   # where wear.py prints the flour
tin = lambda i, h: W(TR + Vector((-.105 + .105 * i, .012, .086 + h)))
right = between((749, B(.05, -.17, .0)), (752, pull(-1)), (757, pull(-1)), (760, B(.19, -.185, .09)), (762, B(.235, -.17, .165)), (764, UPR), (768, UPR), (773, RER), (800, RER), (PRESS[0] - 3, tin(0, .06)), (PRESS[0], tin(0, .004), 'L'), (PRESS[0] + 3, tin(0, -.012)),
                (PRESS[1] - 3, tin(1, .055)), (PRESS[1], tin(1, .004), 'L'), (PRESS[1] + 3, tin(1, -.012)), (PRESS[2] - 3, tin(2, .055)), (PRESS[2], tin(2, .004), 'L'), (PRESS[2] + 3, tin(2, -.012)), (831, WIPE(.035)), (834, WIPE(-.035), 'L'), (838, HIP), (842, RER), (874, RER), (880, HIP), (C11, HIP))
palm = between((916, GRIP), (921, B(.14, -.12, .03)), (925, B(.31, -.13, .17)), (F1, B(.305, -.13, .165)))
shz = Track([(749, 0.), (752, .012), (767, 0.), (877, 0.), (882, .012), (887.4, .012), (887.6, 0.), (911, 0.), (913, .03), (917, .0), (921, -.01), (925, .008), (F1, .006)]); S = lambda f: Vector((0, 0, shz(f)))
m.play(root, whole, lean, tilt, head, ht, sh={1: S, -1: S}, hands={-1: [(749, C11, left), (C11, F1, GRIP)], 1: [(749, C11, right), (C11, F1, palm)]}, seed=3)
m.twins(); mk['stance'] = json.dumps([[749, 'toes', 'belt', 'spoon']])
C = [{'shot': 'S10', 'char': 'S10_monk', 'hand': 'h3-1', 'prop': 'egg_S10', 'grab': GR, 'release': CR, 'kind': 'hold'}, {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h3-1', 'prop': 'spoon_S10', 'grab': WG, 'release': 875, 'kind': 'hold'}, {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h3-1', 'prop': 'spoon_S10', 'grab': 875, 'release': C11, 'kind': 'hold', 'present': True},
     *[{'shot': 'S10', 'char': 'S10_monk', 'hand': 'h31', 'prop': 'S10_doughball%d' % i, 'grab': p, 'release': p + 2, 'kind': 'push'} for i, p in enumerate(PRESS)], {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h31', 'prop': 'S11_peel_handle', 'grab': C11, 'release': 917, 'kind': 'hold'}, {'shot': 'S10', 'char': 'S10_monk', 'hand': 'h3-1', 'prop': 'S11_peel_handle', 'grab': 917, 'release': F1, 'kind': 'hold'}]
sc['mt_contacts'] = json.dumps(C); json.dump(C, open('/home/user/j/J3/J3_act.contacts.json', 'w'), indent=1)
# ---- camera: head and work always both in the picture ----
cam = O['cam_S10']; b = Vector((-.422, .756, 0)); d = (R0 - b); d.z = 0; d.normalize(); cp = lambda fw, h: Vector((b.x, b.y, h)) + d * fw
A.camera(cam, F0, F1, [(749, cp(.35, 1.48), (-.78, 2.9, 1.36), 1.00), (756, cp(.40, 1.50), (-.78, 2.9, 1.33), .86), (766, cp(.46, 1.52), (-.78, 2.9, 1.33), .84), (774, cp(.62, 1.58), (-.65, 2.8, 1.33), .80), (799, cp(.68, 1.60), (-.64, 2.8, 1.33), .77), (807, cp(.62, 1.62), (-.94, 2.8, 1.32), .82), (837, cp(.70, 1.62), (-.90, 2.8, 1.33), .77),
                          (845, cp(.62, 1.60), (-.63, 2.8, 1.33), .80), (857, cp(.66, 1.60), (-.64, 2.8, 1.33), .78), (865, cp(.64, 1.62), (-.82, 2.8, 1.30), .80), (874, cp(.68, 1.60), (-.84, 2.8, 1.32), .79), (881, cp(.70, 1.52), (-.84, 2.9, 1.42), .84), (C11 - 1, cp(.73, 1.52), (-.84, 2.9, 1.43), .82),
                          (C11, Vector((-.30, 1.35, 1.50)), (-1.46, 3.05, 1.24), 1.10), (893, Vector((-.32, 1.38, 1.50)), (-1.44, 3.05, 1.24), 1.10), (898, Vector((-.32, 1.38, 1.50)), (-1.16, 3.05, 1.22), 1.19), (904, Vector((-.34, 1.40, 1.53)), (-1.17, 3.05, 1.20), 1.14), (908, Vector((-.42, 1.55, 1.60)), (-1.32, 3.05, 1.14), .84), (910, Vector((-.43, 1.57, 1.60)), (-1.33, 3.05, 1.14), .82), (912, Vector((-.40, 1.47, 1.56)), (-1.25, 3.05, 1.20), 1.14), (914, Vector((-.38, 1.40, 1.52)), (-1.23, 3.05, 1.20), 1.22), (F1, Vector((-.42, 1.42, 1.52)), (-1.24, 3.05, 1.20), 1.21)])
for n in ('S10_monk_body_blegs', 'S10_monk_body_blegs_SHW'):   # the old base swapped to walk legs at 888; he stands here now, so keep his legs on
    o = O[n]; [o.animation_data.action.fcurves.remove(fc) for fc in list(o.animation_data.action.fcurves) if fc.data_path == 'hide_render']; o.hide_render = False
# deep lean at the oven: the bean swings about its middle, so carry the legs with its hem (the feet are behind the table)
w_, l_ = O['S10_monk_whole'], O['S10_monk_lean']; sc_ = bpy.context.scene; sc_.frame_set(921)
hem = l_.matrix_world.inverted() @ (w_.matrix_world @ Vector((0, 0, w_.matrix_world.inverted().__matmul__(Vector((*w_.matrix_world.translation.xy, .87))).z)))
rest = w_.matrix_world.inverted() @ (l_.matrix_world @ hem); print('hem', hem, rest); D = {}
for f in range(C11, F1 + 1):
    sc_.frame_set(f); d = (w_.matrix_world.inverted() @ (l_.matrix_world @ hem)) - rest; D[f] = (d.x, d.z)
for n in ('S10_monk_body_blegs', 'S10_monk_body_blegs_SHW'):
    o = O[n]; b_ = o.location.copy(); act_ = o.animation_data.action
    for f in (C11 - 1, *range(C11, F1 + 1)):
        dx, dz = D.get(f, (0, 0)); o.location = b_ + Vector((dx, 0, max(dz, 0))); o.keyframe_insert('location', frame=f)
print('legs follow', {f: tuple(round(v, 3) for v in D[f]) for f in (888, 894, 901, 908, 913)})
setclean.ink(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/act/J3.blend'); print('ACT_J3 OK')
