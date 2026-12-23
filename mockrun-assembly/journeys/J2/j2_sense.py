"""j2_sense.py : every move needs a reason (owner + verifier, 00:29Z Dec 23).   bpyrun.py -- X.blend j2_sense.py      after j2_polish.py, before finalcam and the sleeves.
S06 f467-513: he is already walking to the shop when the picture arrives: the steady part of his walk (f496-513, one full cycle) runs backwards to f467, normal arm swing, one
     determined face until the wide view, no pointing, no standing. The camera travels and turns with him, so he keeps his place in the picture.
S09 f710-748: nobody offers or flicks a spoon. "Nobody" lands: his face falls and he hugs the spoon; the shop man's hand comes back from the wave to his belly and stays."""
import bpy, json, math
from mathutils import Vector
O = bpy.data.objects; sc = bpy.context.scene; M, S = 'S06_monk', 'S06_shopman'; A, B = 467, 748
assert not sc.get('j2_sense'), 'already done'
src = open(__file__.replace('j2_sense', 'j2_polish')).read(); ns = dict(bpy=bpy, math=math, O=O, __file__=__file__.replace('j2_sense', 'j2_polish'))
exec(src[src.index('src = open'):src.index("if not sc.get('j2_polish')")], ns); arm, at, path = ns['arm'], ns['at'], ns['path']
E = lambda u: (lambda u: u * u * (3 - 2 * u))(min(1, max(0, u)))
def curve(idb, p, i, f0=A):
    a = idb.animation_data and idb.animation_data.action; c = a and a.fcurves.find(p, index=i)
    if not c: idb.keyframe_insert(p, index=-1 if p == 'hide_render' else i, frame=f0); c = idb.animation_data.action.fcurves.find(p, index=i)
    return c
def put(c, V):
    for k in [k for k in c.keyframe_points if min(V) <= k.co[0] <= max(V) and abs(k.co[0] - round(k.co[0])) > .01]: c.keyframe_points.remove(k, fast=True)
    for f, v in V.items(): c.keyframe_points.insert(f, v, options={'FAST'}).interpolation = 'LINEAR'
    c.update()
# ------------------------------------------------------------------ S06: the walk
SEAM, P = 496, 18; DX = .878; W0 = range(A, SEAM); s_of = lambda f: f + P * math.ceil((SEAM - f) / P); n_of = lambda f: math.ceil((SEAM - f) / P)
r = O[M]; rx, ry, rz = (curve(r, 'location', i) for i in range(3)); slope = (ry.evaluate(513) - ry.evaluate(496)) / (rx.evaluate(513) - rx.evaluate(496)); v = DX / P
old = {f: (rx.evaluate(f), ry.evaluate(f)) for f in W0}; x0, y0 = rx.evaluate(SEAM), ry.evaluate(SEAM)
new = {f: (x0 - v * (SEAM - f), y0 - v * slope * (SEAM - f)) for f in W0}; rs = {f: (rx.evaluate(s_of(f)), ry.evaluate(s_of(f))) for f in W0}; bob = {f: rz.evaluate(s_of(f)) for f in W0}
flat = lambda y: y if y >= y0 else y0 - .06 * (1 - math.exp((y - y0) / .06))      # further back he walks beside the kerb: its stone is 4 cm higher and hides every shoe that stands nearer than y 1.78
for nm in ('wleg-1', 'wleg+1', 'wleg-1F', 'wleg+1F'):
    d = O[M + '_' + nm].data; k = len(d.splines[0].points); foot = nm.endswith('F')
    for i in range(k):
        for j in range(3):
            c = curve(d, 'splines[0].points[%d].co' % i, j); V = {}
            for f in W0:
                g = s_of(f); hip = (new[f][j] - rs[f][j]) if j < 2 else 0; gr = -DX * n_of(f) * (1, slope, 0)[j]; w = 1 if foot else i / (k - 1); V[f] = c.evaluate(g) + hip * (1 - w) + gr * w; V[f] = flat(V[f]) if j == 1 else V[f]
            put(c, V)
        c = curve(d, 'splines[0].points[%d].co' % i, 3); put(c, {f: c.evaluate(s_of(f)) for f in W0})      # weight = how sharp the knee is
new = {f: (p[0], flat(p[1])) for f, p in new.items()}
put(rx, {f: p[0] for f, p in new.items()}); put(ry, {f: p[1] for f, p in new.items()}); put(rz, bob)
wh = curve(O[M + '_whole'], 'location', 2); put(wh, {f: wh.evaluate(s_of(f)) for f in W0})
L, H = O[M + '_lean'], O[M + '_hp']; out = lambda f: E((f - 508) / 7)         # own overlay of the pointing pose fades into the walk that was there
c = curve(L, 'location', 2); put(c, {f: .637 for f in range(A, 514)})
sw = lambda f, lag=0: math.cos(2 * math.pi * (f - 516 - lag) / 9)
c = curve(L, 'rotation_euler', 1); put(c, {f: math.radians(4.3 + 1.4 * sw(f)) * (1 - out(f)) + c.evaluate(f) * out(f) for f in range(A, 516)})
c = curve(H, 'rotation_euler', 1); put(c, {f: math.radians(-1.5 - 1.6 * sw(f, 2)) * (1 - out(f)) + c.evaluate(f) * out(f) for f in range(A, 516)})
for i in (0, 2): c = curve(L, 'rotation_euler', i); put(c, {f: 0 for f in range(A, 514)})
ap = [curve(O[M + '_ap-1'], 'location', i).evaluate(505) for i in (0, 2)]; G = {}
for f in range(A, 520):                                                      # near arm against the near leg: forward at 487, 505, 523, back at 478, 496, 514
    q = math.radians(4 + 31 * math.cos(2 * math.pi * (f - 523) / 18)); R = .345 - .012 * math.cos(4 * math.pi * (f - 523) / 18); h = ap[0] + R * math.sin(q), ap[1] - R * math.cos(q); w = E((f - 512) / 7); o = at(M, -1, f); G[f] = tuple(a + (b - a) * w for a, b in zip(h, o))
for i in (0, 2): c = curve(O[M + '_ap-1'], 'location', i); put(c, {f: ap[i // 2] for f in range(A, 505)})
arm(M, -1, G)
# who is shown: the walk drawing, one arm, from the first frame on, the same objects as at f500
faces = [o for o in O if o.name.startswith(M + '_d_')]; sc.frame_set(500)
state = {o: o.hide_render for o in O if o.name.startswith(M) and o not in faces and o.type != 'EMPTY'}
def hide(o, V):
    fc = curve(o, 'hide_render', 0); keep = {f: fc.evaluate(f) > .5 for f in (max(V) + 1,)}; V = {**V, **keep}
    for f, x in V.items(): o.hide_render = x; o.keyframe_insert('hide_render', frame=f)
    for k in fc.keyframe_points: k.interpolation = 'CONSTANT'
for o, h in state.items(): hide(o, {f: h for f in range(A, 500)})
def show(ch, view, spans):
    for o in [o for o in O if o.name.startswith(ch + '_d_') and not o.name.endswith('_SHW')]:
        V = {f: o.name != f'{ch}_d_{n}~{view}' for a, b, n in spans for f in range(a, b + 1)}; fc = o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render')
        if not fc and all(V.values()) and o.hide_render: continue
        assert any(f'{ch}_d_{n}~{view}' in O for _, _, n in spans); hide(o, V)
        if 'vis' in o:
            fc = curve(o, 'hide_render', 0); runs = []
            for f in range(A, B + 1):
                if fc.evaluate(f) < .5: runs = runs[:-1] + [[runs[-1][0], f]] if runs and runs[-1][1] == f - 1 else runs + [[f, f]]
            o['vis'] = json.dumps(runs)
show(M, 'PR', [(A, 479, 'determined'), (480, 487, 'determined+browup'), (488, 503, 'determined'), (504, 513, 'happy')])
# the barrel and the small sack make room: both a hand further to the wall
for n, d in (('barrel.003', (0, .08)), ('sack.002', (.12, .05))): O[n].location.x += d[0]; O[n].location.y += d[1]
# camera: goes along with him, then turns so that he keeps the place in the picture he had
C = sc.camera; cx, cy, yaw = curve(C, 'location', 0), curve(C, 'location', 1), curve(C, 'rotation_euler', 2); K = {}
for f in W0:
    d = [new[f][i] - old[f][i] for i in (0, 1)]; c0 = cx.evaluate(f), cy.evaluate(f); c1 = c0[0] + .75 * d[0], c0[1] + .4 * d[1]
    az = lambda p, c: math.atan2(p[1] - c[1], p[0] - c[0]); K[f] = (*c1, yaw.evaluate(f) + az(new[f], c1) - az(old[f], c0))
for c, i in ((cx, 0), (cy, 1), (yaw, 2)): put(c, {f: k[i] for f, k in K.items()})
# ------------------------------------------------------------------ S09: "Nobody will buy that."
show(M, 'QR', [(710, 720, 'annoyed'), (721, B, 'sad_tilt')])      # he frowns at "a monk?", his face falls on "Nobody" (heard from f719)
# mouths on the approved character voices (vo_cast.wav, loudness read per frame): "I" 563-566, "can" 568-572, "bake" 574-580; "will" 733-736, "buy" 740, "that" 743-748
show(M, 'QR', [(563, 566, 'proud+tD'), (567, 567, 'proud+tC'), (568, 569, 'proud+tT'), (570, 572, 'proud+tD'), (573, 573, 'proud+tC'), (574, 576, 'proud+tD'), (577, 579, 'proud+tT'), (580, 580, 'proud+tC')])
show(S, 'QL', [(735, 737, 'smug+tL'), (738, 739, 'smug+browup+tP'), (740, 742, 'smug+browup+tD'), (743, 745, 'smug+tD'), (746, 748, 'smug+tT')])
sc.frame_set(733); sp, h3 = O[M + '_spoon'], O[M + '_h3-1']; rel = h3.matrix_world.inverted() @ sp.matrix_world
a = at(M, -1, 733); arm(M, -1, {f: path([(733, a), (741, (a[0] - .012, a[1] + .022)), (B, (a[0] - .012, a[1] + .020))], f) for f in range(733, B + 1)})
for f in range(734, B + 1):
    sc.frame_set(f); m = (sp.parent.matrix_world @ sp.matrix_parent_inverse).inverted() @ (h3.matrix_world @ rel); l, q, _ = m.decompose(); sp.location = l; sp.rotation_euler = q.to_euler(sp.rotation_mode, sp.rotation_euler)
    sp.keyframe_insert('location', frame=f); sp.keyframe_insert('rotation_euler', frame=f)
def settle(o, p, i, to, a=733, n=9, f1=B, rad=False):
    c = curve(o, p, i); s = c.evaluate(a); to = math.radians(to) if rad else to; put(c, {f: s + (to - s) * E((f - a) / n) + (math.radians(.35) if rad else .0025) * math.sin((f - a) / 6.5) for f in range(a, f1 + 1)})
settle(L, 'rotation_euler', 1, 4.5, rad=True); settle(L, 'location', 2, .606); settle(H, 'rotation_euler', 1, 12, rad=True)
sl, sh = O[S + '_lean'], O[S + '_hp']; settle(sl, 'rotation_euler', 1, 2.5, a=737, rad=True); settle(sh, 'rotation_euler', 1, -4, a=737, rad=True)
a = at(S, 1, 735); arm(S, 1, {f: path([(735, a), (740, (.33, .12)), (745, (.155, .035)), (B, (.155, .030))], f) for f in range(735, B + 1)})
D = json.loads(sc['details']); sc['details'] = json.dumps([dict(x, what='he hugs the spoon as his face falls; loose thread where the button was') if x.get('shot') == 'S09' else x for x in D])
sc['far_hidden'] = json.dumps([[M, '1', A, 748], [S, '-1', 548, 748]]); sc['move_hold'] = json.dumps([x for x in json.loads(sc['move_hold']) if x[:2] != [M, '-1'] or x[2] != 485])
sc['j2_sense'] = 1; print('SENSE_OK', 'slope', round(slope, 3), 'start', [round(q, 2) for q in new[A]]); bpy.ops.wm.save_as_mainfile(filepath=bpy.data.filepath)
