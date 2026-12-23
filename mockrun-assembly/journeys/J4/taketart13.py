"""taketart13.py IN.blend OUT.blend CONTACTS.json (J4 part a, run on 3.blend before palm.py) - faults the verifier found, Dec 22 22:04Z:
1. S13: the man in green takes, tastes and puts back the tart with ONE arm, the one next to the tray (far arm); the near arm just hangs, so no third limb swings (no knock on the tart any more).
   arm out f1034 > hand on the MIDDLE tart f1043-1045 (the outer one sat next to the monk's hand) > one arc to the mouth f1053 > bite, crumbs f1055 > down to the chest f1062 "burnt" > on the tray f1071 > lets go, hand back f1077
2. S12 f973-976: the basket woman keeps one dress drawing.   3. S12 f931: legs from the very first frame."""
import bpy, sys, re, json
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; C = 'S13_shopman'
F0, TOUCH, OFF, MOUTH, DOWN0, CHEST, CH1, PUT, REL, END = 1034, 1043, 1046, 1053, 1058, 1062, 1064, 1071, 1073, 1077
cam = O['cam_S13']; far = {k: O[f'{C}_{k}-1'] for k in ('ap', 'b3', 'b3b', 'h3')}; near = {k: O[f'{C}_{k}1'] for k in ('ap', 'b3', 'b3b', 'h3')}
hideF = lambda o: o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render')
def vis(o): c = hideF(o); return {f for f in range(sc.frame_start, sc.frame_end + 1) if not (c.evaluate(f) > .5 if c else o.hide_render)}
def show(o, V):
    c = hideF(o)
    if c: o.animation_data.action.fcurves.remove(c)
    if not o.animation_data: o.animation_data_create()
    if not o.animation_data.action: o.animation_data.action = bpy.data.actions.new(o.name)
    c = o.animation_data.action.fcurves.new('hide_render'); last = None
    for f in range(sc.frame_start - 1, sc.frame_end + 2):
        v = f not in V
        if v != last: k = c.keyframe_points.insert(f, float(v)); k.interpolation = 'CONSTANT'; last = v
AL = set(range(1002, 1078)); IN = set(range(OFF, PUT + 1))
for o in O:
    m = re.match(r'J4_tray_S13_tart([12])(_|$)', o.name)
    if m: show(o, AL - IN if m[1] == '1' else AL)
sm = lambda t: max(0, min(1, t)) ** 2 * (3 - 2 * max(0, min(1, t))); T1 = O['J4_tray_S13_tart1_top']; keys = {}; loc = lambda o, p: (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ p
sc.frame_set(1056); mouth = near['h3'].location.copy(); sc.frame_set(F0); hang = {k: near[k].location.copy() for k in ('b3', 'b3b', 'h3')}
def bez(a, v, b, t): return a * (1 - t) ** 2 + v * 2 * t * (1 - t) + b * t * t
for f in range(F0, END + 2):
    sc.frame_set(f); S = far['ap'].matrix_world.translation.copy(); N = near['ap'].matrix_world.translation.copy(); M3 = cam.matrix_world.to_3x3(); R, U, B = M3 @ Vector((1, 0, 0)), M3 @ Vector((0, 1, 0)), M3 @ Vector((0, 0, 1))
    tart = sum((T1.matrix_world @ v.co for v in T1.data.vertices), Vector()) / len(T1.data.vertices); rest = S.lerp(N, .45) - U * .24 - B * .06; touch = tart + U * .012 + R * .026 + B * .03
    mo = (far['h3'].parent.matrix_world @ far['h3'].matrix_parent_inverse) @ mouth; via = S - R * .22 + U * .02 + B * .12; chest = S - R * .13 - U * .10 + B * .16
    if f <= TOUCH: t = sm((f - F0) / (TOUCH - F0)); H = rest.lerp(touch, t) + U * .08 * 4 * t * (1 - t)      # comes out from behind the body at the waist
    elif f < OFF: H = touch
    elif f <= MOUTH: t = sm((f - OFF + 1) / (MOUTH - OFF + 1)); H = bez(touch, via, mo, t)
    elif f <= DOWN0: H = mo
    elif f <= CHEST: H = mo.lerp(chest, sm((f - DOWN0) / (CHEST - DOWN0)))
    elif f <= CH1: H = chest
    elif f <= PUT: t = sm((f - CH1) / (PUT - CH1)); H = bez(chest, chest.lerp(touch, .5) + U * .07, touch, t)
    elif f <= REL: H = touch
    else: H = touch + (U * .05 + R * .07) * sm((f - REL) / (END - REL))      # the fingers open, the hand leaves the tart
    v = H - S; d = v.length; L = .50; sag = max(.04, (max(0, (L / 2) ** 2 - (d / 2) ** 2)) ** .5); n = -U * .9 - R * .45 + B * .1; n = (n - v.normalized() * n.dot(v.normalized())).normalized() * sag * 1.15
    n = (R * v.dot(U) - U * v.dot(R)).normalized() * min(sag * 1.15, .13) + B * .05      # elbow always on the upper side: the arm reaches OVER the tray edge (it ran under the board, verifier 00:13Z), and never flips
    P = {'h3': H, 'b3': S + v * .3 + n, 'b3b': S + v * .7 + n}
    w = sm((f - OFF) / (MOUTH - OFF)) if f <= DOWN0 else 1 - .6 * sm((f - DOWN0) / (CHEST - DOWN0)) if f <= CH1 else .4 * (1 - sm((f - CH1) / (PUT - CH1)))
    if w > 0: e, p_ = (-R * .85 - U * .53), (U * .85 - R * .53); P['b3'] = P['b3'].lerp(S + e * .21 - p_ * .07, w); P['b3b'] = P['b3b'].lerp(H + e * .25 + p_ * .045 - B * .02, w)
    for k, p in P.items(): keys[f'{C}_{k}-1', f] = loc(far[k], p)
    for k, p in hang.items(): keys[f'{C}_{k}1', f] = p
    if f in (TOUCH, OFF, MOUTH, CHEST, PUT): print('TAKE13 f%d hand to tart %.3f m, arm %.3f m' % (f, (H - tart).length, d))
for n in {k[0] for k in keys}:
    ac = O[n].animation_data.action
    for i in range(3):
        c = ac.fcurves.find('location', index=i) or ac.fcurves.new('location', index=i)
        for (m, f), p in keys.items():
            if m == n: k = c.keyframe_points.insert(f, p[i], options={'FAST'}); k.interpolation = 'LINEAR'
        c.update()
for o in O:
    if o.type not in ('CURVE', 'MESH'): continue
    if re.match(C + r'_(n3-1|h3-1_hand|n3cap-1|noodle-1)(_SHW)?(\.\d+)?$', o.name): show(o, set(range(F0, 1078)) | ({f for f in vis(o) if f < F0} if re.search('cap|noodle', o.name) else set()))
    m = re.match(r'S12_extra1_btop_y-(030|045|060)(_SHW)?$', o.name)
    if m: show(o, vis(o) | {973, 974, 975, 976} if m[1] == '060' else vis(o) - {973, 974, 975, 976})
    if re.match(r'S12_extra\d_wleg[+-]1F?(_SHW)?(\.\d+)?$', o.name) and 932 in vis(o): show(o, vis(o) | {931})
T = O['J4_tart_shopman']
for c in T.constraints:
    if c.type == 'CHILD_OF': c.target = far['h3']
for o in [T] + list(T.children_recursive): show(o, IN)
q = json.load(open(A[1])); L = q if isinstance(q, list) else q['contacts']; L[:] = [e for e in L if not (e.get('shot') == 'S13' and e.get('kind') == 'tap')]
for e in L:
    if e.get('shot') == 'S13' and e.get('char') == C and e.get('hand') == 'h31':
        e['hand'] = 'h3-1'
        if e['kind'] == 'hold': e.update(grab=OFF, release=PUT)
        elif e.get('grab', 0) < 1060: e.update(prop='J4_tray_S13_tart1', grab=OFF, release=OFF)
        else: e.update(prop='J4_tray_S13_tart1', grab=PUT + 1, release=PUT + 1)
json.dump(q, open(A[1], 'w'), indent=1); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('TAKETART13_OK')
