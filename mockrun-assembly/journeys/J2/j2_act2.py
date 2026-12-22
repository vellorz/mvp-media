"""j2_act2.py: S07-S09 acting for the owner's revision notes (plans_v2/SCENE_PLANS_v2.md, S06-S09).   bpyrun.py -- X.blend j2_act2.py
Run after knockfix + kneefix/footdown, before shouldergap. Then j2_spoon.py after the arm passes.
Every action: small preparation, body first, near hand after it, hold. Near arm = monk -1, shop man 1; the far arm never shows (the monk knocks
with his near hand: contacts say h3-1). Degrees: + = the top of the body goes to screen right (monk: towards the shop man; shop man: away from the monk)."""
import bpy, json, math, os
O = bpy.data.objects; sc = bpy.context.scene; M, S = 'S06_monk', 'S06_shopman'
KIT = os.environ.get('FACES', '/home/user/w/8lsacm/charfix/kit_lisbon/face2cards')
def curve(o, p, i): return next((c for c in o.animation_data.action.fcurves if c.data_path == p and c.array_index == i), None) if o.animation_data and o.animation_data.action else None
def need(o, p, i):
    c = curve(o, p, i)
    if not c: o.keyframe_insert(p, index=i, frame=467); c = curve(o, p, i)
    return c
def ease(u): u = min(1, max(0, u)); return u * u * (3 - 2 * u)
def env(f, pts):
    if f <= pts[0][0]: return pts[0][1]
    for a, b in zip(pts, pts[1:]):
        if f <= b[0]: return a[1] + (b[1] - a[1]) * ease((f - a[0]) / (b[0] - a[0]))
    return pts[-1][1]
def put(c, vals):
    for f, v in vals.items(): c.keyframe_points.insert(f, v, options={'FAST'}).interpolation = 'LINEAR'
    c.update()
def lag(pts, n): return [(f + n, v) for f, v in pts]
# ---------------------------------------------------------------- bodies
def body(ch, a, b, tilt, lift, head, absolute=None):
    L, H = O[ch + '_lean'], O[ch + '_hp']; rz, lz, hr = need(L, 'rotation_euler', 1), need(L, 'location', 2), need(H, 'rotation_euler', 1); z0 = .636
    R, Z, N = {}, {}, {}
    for f in range(a, b + 1):
        own = rz.evaluate(f); ab = absolute and absolute[0] <= f <= absolute[1]
        w = ease((f - a) / 4); idle = 0 if ab else .35 * own
        breath = math.sin(2 * math.pi * (f - a) / 41.0)
        R[f] = own * (1 - w) + w * (idle + math.radians(env(f, tilt) + .5 * breath)); Z[f] = lz.evaluate(f) * (1 - w) + w * (z0 + env(f, lift) + .003 * breath)
        N[f] = hr.evaluate(f) * (1 - w) + w * math.radians(env(f, head))
    return (rz, R), (lz, Z), (hr, N)
monk_t = [(527, 0), (531, -5), (535, -6), (538, 5), (540, -4), (542, 5), (544, -4), (546, 6), (549, 1), (552, -6), (558, -3), (562, 4), (567, -7), (584, -5), (602, -4), (607, -9), (614, -4), (628, 1), (645, 5),
          (666, 6), (674, 3), (682, -2), (694, -8), (704, -7), (712, 2), (724, 5), (734, 1), (742, 3), (746, -7), (748, -6)]
monk_z = [(527, 0), (531, -.012), (538, .004), (540, -.006), (542, .004), (544, -.006), (546, .004), (552, .006), (562, -.022), (567, .012), (602, .006), (607, .010), (630, -.012), (666, -.024), (694, -.018), (724, -.028), (748, -.02)]
monk_h = [(527, 0), (531, -3), (538, 3), (546, 3), (552, -4), (562, 6), (567, -5), (602, -3), (607, -7), (630, 4), (650, 10), (670, 8), (680, 0), (694, -5), (706, -3), (716, 7), (726, 10), (736, 3), (743, 4), (746, -5), (748, -4)]
shop_t = [(549, 0), (554, -8), (560, -7), (567, -2), (575, 3), (586, 1), (597, 3), (600, 2), (603, -4), (607, 8), (619, 6), (624, -7), (633, -6), (638, 9), (649, 5), (653, 9), (656, 5), (660, 11), (667, 8), (672, 3), (676, 5),
          (686, 2), (693, -14), (699, -17), (709, -14), (715, -4), (719, 7), (724, 8), (731, -2), (737, 3), (740, 4), (744, -9), (748, -8)]
shop_z = [(549, 0), (560, -.008), (567, 0), (600, 0), (603, -.02), (607, .012), (619, .008), (624, -.03), (633, -.025), (638, .014), (650, .008), (653, -.012), (656, .006), (660, -.018), (667, -.008), (672, 0), (692, -.03), (699, -.045), (709, -.035), (719, .012), (731, -.008), (748, 0)]
shop_h = [(549, 0), (554, -7), (560, -5), (567, 2), (575, -3), (597, -2), (604, -3), (608, 5), (624, -5), (638, 6), (653, 7), (660, 8), (668, 3), (676, 2), (692, -6), (709, -5), (719, 5), (724, 3), (731, -4), (745, -6), (748, -5)]
amp = [(603, 0), (608, 1), (619, 1), (624, .8), (633, .9), (638, 1.25), (650, 1.1), (662, .4), (667, 0)]            # ha-beats: small tilt, big bounce
out = list(body(M, 527, 748, monk_t, monk_z, monk_h)) + list(body(S, 549, 748, shop_t, shop_z, shop_h, (600, 668)))
for f in range(603, 668):
    ph = 2 * math.pi * (f - 605) / 6.5; k = env(f, amp)
    out[3][1][f] += math.radians(2.0 * k * math.cos(ph)); out[4][1][f] += .030 * k * (.5 + .5 * math.cos(ph)); out[5][1][f] += math.radians(3.0 * k * math.cos(ph - .9))
for c, v in out: put(c, v)
# S06: he sees the sign (f484-487), a little dip, up on his toes and the near arm points at it (f489-511), carried through the wide view with the sign in it
L_, H_ = O[M + '_lean'], O[M + '_hp']
for o, p, i, pts, g in ((L_, 'rotation_euler', 1, [(483, 0), (488, 5), (492, -7), (497, -4), (508, -3), (514, 0)], math.radians), (L_, 'location', 2, [(483, 0), (487, -.022), (491, .022), (495, 0), (514, 0)], float),
                        (H_, 'rotation_euler', 1, [(483, 0), (488, 4), (493, -7), (508, -5), (514, 0)], math.radians)):
    c = need(o, p, i); put(c, {f: v + g(env(f, pts)) for f, v in [(f, c.evaluate(f)) for f in range(483, 515)]})
# ---------------------------------------------------------------- near arms (x, z in the torso's own space)
HANDS = {
 (M, '-1'): [(549, -.02, .06), (554, .02, .05), (559, .072, .005), (562, .072, .000), (567, .20, .27), (570, .21, .24), (584, .20, .25),
             (602, .20, .23), (607, .16, .26), (618, .18, .19), (640, .08, .10), (666, .06, .09), (694, .04, .13), (712, .05, .10), (736, .06, .11), (748, .05, .10)],
 (S, '1'): [(558, .36, .12), (565, .17, .07), (571, .085, .165), (597, .095, .17), (601, .15, .12), (607, .015, .02), (645, .02, .025), (649, .34, .07), 'SLAP', (673, .15, .45), (676, .06, .425), (679, .15, .46), (682, .07, .43), (687, .39, .16), (694, .15, .03), (709, .155, .02), (717, -.06, .15), (720, -.08, .17), (730, .35, .30), (735, .31, .24), (740, .03, .17), (744, -.30, .20), (746, -.27, .17), (748, -.29, .20)],
}
POINT = {(M, '-1'): (485, 513, [(485, .05, -.10), (488, .02, -.02), (492, .34, .27), (497, .35, .24), (508, .35, .25), (513, .20, .02)])}      # S06 pointing arm, eased in and out of the walk swing
ARM = .372
from mathutils import Vector
# S08 "shook": he slaps the door frame twice (f653, f660) and holds on to it while the laugh runs out; the mitten is solved on the frame every frame
JAMB = Vector((.850, 2.44, 1.17)); ap_ = O[S + '_ap1']; slap = []
for f in range(653, 668):
    sc.frame_set(f); cam = sc.camera.matrix_world.translation; I = (ap_.parent.matrix_world @ ap_.matrix_parent_inverse).inverted(); a, b = I @ cam, I @ JAMB; t = (-.055 - a.y) / (b.y - a.y); q = a + (b - a) * t
    back = .09 * math.sin(math.pi * (f - 653) / 7) if f < 660 else 0; slap.append((f, q.x - back, q.z + back * .4))
i_ = HANDS[(S, '1')].index('SLAP'); HANDS[(S, '1')][i_:i_ + 1] = slap; print('SLAP_OK', [round(x, 3) for x in slap[0]], 'shoulder', ap_.location[:])
# the shop man's mitten on the free edge of the leaf: clear of the edge and in front of it, or the door hides it (Q77)
h_, leaf = O[S + '_h31'], O['shop_doorR']; hinge = O['shop_doorR_hinge'].matrix_world.translation.copy(); fc_ = [curve(h_, 'location', i) for i in range(3)]; new_ = {}
for f in range(547, 553):
    sc.frame_set(f); cam = sc.camera.matrix_world.translation; E = max((leaf.matrix_world @ Vector((x, 0, 0)) for x in {c[0] for c in leaf.bound_box}), key=lambda p: (p - hinge).to_2d().length)
    E.z = O[S + '_ap1'].matrix_world.translation.z - .04; out_ = E - hinge; out_.z = 0; r_ = (E - cam).normalized()
    new_[f] = (h_.parent.matrix_world @ h_.matrix_parent_inverse).inverted() @ (E + out_.normalized() * .045 - r_ * .16)
for f, v in new_.items():
    for i in range(3): fc_[i].keyframe_points.insert(f, v[i], options={'FAST'}).interpolation = 'LINEAR'
for c in fc_: c.update()
def hand(P, f):
    if f <= P[0][0]: return P[0][1:]
    for a, b in zip(P, P[1:]):
        if f <= b[0]: u = ease((f - a[0]) / (b[0] - a[0])); return a[1] + (b[1] - a[1]) * u, a[2] + (b[2] - a[2]) * u
    return P[-1][1:]
def elbows(s, h, sd, prev):
    dx, dz = h[0] - s[0], h[1] - s[1]; d = math.hypot(dx, dz) or 1e-4; nx, nz = -dz / d, dx / d; score = nx * sd * .75 - nz * .5
    side = 1 if score > 0 else -1
    if prev and abs(score) < .5: side = prev
    lo, hi = 0, .3
    def pts(q): return [(s[0] + dx * t + side * nx * q * 4 * t * (1 - t), s[1] + dz * t + side * nz * q * 4 * t * (1 - t)) for t in (0, .2, .4, .6, .8, 1)]
    for _ in range(24):
        m = (lo + hi) / 2; p = pts(m); l = sum(math.dist(a, b) for a, b in zip(p, p[1:])); lo, hi = (m, hi) if l < ARM else (lo, m)
    q = lambda t: (s[0] + dx * t + side * nx * lo * 4 * t * (1 - t), s[1] + dz * t + side * nz * lo * 4 * t * (1 - t)); return q(.36), q(.70), side
keep = []
for (ch, sd), a, b, P in [(k, P[0][0], 748, P) for k, P in HANDS.items()] + [(k, *v) for k, v in POINT.items()]:
    keys = {n: [{}, {}, {}] for n in ('h3', 'b3', 'b3b', 'ap')}; prev = 0; ap = O[f'{ch}_ap{sd}']; old = {n: [need(O[f'{ch}_{n}{sd}'], 'location', i) for i in range(3)] for n in keys}
    for f in range(a, b + 1):
        s = (old['ap'][0].evaluate(f), old['ap'][2].evaluate(f)); h = hand(P, f); w = ease((f - a) / 4) * (ease((b - f) / 5) if b < 748 else 1)
        r = math.dist(s, h)
        if r > ARM * .985: h = tuple(s[i] + (h[i] - s[i]) * ARM * .985 / r for i in (0, 1))
        keep.append((ch, sd, f, h[0], h[1], w))
        e1, e2, prev = elbows(s, h, int(sd), prev)
        for n, v, y in (('h3', h, -.055), ('b3', e1, -.036), ('b3b', e2, -.045), ('ap', s, -.030)):
            for i, x in ((0, v[0]), (1, y), (2, v[1])): o = old[n][i].evaluate(f); keys[n][i][f] = o + (x - o) * w
    for n in keys:
        for i in range(3): put(old[n][i], keys[n][i])
mh = [m for m in json.loads(sc.get('move_hold', '[]')) if m[0] not in (M, S)]
sc['move_hold'] = json.dumps(mh + [[M, '-1', 485, 513], [M, '-1', 528, 748], [S, '1', 558, 748]])
# ---------------------------------------------------------------- far arm hidden except while it knocks (owner note 1, plan rule A1)
sc['far_hidden'] = json.dumps([[M, '1', 480, 748], [S, '-1', 548, 748]])
def hide(o, spans):
    hr = need(o, 'hide_render', 0) if False else next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None) if o.animation_data and o.animation_data.action else None
    base = {f: (hr.evaluate(f) if hr else float(o.hide_render)) for f in range(467, 749)}
    for f in base:
        o.hide_render = bool(base[f] > .5 or any(x <= f <= y for x, y in spans)); o.keyframe_insert('hide_render', frame=f)
    for c in o.animation_data.action.fcurves:
        if c.data_path == 'hide_render':
            for k in c.keyframe_points: k.interpolation = 'CONSTANT'
for ch, sd in ((M, '1'), (S, '-1')):
    sp = [x[2:] for x in json.loads(sc['far_hidden']) if x[0] == ch and x[1] == sd]
    for n in ('n3' + sd, 'n3cap' + sd, 'noodle' + sd, 'h3' + sd + '_hand', 'h3' + sd + '_hand_open'):
        for x in ('', '_SHW'):
            if ch + '_' + n + x in O: hide(O[ch + '_' + n + x], sp)
# ---------------------------------------------------------------- faces that play the line
def face(ch, view, spans):
    cards = [o for o in O if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW')]; tpl = next(o for o in cards if o.name.endswith('~' + view)); mk = {}
    for _, _, n in spans:
        nm = f'{ch}_d_{n}~{view}'
        if nm in O: mk[n] = O[nm]; continue
        o = tpl.copy(); o.data = tpl.data.copy(); o.name = nm; o.animation_data.action = tpl.animation_data.action.copy()
        for c in tpl.users_collection: c.objects.link(o)
        m = tpl.material_slots[0].material.copy(); o.data.materials.clear(); o.data.materials.append(m); im = bpy.data.images.load(f'{KIT}/{ch.split("_")[1]}_h_{n}@{view}.png'); im.pack()
        for x in m.node_tree.nodes:
            if x.type == 'TEX_IMAGE': im.colorspace_settings.name = x.image.colorspace_settings.name; im.alpha_mode = x.image.alpha_mode; x.image = im
        for c in [c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render']: o.animation_data.action.fcurves.remove(c)
        o.hide_render = True; mk[n] = o; cards.append(o)
    for o in cards:
        fc = next((c for c in o.animation_data.action.fcurves if c.data_path == 'hide_render'), None) if o.animation_data and o.animation_data.action else None
        v = {f: (fc.evaluate(f) > .5 if fc else o.hide_render) for f in range(467, 749)}; w = dict(v)
        for a, b, n in spans:
            for f in range(a, b + 1): w[f] = o is not mk[n]
        if w == v and fc: continue
        for f, x in w.items(): o.hide_render = x; o.keyframe_insert('hide_render', frame=f)
        for c in o.animation_data.action.fcurves:
            if c.data_path == 'hide_render':
                for k in c.keyframe_points: k.interpolation = 'CONSTANT'
        on = [f for f in w if not w[f]]; runs = []
        for f in on:
            if runs and f == runs[-1][1] + 1: runs[-1][1] = f
            else: runs.append([f, f])
        if 'vis' in o: o['vis'] = json.dumps(runs)
face(M, 'PR', [(486, 495, 'starstruck')])
face(M, 'QR', [(577, 606, 'hope'), (549, 555, 'startle'), (607, 621, 'nervous'), (622, 641, 'worried'), (642, 672, 'sad'), (694, 709, 'annoyed'), (710, 722, 'sad_tilt'), (723, 748, 'annoyed')])
# ---------------------------------------------------------------- framing (Q, gate v10): nobody is cut by the picture edge. Lens shift, so no figure turns
C_ = sc.camera; W2S = sc.render.resolution_x / sc.render.resolution_y; lc = next(c for c in C_.data.animation_data.action.fcurves if c.data_path == 'lens')
SHIFT = [(602, 0), (608, .225), (641, .225), (648, -.15), (685, -.15), (692, .235), (701, .235), (707, 0), (718, 0), (726, .215), (748, .215)]     # + = the picture content moves right, in widths: two-shot, slap on the frame, two-shot, monk, two-shot
LENS = [(602, 0), (608, 19.2), (641, 20.2), (648, 25.5), (685, 27.5), (692, 19.2), (701, 19.8), (707, 0), (718, 0), (726, 19.3), (748, 20)]          # 0 = the planned lens
lens = {}
for f in range(602, 749):
    own = lc.evaluate(f); q = [(a, v or lc.evaluate(a)) for a, v in LENS]; lens[f] = own if 707 <= f <= 718 or f == 602 else env(f, q)
    C_.data.shift_x = -env(f, SHIFT) * W2S; C_.data.keyframe_insert('shift_x', frame=f)
C_.data.shift_x = 0; C_.data.keyframe_insert('shift_x', frame=467); put(lc, lens)
sc['j2_hands'] = json.dumps([[c, d, f, round(x, 4), round(z, 4), round(w, 3)] for c, d, f, x, z, w in keep])      # j2_armfinal.py puts these paths back after the limb step
print('ACT2_OK'); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
