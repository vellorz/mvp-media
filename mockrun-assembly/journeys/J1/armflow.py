"""armflow.py (J1, owner 22:30Z + 22:34Z Dec 21: arms glitch and curve the wrong way). One pass that owns the whole arm, instead of limbroot, armpose,
armsettle and handjitter correcting each other frame by frame (that is where the elbow flips came from).
Rick (track M, 6 clips, 20 characters, Dec 21 22:36Z): each arm bows AWAY from the body on its own side, elbow a little down; only in full profile do both
elbows point back. An idle hand hangs just past the body's own edge, never on the belly (idle elbow 150-170 deg). Noodle length constant (1.19 head widths incl. mitten); near arm in front of the body, far arm behind it on 3/4 and side views.
Every frame: hand path low-passed in screen space relative to the shoulder (free frames only), elbow side from the rule above, the signed bend
low-passed too, so an elbow can only change side by passing through straight over ~8 frames.
  bpyrun.py -- X.blend armflow.py OUT.blend CHAR:SIDE:F0-F1 [...]      listed spans = hand touches the world there: hand kept as it is"""
import bpy, sys, re, math
from mathutils import Vector
a = [x for x in sys.argv[1:] if x != '--']; OUT = next(x for x in a if x.endswith('.blend')); HARD = {}; ACT = {}
for x in a:
    m = re.fullmatch(r'(\w+):(-?1):(\d+)-(\d+)', x)
    if m: HARD.setdefault((m[1], m[2]), []).append((int(m[3]), int(m[4])))
    m = re.fullmatch(r'(\w+):(-?1):(\d+)-(\d+):act', x)              # gesture on or in front of the body: smoothed, but not moved off the belly
    if m: ACT.setdefault((m[1], m[2]), []).append((int(m[3]), int(m[4])))
sc = bpy.context.scene; O = bpy.data.objects; cam = O['cam_S01']; ARML = 1.19
def vis(o): return not o.hide_render
def ctr(o): return sum((o.matrix_world @ Vector(c) for c in o.bound_box), Vector()) / 8
def halfwidth(o, _c={}):
    """half the painted width of the torso card at the hip row, in m"""
    import numpy as np
    for sl in o.material_slots:
        for n in (sl.material.node_tree.nodes if sl.material and sl.material.node_tree else []):
            if n.type == 'TEX_IMAGE' and n.image and n.image.size[0]:
                if n.image.name not in _c:
                    w, h = n.image.size; al = np.array(n.image.pixels[:], dtype=np.float32).reshape(h, w, 4)[:, :, 3] > .5
                    ys = np.nonzero(al.any(1))[0]; xs = np.nonzero(al[int(ys.min() + .3 * (ys.max() - ys.min()))])[0]; _c[n.image.name] = (xs.max() - xs.min() + 1) / w if len(xs) else .5
                return _c[n.image.name] * o.dimensions.x / 2
    return .25 * o.dimensions.x
def gauss(d, f, s, frames):
    acc, w = None, 0.0
    for g in range(f - int(3 * s) - 1, f + int(3 * s) + 2):
        if g in frames: k = math.exp(-(g - f) ** 2 / (2 * s * s)); acc = d[g] * k if acc is None else acc + d[g] * k; w += k
    return acc / w
KEYS = {}
for c in [o for o in O if o.type == 'EMPTY' and O.get(o.name + '_lean') and O.get(o.name + '_n31')]:
    n = c.name; face = next(o for o in c.children_recursive if '_d_' in o.name and o.type == 'MESH'); HW = face.dimensions.x * 810 / 1024; L = ARML * HW
    torsos = [o for o in c.children_recursive if o.type == 'MESH' and re.search(r'_btop(_y[+-]\d+)?$', o.name)]
    for sd in ('1', '-1'):
        n3, ap, b3, b3b, h3 = (O.get(n + k + sd) for k in ('_n3', '_ap', '_b3', '_b3b', '_h3')); hard = HARD.get((n, sd), []); X = {}
        for f in range(sc.frame_start, sc.frame_end + 1):
            sc.frame_set(f); tv = [o for o in torsos if vis(o)]
            if not vis(n3) or not tv: continue
            M = cam.matrix_world; R3 = M.to_3x3(); R, U, B = (R3.col[i].normalized() for i in range(3)); t = tv[0]; m = re.search(r'_y([+-]\d+)$', t.name); yaw = int(m[1]) if m else 0
            A = ap.matrix_world.translation.copy(); r = h3.matrix_world.translation - A; tc = ctr(t)
            hm = [x for x in h3.children_recursive if x.type == 'MESH' and '_hand' in x.name and vis(x)]
            F = 0 if abs(yaw) < 22 else (1 if yaw > 0 else -1); out = 1 if (A - tc).dot(R) >= 0 else -1
            X[f] = dict(q=Vector((r.dot(R), r.dot(U), r.dot(B))), A=A, R=R, U=U, B=B, yaw=yaw, F=F, tc=tc, cp=M.translation.copy(), mitt=(ctr(hm[0]) - h3.matrix_world.translation).length if hm else 0.0,
                        tn=(t.matrix_world.to_3x3() @ t.data.polygons[0].normal).normalized(), edge=((tc - A).dot(R) * out + halfwidth(t) + .03 * HW, out), pref=Vector((-F if abs(yaw) >= 75 else out, -.55)))
        if not X: continue
        for f, x in X.items():                                     # idle hand: just past the body's edge on its own side
            g_ = min([1.0] + [max(0.0, max(a_ - f, f - b_)) / 6.0 for a_, b_ in hard + ACT.get((n, sd), [])]); e_, o_ = x['edge']; v = x['q']
            if v.y < -.45 * L and v.x * o_ < e_: x['q'] = Vector((v.x + (e_ - v.x * o_) * o_ * g_, v.y, v.z))
        fr = set(X); q = {f: X[f]['q'] for f in fr}; pf = {f: X[f]['pref'] for f in fr}; bow = {}; Q = {}
        def free(f): return min([1.0] + [max(0.0, max(a_ - f, f - b_)) / 6.0 for a_, b_ in hard])
        for f in fr:
            w = free(f); g = gauss(q, f, 2.2, fr); v = q[f].lerp(g, w); lim = .97 * (L - X[f]['mitt'])
            if v.length > lim and w > 0: v = v * (1 + (lim / v.length - 1) * w)
            Q[f] = v
        for f in fr:
            v = Vector((Q[f].x, Q[f].y)); Lr = (L - X[f]['mitt']) * 1.04; ch = Q[f].length; lo, hi = 0.0, Lr
            for _ in range(24):
                s = (lo + hi) / 2
                if math.hypot(ch / 3, s) + math.hypot(ch / 3, .2 * s) + math.hypot(ch / 3, .8 * s) < Lr: lo = s
                else: hi = s
            d = v.normalized() if v.length > 1e-4 else Vector((0, -1)); p = Vector((-d.y, d.x)); side = p.dot(gauss(pf, f, 3.0, fr))
            bow[f] = lo * max(-1.0, min(1.0, side / .22))          # near-ambiguous side = nearly straight arm, never a random flip
        for f in sorted(fr):
            x = X[f]; v = Q[f]; s = gauss(bow, f, 2.5, fr); d = Vector((v.x, v.y)); d = d.normalized() if d.length > 1e-4 else Vector((0, -1)); p = Vector((-d.y, d.x))
            W3 = lambda e: x['A'] + x['R'] * e.x + x['U'] * e.y + x['B'] * e.z
            P = {h3: W3(v), b3: W3(v / 3 + Vector((p.x, p.y, 0)) * s), b3b: W3(v * 2 / 3 + Vector((p.x, p.y, 0)) * s * .8)}
            far = abs(x['yaw']) >= 45 and sd == ('1' if x['F'] > 0 else '-1'); dz = .01 + 1.5 * n3.data.bevel_depth * abs(n3.matrix_world.to_scale().x); w = free(f)
            for o, T in P.items():                                 # layer against the torso card, sliding along the camera ray (screen pose unchanged)
                if o is h3 and w == 0: continue
                r_ = T - x['cp']; D = r_.length; dr = r_ / D; den = dr.dot(x['tn'])
                if abs(den) > 1e-6: tp = (x['tc'] - x['cp']).dot(x['tn']) / den; nd = max(D, tp + dz) if far else min(D, tp - dz); P[o] = x['cp'] + dr * (D + (nd - D) * (w if o is h3 else 1))
            KEYS[(n, sd, f)] = {o.name: T for o, T in P.items()}
by = {}
for (n, sd, f), d in KEYS.items():
    for k, T in d.items(): by.setdefault(f, {})[k] = T
VAL = {}
for f in sorted(by):
    sc.frame_set(f)
    for k, T in by[f].items(): o = O[k]; VAL.setdefault(k, {})[f] = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ T
for k, d in VAL.items():
    o = O[k]; o.animation_data_create(); A = o.animation_data.action
    if not A: A = o.animation_data.action = bpy.data.actions.new(k + 'Action')
    for i in range(3):
        c = A.fcurves.find('location', index=i)
        if c: A.fcurves.remove(c)
        c = A.fcurves.new('location', index=i); c.keyframe_points.add(len(d))
        for kp, f in zip(c.keyframe_points, sorted(d)): kp.co = (f, d[f][i]); kp.interpolation = 'LINEAR'
        c.update()
bpy.ops.wm.save_as_mainfile(filepath=OUT); print('ARMFLOW_OK', len(VAL), 'controls,', len(KEYS), 'arm frames')
