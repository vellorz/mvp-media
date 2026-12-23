"""demo_bakery.py: a six line story acted from the rows (python bpyrun.py -- J5.blend demo_bakery.py OUT.blend). Story frame n = scene frame 2000 + n."""
import bpy, sys, os, math, random, json, zlib
from mathutils import Vector, Matrix
HERE = os.environ.get('ACT', '/home/user/mvp-media/mockrun/motion/acting'); sys.path.insert(0, HERE)
import perf; from perf import track, put, curves, sm; from props2 import *; import actline
OUT = sys.argv[-1]; Z = 2000; A, B = Z + 1, Z + 446; sc = bpy.context.scene; O = bpy.data.objects; cam = O['cam_S19']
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
sc.camera = cam; sc['move_hold'] = json.dumps([['S19_shopman', '1', Z + 108, Z + 150]]); sc['arm_rest'] = json.dumps([['S19_shopman', 1, Z + 104, Z + 160, 'reach']]); sc['shots'] = json.dumps({'S19': [A, B - 1]})
for q in ('gate_contacts', 'details'):
    if q in sc: del sc[q]
# ---- the plan: one entry per action, words from the voice
P = {'chars': {'baker': dict(rig='S19_baker1', kind='baker1', dir=1, x=1.30, y=2.03, girth=1.18, arm='half', face='happy'), 'boss': dict(rig='S19_shopman', kind='shopman', dir=-1, x=2.75, y=1.96, face='neutral')},
     'props': {'loaf': 'baker', 'coin': 'boss'}, 'lines': [
  dict(text='This baker just made the perfect loaf.', w=Z + 50, type='show_off', who='baker', thing='loaf', why='he loves his loaf, so he smells it and holds it up to the light', rest={'boss': 'not in the picture yet'},
       tune={'who': dict(arm=[(-34, 'cheek', 11), (-9, 'half', 7), (8, 'high', 13), (42, 'half', 10)], face=[(-34, 'content'), (-9, 'happy'), (3, 'quiet_pride')])}),
  dict(text='His boss wants it.', w=Z + 108, type='want', who='boss', other='baker', thing='loaf', why='he is hungry for the loaf, so he comes in and reaches for it'),
  dict(text='He offers one whole coin.', w=Z + 166, type='offer', who='boss', other='baker', thing='coin', why='he wants the loaf cheap, so he shows a coin as if it were a lot', joke='one tiny coin held up like a treasure',
       tune={'who': dict(arm=[(-16, 'pocket', 9), (-6, 'pocket'), (10, ('at', -.24, .30), 12), (20, ('at', -.265, .30), 5)])}),
  dict(text='The baker says no.', w=Z + 229, type='refuse', who='baker', other='boss', thing='loaf', why='one coin is an insult, so he shuts his eyes and turns the loaf away', tune={'other': dict(arm=[(14, ('at', -.265, .30)), (28, 'pocket', 9), (40, 'hang', 8)])}),
  dict(text='So the boss just takes a bite.', w=Z + 302, type='take', who='boss', other='baker', thing='loaf', why='he will not pay, so he bites it while the baker looks away', joke='he bites it right out of the baker\'s hand',
       tune={'who': dict(lean=[(-26, 2), (-14, 5), (-9, 4), (-4, -8), (1, 31), (8, 31), (16, -3)], hip=[(-9, 0), (-4, -.03), (1, -.045), (8, -.045), (16, 0)], head=[(-4, -5), (1, 10), (7, 10), (15, 0), (19, 5), (23, -2), (27, 5), (31, -2), (35, 5), (39, -2)], arm=[(-27, 'chest', 9), (-8, 'hang', 8), (24, 'belly', 11)], step=[(-22, .10)], face=[(-40, 'side_eye'), (-24, 'sly'), (-4, 'determined'), (0, 'shout_teeth|angry_teeth'), (3, 'closed_annoyed'), (17, 'smug'), (23, 'happy'), (29, 'smug'), (35, 'happy')]),
             'other': dict(lean=[(-34, -6), (-22, -3), (5, -3), (9, -11), (24, -5)], arm=[(-14, 'half', 16)], face=[(-40, 'closed_annoyed'), (6, 'shock')])}),
  dict(text="And that's how he found out", w=Z + 352, type='realise', who='boss', other='baker', thing='loaf', why='it tastes old, so he stops chewing', tune={'other': dict(head=[(4, 0), (12, 9)], face=[(-9, 'annoyed'), (6, 'look_down')])}),
  dict(text='it was three weeks old.', w=Z + 397, type='hurt', who='boss', other='baker', thing='belly', why='he ate mould, so his stomach turns', joke='the baker turns the loaf, sees the mould and turns the good side back to the front',
       tune={'other': dict(lean=[(5, 0), (12, -7)], head=[(-17, 9), (-7, 9), (10, -8)], arm=[(20, 'guard', 10)], face=[(-10, 'surprise'), (6, 'side_eye'), (14, 'whistle|innocent')])})]}
bad, note = actline.check(P); print('ACTLINE', bad, note); assert not bad
T = actline.tracks(P, A, B); t = T['boss']; t['x'] = [(A, 2.75), (Z + 74, 2.75), (Z + 98, 2.08)] + [(f, x - .67) for f, x in t['x'][1:]]; t['walks'] = [(Z + 74, Z + 98, 7, -1, {1: .06, -1: -.06})]
S = actline.perform(P, T, cam, A, B); S['boss'].show = [(Z + 70, B)]
from bpy_extras.object_utils import world_to_camera_view
V = lambda f, c, d, l: (Z + f, (c, -.34, 1.02), (c, 2.2, d), l)
camkeys(cam, [V(1, 1.38, .95, 35), V(62, 1.38, .99, 38), V(92, 1.68, .95, 30), V(140, 1.68, .95, 31), V(176, 1.69, .96, 34), V(235, 1.68, .96, 34), V(282, 1.68, .96, 34), V(304, 1.62, .97, 37.5), V(330, 1.62, .97, 37), V(372, 1.68, .96, 37), V(410, 1.66, .94, 33), V(446, 1.66, .94, 32.5)], A, B, put, curves)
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
def loaf(bit):
    def fn(bm):
        la = bm.verts.layers.int.new('b'); bmesh.ops.create_uvsphere(bm, u_segments=300, v_segments=170, radius=1)
        for v in bm.verts:
            x, y, z = v.co; z = z if z > 0 else z * .55; v.co = (x * RX, y * RY, z * RZ)
        bites = [Vector((RX + .012, -.045, .035)), Vector((RX + .004, -.03, -.03)), Vector((RX - .012, -.075, .0))]; R = .062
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
                        w = (Vector((-.02, .02, 0)) - b).normalized(); k = d.dot(w); v.co += w * (-k + math.sqrt(max(0, k * k - d.length_squared + R * R))); v[la] = 1
            for f in bm.faces:
                if all(v[la] for v in f.verts): f.material_index = 1
    o = mesh('acd_bread%d' % bit, [CR, CU, GR], fn); return o
BITE = Z + 303; hand = O['S19_baker1_h3-1']; root = O['S19_baker1']; turn = [(A, 0), (Z + 375, 0), (Z + 386, 180), (Z + 410, 180), (Z + 421, 360)]
def lm(f):
    L = O['S19_baker1_lean'].matrix_world; h = hand.matrix_world.translation; r = root.matrix_world.to_3x3().to_4x4(); tilt = track([(A, -4), (Z + 18, -22), (Z + 34, -22), (Z + 42, -4), (Z + 58, 7), (Z + 90, 0), (Z + 300, 0), (Z + 303, 13), (Z + 309, -9), (Z + 318, 0)], f)
    return Matrix.Translation(h) @ r @ Matrix.Translation((.02, track([(A, -.075), (Z + 286, -.075), (Z + 298, -.15), (Z + 318, -.15), (Z + 330, -.075)], f), .064)) @ Matrix.Rotation(math.radians(tilt), 4, 'Y') @ Matrix.Rotation(math.radians(track(turn, f)), 4, 'Z')
for i, rng in ((0, (A, BITE)), (1, (BITE, B))):
    o = loaf(i); q = outline(o, .0048)
    for x in (o, q): vis(x, rng)
    follow(o, *rng, lm)
def coinf(bm): cyl(bm, .040, .012, Matrix.Rotation(math.pi / 2, 4, 'Z'), 40); cyl(bm, .029, .016, Matrix.Rotation(math.pi / 2, 4, 'Z'), 40)
cn = mesh('acd_coin', [GO], coinf); q = outline(cn, .0035); C0, C1 = Z + 158, Z + 256
for x in (cn, q): vis(x, (C0, C1))
bh, br = O['S19_shopman_h31'], O['S19_shopman']
follow(cn, C0, C1, lambda f: Matrix.Translation(bh.matrix_world.translation) @ br.matrix_world.to_3x3().to_4x4() @ Matrix.Translation((-.035, -.012, .042)) @ Matrix.Rotation(math.radians(track([(C0, 0), (Z + 180, 0), (Z + 190, 360)], f) + 8 * math.sin(f * .3)), 4, 'Z'))
random.seed(4)                                                                 # crumbs burst from the bite and fall
sc.frame_set(BITE); p0 = O['acd_bread1'].matrix_world @ Vector((RX - .02, -.09, .01))
for i in range(11):
    r = random.uniform(.006, .013); c = mesh('acd_fx_crumb%d' % i, [CU if i % 3 else CR], lambda bm: bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)); v = Vector((random.uniform(-.5, .5), random.uniform(-.35, -.05), random.uniform(.2, 1.3)))
    def cm(f, v=v):
        t = (f - BITE) / 30.; return Matrix.Translation(p0 + v * t + Vector((0, 0, -4.9 * t * t))) @ Matrix.Rotation(t * 9, 4, 'X')
    vis(c, (BITE, BITE + 17)); follow(c, BITE, BITE + 17, cm)
for o in list(O):                                                              # legs and arms throw their shadow again: the twins take the new curves and visibility
    r = O.get(o.name.replace('_SHW.001', '').replace('_SHW', '')) if '_SHW' in o.name and o.type == 'CURVE' else None
    if r and r != o and r.name.startswith(('S19_baker1', 'S19_shopman')) and r.type == 'CURVE':
        o.data = r.data; fc = curves(r, 'hide_render', 1)[0]; perf.hide(o, {f for f in range(A, B) if fc.evaluate(f) < .5}, A, B)
P['objects'] = {'loaf': ['acd_bread0', 'acd_bread1'], 'coin': ['acd_coin']}; sc['gate_answers'] = json.dumps(actline.answers(P)); sc.frame_set(A); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print('SAVED', OUT)
