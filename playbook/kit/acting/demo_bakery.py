"""demo_bakery.py: a six line story acted from the rows (python bpyrun.py -- J5.blend demo_bakery.py OUT.blend). Story frame n = scene frame 2000 + n."""
import bpy, sys, os, math, random, json, zlib
from mathutils import Vector, Matrix
HERE = os.environ.get('ACT', '/home/user/mvp-media/mockrun/motion/acting'); sys.path.insert(0, HERE)
import perf; from perf import track, put, curves, sm; from props2 import *; import actline
OUT = sys.argv[-1]; Z = 2000; A, B = Z + 1, Z + 463; BL, BH, BX = 18, .0, .04; sc = bpy.context.scene; O = bpy.data.objects
gone = [n for n in ('cam_S19', 'S19_baker1', 'S19_shopman', 'S19_sign_board') if n not in O]
if gone: sys.exit('demo_bakery.py needs the finished S19-S20 Lisbon blend (journey J5, ez6d2b), this one has no ' + ', '.join(gone))
cam = O['cam_S19']
# ---- the set stands still at f1362, only the fire lives
sc.frame_set(1362); keep = ('S19_baker1', 'S19_shopman', 'S19_baker2', 'cam_S19')
for o in list(O):
    if o.name.startswith(('S19_logs', 'S19_peel', 'S19_steam', 'S19_soot', 'S19_baker2')) or o.name.startswith('S20_'): o.animation_data_clear(); o.hide_render = True; continue
    if o.name.startswith(keep) or not (o.animation_data and o.animation_data.action): continue
    M = o.matrix_basis.copy(); h = o.hide_render; e = o.data.energy if o.type == 'LIGHT' else 0; o.animation_data_clear(); o.matrix_basis = M; o.hide_render = h
    if e: o.data.energy = e
    if '_flame' in o.name and 'firebox' in o.name:
        z = o.scale.z
        for f in (A, B): o.keyframe_insert('scale', index=2, frame=f)
        n = o.animation_data.action.fcurves[0].modifiers.new('NOISE'); n.scale = 5; n.strength = .5 * z; n.phase = zlib.crc32(o.name.encode()) % 97
sc.frame_start, sc.frame_end = A, B - 1
for m in list(sc.timeline_markers): sc.timeline_markers.remove(m)
sc.camera = cam; sc['move_hold'] = json.dumps([['S19_shopman', '1', Z + 108, Z + 150]]); sc['arm_rest'] = json.dumps([['S19_shopman', 1, Z + 104, Z + 160, 'reach'], ['S19_shopman', 1, Z + 180, Z + 194, 'tosses the coin']]); sc['shots'] = json.dumps({'S19': [A, B - 1]})
for q in ('gate_contacts', 'details'):
    if q in sc: del sc[q]
# ---- the plan: one entry per action, words from the voice
P = {'chars': {'baker': dict(rig='S19_baker1', kind='baker1', dir=1, x=1.30, y=2.03, girth=1.18, arm='half', face='happy'), 'boss': dict(rig='S19_shopman', kind='shopman', dir=-1, x=2.75, y=1.96, face='neutral')},
     'props': {'loaf': 'baker', 'coin': 'boss'}, 'objects': {'loaf': ['acd_bread0', 'acd_bread1'], 'coin': ['acd_coin']}, 'shot': 'S19', 'lines': [
  dict(text='This baker is very proud of his loaf.', w=Z + 47, type='show_off', who='baker', thing='loaf', why='he loves his loaf, so he smells it and holds it up to the light', rest={'boss': 'not in the picture yet'},
       tune={'who': dict(arm=[(-31, ('at', .262, .275), 11), (-9, 'half', 7), (8, 'high', 13), (42, 'half', 10)], face=[(-31, 'content'), (-9, 'happy'), (3, 'quiet_pride')])}),
  dict(text='His boss wants it.', w=Z + 106, type='want', who='boss', other='baker', thing='loaf', why='he is hungry for the loaf, so he comes in and reaches for it'),
  dict(text='He offers one whole coin.', w=Z + 166, type='offer', who='boss', other='baker', thing='coin', why='he wants the loaf cheap, so he shows a coin as if it were a lot', joke='one tiny coin held up like a treasure',
       tune={'who': dict(arm=[(-16, 'pocket', 9), (-4, 'pocket'), (10, ('at', -.24, .30), 12), (20, ('at', -.265, .30), 5)])}),
  dict(text='The baker says no.', w=Z + 231, type='refuse', who='baker', other='boss', thing='loaf', why='one coin is an insult, so he shuts his eyes and lifts the loaf out of reach',
       tune={'who': dict(lean=[(-4, 0), (4, -11), (30, -6)], arm=[(5, ('at', .24, .60), 7)]), 'other': dict(head=[(9, 0), (15, -9), (24, -8), (31, 3)], face=[(9, 'look_up'), (24, 'annoyed')], arm=[(14, ('at', -.265, .30)), (22, ('at', -.265, .30)), (35, 'pocket', 10), (46, 'hang', 8)])}),
  dict(text='So the boss just takes a bite.', w=Z + 305, type='take', who='boss', other='baker', thing='loaf', why='he will not pay, so he bites it while the baker is busy being proud', joke='he bites it right off the baker\'s hand',
       tune={'who': dict(lean=[(-30, 2), (-14, 5), (-9, 4), (-4, -7), (1, BL), (8, BL), (15, -3)], hip=[(-9, 0), (-4, -.02), (1, BH), (8, BH), (15, 0)], head=[(-4, -5), (1, 4), (8, 4), (15, 0), (19, 5), (23, -2), (27, 5), (31, -2), (37, 4), (43, 0)], arm=[(-30, 'chest', 9), (-8, 'hang', 8), (24, 'belly', 11)],
                              step=[(-31, .09), (-17, BX), (17, -.13)], face=[(-40, 'side_eye'), (-28, 'sly'), (-4, 'determined'), (0, 'shout_teeth|angry_teeth'), (6, 'closed_annoyed'), (16, 'smug'), (22, 'happy'), (28, 'smug'), (34, 'happy')]),
             'other': dict(lean=[(-34, -7), (-22, -5), (5, -5), (9, -13), (24, -5)], head=[(-34, -8), (5, -8), (9, -10), (24, 0)], arm=[(-14, ('at', .25, .27), 20)], face=[(-36, 'quiet_pride'), (6, 'shock')])}),
  dict(text="And that's how he found out", w=Z + 349, type='realise', who='boss', other='baker', thing='loaf', why='it tastes odd, so he chews slower and looks at the loaf', joke='the baker turns the loaf round: mould',
       tune={'who': dict(face=[(-4, 'deadpan'), (7, 'skeptical'), (24, 'look_down'), (41, 'stunned')], head=[(-4, 0), (4, 4), (10, 0), (24, 8), (38, 8), (44, -5)], lean=[(-2, 0), (24, 11), (38, 11), (45, 7), (55, 6)], arm=[(16, 'guard', 9), (40, 'chest', 6)]),
             'other': dict(head=[(6, 0), (14, 9), (40, 9)], lean=[(6, -4), (16, 3)], arm=[(18, ('at', .29, .30), 12)], face=[(-10, 'annoyed'), (6, 'look_down'), (42, 'surprise')])}),
  dict(text='it was three weeks old.', w=Z + 408, type='hurt', who='boss', other='baker', thing='belly', why='he ate mould, so his stomach turns', joke='the baker turns the good side back to the front',
       tune={'who': dict(face=[(-1, 'wince_o'), (12, 'squeeze'), (22, 'wince_o'), (34, 'squeeze')], arm=[(3, 'mouth', 6), (22, 'belly', 8), (40, ('at', -.15, .06), 7)]), 'other': dict(lean=[(5, 0), (12, -7)], head=[(5, 9), (12, -6), (30, -6), (39, -9), (47, -3)], arm=[(22, 'guard', 10), (44, 'half', 8)], face=[(6, 'side_eye'), (16, 'whistle|innocent')])})]}
# Example for the ACTIONS only. Owner, Dec 23: too slow, one place for too long. The check refuses it on pace, and must: do not copy the timing.
P['pace'] = dict(n_words=39, talk=(.16, 13.86), frames=462, scenes=[0], views=[0, 78, 165, 221, 291, 322, 371, 407])
bad, note = actline.check(P); print('ACTLINE', bad, note); assert not [x for x in bad if not x.startswith('pace')]
T = actline.tracks(P, A, B); t = T['boss']; t['x'] = [(A, 2.75), (Z + 74, 2.75), (Z + 98, 2.08)] + [(f, x - .67) for f, x in t['x'][1:]]; t['walks'] = [(Z + 74, Z + 98, 7, -1, {1: .06, -1: -.06})]
S = actline.perform(P, T, cam, A, B); S['boss'].show = [(Z + 70, B)]
from bpy_extras.object_utils import world_to_camera_view
V = lambda f, c, d, l: (Z + f, (c, -.34, 1.02), (c, 2.2, d), l)
# a new view on each beat, fast pushes instead of cuts: loaf, both, coin, the no, the bite, both, the mould, both
camkeys(cam, [V(1, 1.40, .98, 39), V(62, 1.40, 1.02, 43), V(66, 1.41, 1.02, 43), V(90, 1.68, .96, 31), V(158, 1.68, .97, 32), V(172, 1.68, 1.02, 41), V(214, 1.68, 1.02, 42), V(228, 1.66, 1.00, 32), V(268, 1.66, 1.00, 32), V(284, 1.66, 1.02, 36), V(298, 1.57, 1.07, 43), V(316, 1.56, 1.07, 43), V(328, 1.62, 1.02, 39), V(366, 1.62, 1.02, 40),
              V(376, 1.65, 1.05, 50), V(402, 1.67, 1.05, 51), V(412, 1.69, .97, 34), V(462, 1.62, .96, 35)], A, B, put, curves)
for s in S.values(): s.bake()
# ---- the baker's hat: shown again, and it lags behind the head and hops (spring on the head's own movement)
hp, hat = O['S19_baker1_hp'], O['S19_baker1_hat']; on = set(range(A, B)); W = {}
for n in ('hat_QR', 'under_QR', 'hat_QR_SHW', 'under_QR_SHW'): perf.hide(O['S19_baker1_' + n], on, A, B)
for f in range(A, B): sc.frame_set(f); m = hp.matrix_world; W[f] = (m.translation.x, m.translation.z, m.to_euler().y)
rot, zz, vr, vz, r, z = {}, {}, 0., 0., 0., 0.
for f in range(A, B):
    g = lambda i, q: W[min(max(q, A), B - 1)][i]; acc = lambda i: g(i, f + 1) - 2 * g(i, f) + g(i, f - 1)
    vr += -.30 * r - .34 * vr - 2.2 * acc(2) - 4.0 * acc(0); r += vr; vz += -.32 * z - .30 * vz - 1.6 * acc(1); z += vz; z = max(0., z); vz = max(vz, 0.) if z == 0 else vz
    rot[f], zz[f] = max(-.22, min(.22, r)), min(.045, z)
b0 = tuple(hat.location); c = curves(hat, 'location', 3); put(c[0], {f: b0[0] for f in on}, A, B); put(c[1], {f: b0[1] for f in on}, A, B); put(c[2], {f: .3225 + zz[f] for f in on}, A, B); put(curves(hat, 'rotation_euler', 3)[1], {f: rot[f] for f in on}, A, B)
print('HAT', max(zz.values()), max(map(abs, rot.values())))
for n in ('S19_sign_board', 'S19_sign_text'): bpy.data.objects.remove(O[n])       # half a sign reads as a mistake
# ---- props
CR, CU, GR, INK, GO = flat('acd_crust', (.52, .22, .055)), flat('acd_crumb', (.93, .76, .46)), flat('acd_mould', (.17, .42, .16)), flat('acd_ink', (.012, .008, .006)), flat('acd_gold', (.95, .58, .06), .12, .35)
def outline(o, w):
    m = bpy.data.materials.get('acd_shell')
    if not m:
        m = bpy.data.materials.new('acd_shell'); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); g, e, tr, mx, ou = [N.new('ShaderNode' + n) for n in ('NewGeometry', 'Emission', 'BsdfTransparent', 'MixShader', 'OutputMaterial')]
        e.inputs[0].default_value = (.012, .008, .006, 1); L.new(g.outputs['Backfacing'], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(e.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], ou.inputs[0])
    q = o.copy(); q.data = o.data.copy(); q.name = o.name + '_ink'; coll().objects.link(q); q.data.materials.clear(); q.data.materials.append(m)
    for p in q.data.polygons: p.material_index = 0
    q.modifiers.clear(); q.animation_data_clear(); q.data.update()
    for v in q.data.vertices: v.co += v.normal * w
    q.parent = o; q.matrix_parent_inverse = Matrix(); q.matrix_basis = Matrix()
    for a in ('visible_shadow', 'visible_diffuse', 'visible_glossy', 'visible_transmission'): setattr(q, a, False)
    return q
RX, RY, RZ = .150, .105, .088
def loaf(bit, nu=300, nv=170, name='acd_bread%d'):
    def fn(bm):
        la = bm.verts.layers.int.new('b'); bmesh.ops.create_uvsphere(bm, u_segments=nu, v_segments=nv, radius=1)
        for v in bm.verts:
            x, y, z = v.co; z = z if z > 0 else z * .55; v.co = (x * RX, y * RY, z * RZ)
        # through the whole end, so the bite is still there when the loaf turns round
        bites = [Vector((RX + .012, -.045, .035)), Vector((RX + .004, -.03, -.03)), Vector((RX - .012, -.075, .0))]; bites += [Vector((b.x, -b.y, b.z)) for b in bites]; R = .062
        for f in bm.faces:
            c = f.calc_center_median(); f.smooth = True; f.material_index = 0
            for i, sx in enumerate((-.075, -.01, .055)):                       # three cuts in the crust, front and back
                u = (c.x - sx - .35 * c.z + .01) / .011; t = (c.z - .03) / .036
                if u * u + t * t < 1: f.material_index = 1
            if c.y > .02:                                                      # mould on the back
                for mx, mz, r in ((-.05, .02, .036), (.03, .045, .028), (.075, .005, .030), (-.005, -.02, .022), (-.10, .0, .018)):
                    a = math.atan2(c.z - mz, c.x - mx)
                    if math.hypot(c.x - mx, c.z - mz) < r * (1 + .18 * math.sin(5 * a + mx * 60)): f.material_index = 2
        if bit:
            for v in bm.verts:
                for b in bites:
                    d = v.co - b
                    if d.length < R:
                        w = (Vector((-.02, -math.copysign(.02, b.y), 0)) - b).normalized(); k = d.dot(w); v.co += w * (-k + math.sqrt(max(0, k * k - d.length_squared + R * R))); v[la] = 1
            for f in bm.faces:
                if all(v[la] for v in f.verts): f.material_index = 1
    o = mesh(name % bit, [CR, CU, GR], fn); return o
BITE = Z + 306; hand = O['S19_baker1_h3-1']; root = O['S19_baker1']; turn = [(A, 0), (Z + 377, 0), (Z + 387, 180), (Z + 423, 180), (Z + 435, 360)]
def lm(f):
    L = O['S19_baker1_lean'].matrix_world; h = hand.matrix_world.translation; r = root.matrix_world.to_3x3().to_4x4(); tilt = track([(A, -4), (Z + 16, -8), (Z + 31, -8), (Z + 39, -4), (Z + 55, 7), (Z + 88, 0), (Z + 226, 0), (Z + 236, -8), (Z + 270, -8), (Z + 288, 0), (Z + 303, 0), (Z + 306, 7), (Z + 312, -9), (Z + 320, 0)], f)
    return Matrix.Translation(h) @ r @ Matrix.Translation((.02, track([(A, -.075), (Z + 288, -.075), (Z + 300, -.15), (Z + 320, -.15), (Z + 332, -.075)], f), .064)) @ Matrix.Rotation(math.radians(tilt), 4, 'Y') @ Matrix.Rotation(math.radians(track(turn, f)), 4, 'Z')
for i, rng in ((0, (A, BITE)), (1, (BITE, B))):
    o = loaf(i); c = loaf(i, 96, 56, 'acd_rough%d'); q = outline(c, .0048); q.name = o.name + '_ink'; q.parent = o; bpy.data.objects.remove(c)      # ink from a rough mesh: on the fine one it breaks up into black specks
    for x in (o, q): vis(x, rng)
    follow(o, *rng, lm)
def coinf(bm): cyl(bm, .040, .012, Matrix.Rotation(math.pi / 2, 4, 'Z'), 40); cyl(bm, .029, .016, Matrix.Rotation(math.pi / 2, 4, 'Z'), 40)
cn = mesh('acd_coin', [GO], coinf); q = outline(cn, .0035); C0, C1 = Z + 163, Z + 268
for x in (cn, q): vis(x, (C0, C1))
toss = lambda f: 4.9 * max(0, (f - Z - 182) * (Z + 192 - f)) / 900        # one flip in the air, true falling speed, back into the same fingers
bh, br = O['S19_shopman_h31'], O['S19_shopman']
follow(cn, C0, C1, lambda f: Matrix.Translation(bh.matrix_world.translation) @ br.matrix_world.to_3x3().to_4x4() @ Matrix.Translation((-.035, -.012, .042 + toss(f))) @ Matrix.Rotation(math.radians(8 * math.sin(f * .3)), 4, 'Z') @ Matrix.Rotation(math.radians(track([(C0, 0), (Z + 182, 0), (Z + 192, 360)], f)), 4, 'X') @ Matrix.Scale(track([(C0, .08), (C0 + 5, 1.), (C1 - 6, 1.), (C1 - 1, .08)], f), 4))
random.seed(4)                                                                 # crumbs burst from the bite and fall
sc.frame_set(BITE); m = O['S19_shopman_hp'].matrix_world @ Vector((-.042, 0, .072)); e = O['acd_bread1'].matrix_world @ Vector((RX - .03, 0, .005)); print('BITE off by', [round(v, 3) for v in (m - e)])
p0 = O['acd_bread1'].matrix_world @ Vector((RX - .02, -.09, .01))
for i in range(11):
    r = random.uniform(.006, .013); c = mesh('acd_fx_crumb%d' % i, [CU if i % 3 else CR], lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)); v = Vector((random.uniform(-.5, .5), random.uniform(-.35, -.05), random.uniform(.2, 1.3)))
    def cm(f, v=v):
        t = (f - BITE) / 30.; return Matrix.Translation(p0 + v * t + Vector((0, 0, -4.9 * t * t))) @ Matrix.Rotation(t * 9, 4, 'X')
    vis(c, (BITE, BITE + 17)); follow(c, BITE, BITE + 17, cm)
for o in list(O):                                                              # legs and arms throw their shadow again: the twins take the new curves and visibility
    r = O.get(o.name.replace('_SHW.001', '').replace('_SHW', '')) if '_SHW' in o.name and o.type == 'CURVE' else None
    if r and r != o and r.name.startswith(('S19_baker1', 'S19_shopman')) and r.type == 'CURVE':
        o.data = r.data; fc = curves(r, 'hide_render', 1)[0]; perf.hide(o, {f for f in range(A, B) if fc.evaluate(f) < .5}, A, B)
# what limbchecks.sh reads: who answers whom, what flies, who holds what (the loaf is swapped at the bite, the coin leaves the hand for the flip)
C = {c['prop']: c for c in actline.contacts(P, B)}
sc['gate_contacts'] = json.dumps([dict(C['acd_bread0'], grab=A, release=BITE - 1), dict(C['acd_bread1'], grab=BITE, release=B - 1), dict(C['acd_coin'], grab=C0 + 5, release=Z + 182), dict(C['acd_coin'], grab=Z + 192, release=C1 - 7)])
sc['gate_steps'] = json.dumps(dict(video='acting demo', carried=[], actions=[], flights=[dict(shot='S19', prop='^acd_coin$', what='the boss flips the coin', f0=Z + 180, f1=Z + 193, kind='toss', ends='hand')]))
sc['gate_answers'] = json.dumps(actline.answers(P)); sc.frame_set(A); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print('SAVED', OUT)
