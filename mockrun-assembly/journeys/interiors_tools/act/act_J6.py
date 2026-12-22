# act_J6.py: S21 acting for the owner's revision notes of Dec 22: tart from hand to hand, then up to the window light. Run on J6 before shadowfix.
import sys, bpy, math, json
sys.path.insert(0, '/home/user/j'); sys.path.insert(0, '/home/user/j/act')
import jlib, actlib as A, setclean
from actlib import T, W, B, between, vis, Track
from mathutils import Vector, Matrix
O = A.bind(); setclean.run(O); jlib.O = O; F0, F1 = 1509, 1585; jlib.G.update(F0=F0, F1=F1); sc = bpy.context.scene; cam = O['cam_S21']; sc.frame_set(1540)
for n in ('S2_bigoven1_fire_CHR_S19', 'S2_bigoven2_fire_CHR_S19'):
    if n in O: O[n].hide_render = True
base = cam.matrix_world.translation.copy(); mk = O['S21_monk'].matrix_world.translation.copy()
base = Vector((1.0, 2.78, 1.45)); d = mk - base; d.z = 0; dist = d.length; d.normalize(); r = Vector((d.y, -d.x, 0))   # picture right
m = A.Actor('S21_monk', 'monk', F0, F1)
A1, A2, B1, B2, UP = 1516, 1524, 1529, 1538, 1552   # throw, catch, throw back, catch, up in the light
# the crumb at the mouth read as a lip ring (lead, Dec 22 21:14Z): out
m.turns([(F0, 0), (1549, 15), (1551, 30)])
m.faces([(F0, 'happy@F'), (1514, 'eager@F'), (1517, 'eager+lookR@F'), (1524, 'grin@F'), (1530, 'eager+lookL@F'), (1538, 'ouch@F'), (1544, 'happy@F'), (1549, 'innocent@QR'), (1552, 'hope@QR'), (1560, 'smile@QR'), (1571, 'quiet_pride@F')], blinks=(1512, 1526, 1566))
z = Track([(F0, 0.), (1518, 0.), (1521, .016), (1524, 0.), (1531, 0.), (1534, .018), (1537, 0.), (1541, 0.), (1544, .02), (1547, 0.), (F1, 0.)])
x = Track([(F0, -.03), (1514, -.05), (1524, .06), (1529, .065), (1538, -.06), (1541, -.06), (1548, .02), (1560, -.015), (1571, .03), (F1, .015)])
lean = T((F0, (0, 0, 0)), (1513, (-.012, 0, -.035)), (A1, (.0, 0, .016), 'L'), (1520, (.012, 0, .0)), (A2, (.02, 0, -.004)), (1526, (.024, 0, -.04)), (B1, (.0, 0, .018), 'L'), (1534, (-.012, 0, 0)), (B2, (-.02, 0, -.006)), (1540, (-.022, 0, -.036)),
         (1546, (.0, 0, -.022)), (UP, (.03, 0, .020)), (1560, (.0, 0, .012)), (1569, (.018, 0, .004)), (1576, (.0, 0, .012)), (F1, (.004, 0, .008)))
tilt = Track([(F0, -2.), (1513, -6.), (A1, 1., 'L'), (A2, 5.), (1526, 8.), (B1, -1., 'L'), (B2, -5.), (1540, -8.), (1546, -5.), (UP, 7.), (1560, -3.), (1569, 4.), (1576, -2.), (F1, -1.)])
head = T((F0, (0, 0, 0)), (A1, (-.01, 0, .01)), (1520, (.0, 0, .02)), (A2, (.015, 0, .0)), (B1, (.01, 0, .01)), (1534, (0, 0, .02)), (B2, (-.015, 0, 0)), (1546, (.0, 0, 0)), (UP, (.02, 0, .01)), (F1, (.01, 0, .005)))
ht = Track([(F0, 3.), (A1, -6.), (A2, 7.), (B1, 6.), (B2, -7.), (1546, -2.), (UP, -8.), (1560, -5.), (1569, 3.), (1576, -6.), (F1, -5.)])
LO, RO = (-.215, -.15, .075), (.215, -.15, .075)
# he shakes the burnt hand f1536-1546; blowing on it was cut: a mitten at the mouth read as thinking (verifier, 21:40Z)
def off(p, dz, dx=0): return B(p[0] + dx, p[1], p[2] + dz)
left = between((F0, off(LO, 0)), (1513, off(LO, -.05)), (A1, off(LO, .065, -.02), 'L'), (1521, B(-.135, -.10, .035)), (1530, B(-.13, -.11, .03)), (1534, off(LO, .045, -.01)), (B2, off(LO, .03)), (B2 + 2, off(LO, -.05)), (1546, off(LO, -.03)), (1549, B(.10, -.17, .02)), (UP, B(.325, -.13, .315)),
               (1558, B(.300, -.13, .345)), (1563, B(.27, -.14, .25)), (1569, B(.325, -.13, .325)), (1575, B(.30, -.135, .275)), (F1, B(.315, -.13, .315)))   # hand low while the tart is in the air, dips and lifts while he shows it
right = between((F0, B(.12, -.10, .045)), (1514, B(.13, -.11, .04)), (1520, off(RO, .06, .02)), (A2, off(RO, .03)), (1526, off(RO, -.05)), (B1, off(RO, .065, .02), 'L'), (1533, B(.215, -.105, .075)), (1536, B(.28, -.14, .13)), (1538, B(.305, -.15, .235)), (1540, B(.285, -.15, .145)), (1542, B(.305, -.15, .225)), (1544, B(.285, -.15, .145)), (1546, B(.295, -.14, .19)), (1549, B(.27, -.13, .17)), (1551, B(.24, -.10, .07)), (1553, B(.17, -.08, .03)), (F1, B(.15, -.08, .0)))
rl = O['S21_monk']; R0 = rl.location.copy()
m.play(lambda f: R0, lambda f: Vector((x(f), 0, z(f))), lean, tilt, head, ht, hands={-1: [(F0, F1, left)], 1: [(F0, F1, right)]}, seed=5)
# ---- the tart: in the mitten, or in the air on a real arc ----
c = O['tart_S21']
for k in list(c.constraints): c.constraints.remove(k)
A.own_action(c); A.clear(c, ('location', 'rotation_euler')); vis(c, [(F0, F1)], F0, F1); c.parent = None
H = {}
for f in range(F0, F1):
    sc.frame_set(f); H[f] = {s: O['S21_monk_h3%d' % s].matrix_world.translation.copy() for s in (1, -1)}
OFF = Vector((0, -.006, .056)) ; loc, rot = {}, {}; tl = math.radians(42)
for f in range(F0, F1):
    if A1 < f < A2: a, b, s0, s1, tn = A1, A2, -1, 1, 0
    elif B1 < f < B2: a, b, s0, s1, tn = B1, B2, 1, -1, 1
    else:
        s = -1 if f <= A1 or f >= B2 else 1; loc[f] = tuple(H[f][s] + OFF); rot[f] = (tl, 0 if f < UP else .16 * math.sin((f - UP) * .28), 0 if f < UP else .32 * math.sin((f - UP) * .22)); continue
    u = (f - a) / float(b - a); hgt = .5 * 9.81 * ((b - a) / 30.0 / 2) ** 2 * (1.9 if tn == 0 else 1.6); p = H[a][s0].lerp(H[b][s1], u) + OFF; p.z += hgt * 4 * u * (1 - u); loc[f] = tuple(p); rot[f] = (tl + 2 * math.pi * u * tn, 0, 0)
A.bake(c, 'location', loc); A.bake(c, 'rotation_euler', rot)
m.twins(); O['S21_monk']['stance'] = json.dumps([[F0, 'toes', 'tart', 'belt']])
C = [{'shot': 'S21', 'char': 'S21_monk', 'hand': h, 'prop': 'tart_S21', 'grab': a, 'release': b, 'kind': 'hold', 'world': True} for h, a, b in (('h3-1', F0, A1), ('h31', A2, B1), ('h3-1', B2, F1))]
sc['mt_contacts'] = json.dumps(C); json.dump(C, open('/home/user/j/J6/J6_act.contacts.json', 'w'), indent=1)
P = lambda fw, h: Vector((base.x, base.y, h)) + d * fw
mid = lambda dx, h: Vector((mk.x, mk.y, 0)) + r * dx + Vector((0, 0, h))
A.camera(cam, F0, F1, [(F0, P(.35, 1.50), mid(0, 1.42), 1.16), (1538, P(.55, 1.50), mid(0, 1.44), 1.02), (1553, P(.85, 1.50), mid(.15, 1.47), .92), (1570, P(1.0, 1.50), mid(.145, 1.46), .84), (F1 - 1, P(1.1, 1.50), mid(.145, 1.46), .79)])
setclean.ink(); bpy.ops.wm.save_as_mainfile(filepath='/tmp/act/J6.blend'); print('ACT_J6 OK')
