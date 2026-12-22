"""taketart.py IN.blend OUT.blend CONTACTS.json (J4, S14; checks thread, Dec 22: "the boy never takes the tart; it appears in his hand while the tray is .45 m away").
All steps in order, with the FAR arm (the one next to the tray, so no arm crosses his chest; S15 holds the tart in the same hand):
arm comes out from behind him f1100 > hand on the middle tart f1107-1109 > tart leaves the tray in his hand f1110 > round the chin to the mouth f1115 > bite f1117. The near arm hangs."""
import bpy, sys, re, json
from mathutils import Vector
A = sys.argv[sys.argv.index('--') + 1:]; O = bpy.data.objects; sc = bpy.context.scene; C = 'S12_boy'; F0, F1, TOUCH, OFF, MOUTH, BITE, END = 1100, 1121, 1107, 1110, 1115, 1117, 1120
cam = O['cam_S12']; far = {k: O[f'{C}_{k}1'] for k in ('ap', 'b3', 'b3b', 'h3')}; near = {k: O[f'{C}_{k}-1'] for k in ('ap', 'b3', 'b3b', 'h3')}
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
tray = [o for o in O if re.match(r'J4_tray_S12_tart[01](_|$)', o.name)]; V0 = {o.name: vis(o) for o in tray}; S14 = set(range(1078, 1121))
for o in tray:       # tart 0 stays, tart 1 goes, from here to the end of the shot and in S16 (same tray)
    tw = O.get(re.sub('tart([01])', lambda m: 'tart' + '10'[int(m[1])], o.name)); v = V0[tw.name] if tw else V0[o.name]
    if 'tart1' in o.name: v = {f for f in range(sc.frame_start, sc.frame_end + 1) if f < OFF and (f in V0[o.name])}
    else: v = V0[o.name.replace('tart0', 'tart1')] if o.name.replace('tart0', 'tart1') in V0 else V0[o.name]
    show(o, v)
sm = lambda t: t * t * (3 - 2 * t); T1 = next(O[n] for n in ('J4_tray_S12_tart1_top',)); keys = {}; loc = lambda o, p: (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ p
sc.frame_set(1118); mouth = near['h3'].location.copy()      # tuned mouth point, in the body's own space
sc.frame_set(F0); hang = {k: near[k].location.copy() for k in ('b3', 'b3b', 'h3')}; prev = None
for f in range(F0, F1 + 1):
    sc.frame_set(f); cx = cam.matrix_world.translation; S = far['ap'].matrix_world.translation.copy(); body = near['ap'].matrix_world.translation.copy(); M3 = cam.matrix_world.to_3x3(); R, U, B = M3 @ Vector((1, 0, 0)), M3 @ Vector((0, 1, 0)), M3 @ Vector((0, 0, 1))      # B points to the lens
    tart = sum((T1.matrix_world @ v.co for v in T1.data.vertices), Vector()) / len(T1.data.vertices); rest = S.lerp(body, .45) - U * .20 - B * .05; touch = tart + U * .012 - R * .022 + B * .03
    LP = far['h3'].parent.matrix_world @ far['h3'].matrix_parent_inverse; mo = LP @ mouth + R * .034 - U * .034;      # on the open mouth: higher up it read as a yellow nose (verifier)
    via = S + R * .15 - U * .02 + B * .10
    if f <= TOUCH: t = sm((f - F0) / (TOUCH - F0)); H = rest.lerp(touch, t) - U * (.06 * 4 * t * (1 - t))
    elif f <= OFF: H = touch + U * (.02 if f == OFF else 0)
    elif f <= MOUTH: t = sm((f - OFF) / (MOUTH - OFF)); a = touch + U * .02; H = a * (1 - t) ** 2 + via * 2 * t * (1 - t) + mo * t * t
    else: H = mo
    v = H - S; d = v.length; L = .40; sag = max(.035, (max(0, (L / 2) ** 2 - (d / 2) ** 2)) ** .5); n = (-U * .9 + R * .5 + B * .1); n = (n - v.normalized() * n.dot(v.normalized())).normalized() * sag * 1.15
    P = {'h3': H, 'b3': S + v * .3 + n, 'b3b': S + v * .7 + n}
    if f > OFF:      # at the mouth the arm is folded: elbow out to the side and the two halves apart, or they melt into one black wedge
        w = sm(min(1, (f - OFF) / (MOUTH - OFF))); e, p_ = (R * .85 - U * .53), (U * .85 + R * .53); P['b3'] = P['b3'].lerp(S + e * .17 - p_ * .055, w); P['b3b'] = P['b3b'].lerp(H + e * .20 + p_ * .035 - B * .02, w)
    for k, p in P.items(): keys[f'{C}_{k}1', f] = loc(far[k], p)
    for k, p in hang.items(): keys[f'{C}_{k}-1', f] = p
    if TOUCH <= f <= OFF: print('TAKE f%d hand to tart %.3f m, arm %.3f m' % (f, (H - tart).length, d))
for n in {k[0] for k in keys}:
    ac = O[n].animation_data.action
    for i in range(3):
        c = ac.fcurves.find('location', index=i) or ac.fcurves.new('location', index=i)
        for (m, f), p in keys.items():
            if m == n: k = c.keyframe_points.insert(f, p[i], options={'FAST'}); k.interpolation = 'LINEAR'
        c.update()
for o in O:
    if re.match(re.escape(C) + r'_(n31|h31_hand)(_SHW)?(\.\d+)?$', o.name) and o.type in ('CURVE', 'MESH'): show(o, vis(o) | set(range(F0, END + 1)))
for n, a, b in (('J4_tart_boy', OFF, BITE - 1), ('J4_tart_boy_bitten', BITE, END)):
    for c in O[n].constraints:
        if c.type == 'CHILD_OF': c.target = far['h3']
    for o in [O[n]] + [c for c in O[n].children_recursive if not c.name.endswith('_bitecut')]: show(o, set(range(a, b + 1)) | (set(range(1151, 1181)) if 'bitten' in n else set()))      # he runs home with the bitten tart; after the turn that hand is behind him
co = O['J4_coin']; X = O['J4_tray_S12_tart1_top'].matrix_world.translation; dx = .12; c = co.animation_data.action.fcurves.find('location', index=0); f0 = min(k.co.x for k in c.keyframe_points)      # the coin lands where the tart was: one place further
for k in c.keyframe_points: k.co.y += dx * min(1, (k.co.x - f0) / 5)
c.update()
q = json.load(open(A[1])); L = q if isinstance(q, list) else q['contacts']
for e in L:
    if e.get('shot') == 'S14' and e.get('char') == C and e.get('hand') == 'h3-1':
        e['hand'] = 'h31'
        if e['kind'] == 'grab': e.update(prop='J4_tray_S12_tart1', grab=OFF, release=OFF)
        elif 'bitten' in e['prop']: e['grab'] = BITE
        else: e.update(grab=OFF, release=BITE - 1)
    if e.get('shot') == 'S14' and e.get('kind') == 'bite': e['f0'] = BITE
json.dump(q, open(A[1], 'w'), indent=1); sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=A[0]); print('TAKETART_OK')
