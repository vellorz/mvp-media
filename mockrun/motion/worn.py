"""worn.py (track M, owner style notes Dec 22 02:41Z, HIGH PRIORITY: "hats, props and anything else a character is wearing should react to their
movement"; "his body and head bob up and down"). Runs LAST, after limbfix, on one finished blend. Three things, all driven by the motion that is already there:
  HEAD  a spring between body and head: the head lags the body by about HLAG frames, dips on landings, nods with speed changes
  HAT   lifted off the face cards into its own layer (hatlayers/<kind>/<view>_mask.png, _cut.png = mask grown 4 px, _under.png, kind = the head card's file name). It has
        weight: it flies when the head stops or drops under it, falls back, bounces once, lands a little crooked, leans against speed changes
  POP   --pop CHAR:FRAME:SIZE,... a planned jolt (slam, "are you insane?"): small dip, body up SIZE head widths by FRAME, settle. A hat leaves the head from about SIZE .35 (.5 = as high as it goes). Feet stay, the figure stretches
  --hats CHAR:KIND,... only if the card's file name does not match a hatlayers folder
  python bpyrun.py -- X.blend worn.py OUT.json [--contacts C.json] [--fix OUT.blend] [--pop ...] [--hats ...]
Check: STIFFHEAD = head glued to a body that moves; HATSTILL = the hat never leaves its seat although the head jerks more than gravity; HATOFF = hat > MAXLIFT off
Settings: env HLAG 2 HDAMP .4 HMAX .035 NOD 4 GRAV .06 KICK 1.6 (a short dip needs more: 1.98 gave Rick's lift for .1 m in 3 frames) HATTILT 11 MAXLIFT .3 BOUNCE .07
Rick, newest video f839-873 (one hop, read frame by frame): head sinks .22 HW in 10 f, shoots up .55 in 10 f, the hat stays on until the head STOPS, tops out .13 up and
11 deg back 2-3 f later, lands 3 f after that and stays about 6 deg crooked. One hop, no bounce. On walks hat and head move together, so walk frames give no hops
"""
import bpy, sys, os, re, json, math
from mathutils import Vector, Matrix
D_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D_); import beancard, linklike
a = sys.argv[sys.argv.index('--') + 1:]; OUTJ = a[0]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
FIX, E = arg('--fix'), os.environ.get; HLAG, HDAMP, HMAX, NOD, GRAV, KICK, HATTILT, MAXLIFT, BOUNCE = (float(E(k, d)) for k, d in (('HLAG', 2), ('HDAMP', .4), ('HMAX', .035), ('NOD', 4), ('GRAV', .06), ('KICK', 1.6), ('HATTILT', 11), ('MAXLIFT', .3), ('BOUNCE', .07)))
O = bpy.data.objects; sc = bpy.context.scene; F0, F1 = sc.frame_start, sc.frame_end; FR = range(F0, F1 + 1)
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else {k: list(v) for k, v in dict(shots or {}).items()}
CUTS = {x for v in shots.values() for x in v}; ev = json.load(open(arg('--contacts'))) if '--contacts' in a else []; ev = ev.get('events', ev) if isinstance(ev, dict) else ev
pops = {}; hatk = dict(x.split(':') for x in arg('--hats', '').split(',') if x)
for x in arg('--pop', '').split(','):
    if x: c, f, s = x.split(':'); pops.setdefault(c, []).append((int(f), float(s)))
def fcs(o, path, n):
    ad = o.animation_data or o.animation_data_create(); A = ad.action or bpy.data.actions.new(o.name + 'Action'); ad.action = A; out = []
    for i in n: out.append(A.fcurves.find(path, index=i) or A.fcurves.new(path, index=i))
    return out
def chain(o): return [o.parent] + chain(o.parent) if o.parent else []
def write(o, path, i, d, add=True):
    st = o.path_resolve(path)[i]; ad = o.animation_data; fc = ad.action.fcurves.find(path, index=i) if ad and ad.action else None
    has = fc and len(fc.keyframe_points); base = {f: (fc.evaluate(f) if has else st) if add else 0. for f in d}; fc = fcs(o, path, [i])[0]
    for f, v in d.items(): k = fc.keyframe_points.insert(f, base[f] + v, options={'FAST'}); k.interpolation = 'LINEAR'
    fc.update()
def popcurve(f, f0, s):                       # sink 8 f, shoot up 8 f, settle; SIZE = height over the normal stance
    K = [(-16, 0), (-8, -.65), (0, 1), (6, -.12), (11, 0)]; x = f - f0
    for (x0, y0), (x1, y1) in zip(K, K[1:]):
        if x0 <= x <= x1: q = (x - x0) / (x1 - x0); return s * (y0 + (y1 - y0) * q * q * (3 - 2 * q))
    return 0.
def shown(o):                                 # on in at least one frame (an old hidden card must not decide which hat it is)
    ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
    return any(fc.evaluate(f) < .5 for f in FR) if fc and len(fc.keyframe_points) else not o.hide_render
SEEN = {x.name for x in O if x.type == 'MESH' and '_d_' in x.name and shown(x)}
chars = [o for o in O if O.get(o.name + '_hp') and O.get(o.name + '_lean') and O.get(o.name + '_whole')]; T = {}; faults = []; rep = {}
meta = {}
for c in chars:
    face = [x for x in c.children_recursive if '_d_' in x.name and x.type == 'MESH' and '_SHW' not in x.name]
    face = [x for x in face if x.name in SEEN] or face
    if face: meta[c.name] = dict(faces=face, HW=face[0].dimensions.x * 810 / 1024, hp=O[c.name + '_hp'])
chars = [c for c in chars if c.name in meta]
if FIX and pops:                              # the pop goes in first, so head and hat react to it
    for c in chars:
        if c.name not in pops: continue
        W = O[c.name + '_whole']; HWz = meta[c.name]['HW']; sc.frame_set(pops[c.name][0][0]); tall = (meta[c.name]['hp'].matrix_world.translation - c.matrix_world.translation).length or 1
        d = {}
        for f0, s in pops[c.name]:
            for f in range(f0 - 17, f0 + 13): d[f] = d.get(f, 1.) + popcurve(f, f0, s) * HWz / tall
        ad = W.animation_data; fc = ad.action.fcurves.find('scale', index=2) if ad and ad.action else None; has = fc and len(fc.keyframe_points); b = {f: fc.evaluate(f) if has else W.scale[2] for f in d}
        hold = {}
        for e in ev:                          # a hand on something fixed stays there
            if e.get('char') == c.name and e.get('hand') in ('h31', 'h3-1') and 'grab' in e and (e.get('kind') != 'hold' or e.get('into') or e.get('world')):
                for f in d:
                    if e['grab'] <= f <= e['release']: hold.setdefault('%s_%s' % (c.name, e['hand']), []).append(f)
        was = {}
        for h, fs in hold.items():
            for f in fs: sc.frame_set(f); was[h, f] = O[h].matrix_world.translation.copy()
        legs = [o for o in O if o.type == 'CURVE' and re.match(re.escape(c.name) + r'_\w*leg[+-]1(\.\d+)?$', o.name) and W not in chain(o) and o.data.splines and len(o.data.splines[0].points)]; hip = {}
        for f in d if legs else ():           # tube legs are keyed in the world: their top goes along with the hips, the foot stays
            sc.frame_set(f); hip[f] = {o.name: [(o.matrix_world @ q.co.xyz).z for q in o.data.splines[0].points] for o in legs if not o.hide_render}
        write(W, 'scale', 2, {f: b[f] * v for f, v in d.items()}, add=False)
        for o in legs:
            for i in range(len(o.data.splines[0].points)):
                z = {}
                for f in hip:
                    if o.name not in hip[f]: continue
                    q = hip[f][o.name]; g = c.matrix_world.translation.z; lo, hi = min(q), max(q); k = (q[i] - lo) / ((hi - lo) or 1); z[f] = (hi - lo) * (d[f] - 1) * k / o.matrix_world.to_scale().z
                if z: write(o.data, 'splines[0].points[%d].co' % i, 2, z)
        new = {}
        for (h, f), p in was.items(): sc.frame_set(f); o = O[h]; new[h, f] = (o.parent.matrix_world @ o.matrix_parent_inverse).inverted() @ p
        for h, fs in hold.items():
            for i in range(3): write(O[h], 'location', i, {f: new[h, f][i] for f in fs}, add=False)
for f in FR:
    sc.frame_set(f)
    for c in chars:
        if c.hide_render or all(x.hide_render for x in meta[c.name]['faces']): continue
        cam = sc.camera.matrix_world.to_3x3() if sc.camera else Matrix.Identity(3); hp = meta[c.name]['hp']; M = hp.matrix_world; W = meta[c.name]['HW']; p = M.translation / W; X = M.to_3x3().col[0].normalized()
        T.setdefault(c.name, {})[f] = (p.z, p.dot(X) if True else 0, p.copy(), X.copy(), math.atan2(M.to_3x3().col[2].dot(X) if False else O[c.name + '_lean'].matrix_world.to_3x3().col[2].normalized().dot(X), 1))
def runs(fs, P):
    out = []
    for f in sorted(fs):
        if out and out[-1][-1] == f - 1 and f not in CUTS and (P[f][2] - P[f - 1][2]).length < .35: out[-1].append(f)
        else: out.append([f])
    return [r for r in out if len(r) > 5]
def vis(objs):
    out = {}
    for f in FR: out[f] = False
    for o in objs:
        ad = o.animation_data; fc = ad.action.fcurves.find('hide_render') if ad and ad.action else None
        for f in FR: out[f] = out[f] or ((fc.evaluate(f) < .5) if fc else not o.hide_render)
    return out
w0 = 2 * math.pi / (HLAG * 3.6); SUB = 6
def footbeat(n, W):                           # {f: quick head bounce} on walk frames: low when the feet are widest apart, then every ~3.2 f (Rick newest video f553-590, .07 top to bottom)
    out = {}
    for o in [o for o in O if o.type == 'CURVE' and re.match(re.escape(n) + r'_wleg\+1(\.\d+)?$', o.name)]:
        p = O.get(o.name.replace('_wleg+1', '_wleg-1')); on = vis([o]); fs = [f for f in FR if on[f]]
        if not p or len(fs) < 8: continue
        d = []
        for f in fs: sc.frame_set(f); d.append((o.matrix_world @ o.data.splines[0].points[-1].co.xyz - p.matrix_world @ p.data.splines[0].points[-1].co.xyz).length / W)
        moving = [i for i in range(1, len(fs)) if abs(d[i] - d[i - 1]) > .03]; mx = []
        for i in range(2, len(fs) - 2):
            if d[i] == max(d[max(0, i - 4):i + 5]) and d[i] > .5 and (not mx or i - mx[-1] > 5): mx.append(i)
        for i, j in zip(mx, mx[1:]):
            if j - i > 22: continue
            k = max(1, round((j - i) / 3.2))
            for q in range(i, j + (j == mx[-1])): out[fs[q]] = -BOUNCE / 2 * math.cos(2 * math.pi * k * (q - i) / (j - i))
    return out
for c in chars:
    P = T.get(c.name)
    if not P: continue
    n = c.name; m = meta[n]; hz, hx, ht = {}, {}, {}; R = runs(P, P); jerk = 0
    for r in R:
        z = [P[f][0] for f in r]; X0 = [P[f][3] for f in r]; vx = [0.] + [(P[r[i]][2] - P[r[i - 1]][2]).dot(X0[i]) for i in range(1, len(r))]; vx[0] = vx[1]; vz = [0.] + [z[i] - z[i - 1] for i in range(1, len(r))]; vz[0] = vz[1]
        az = [0.] + [vz[i] - vz[i - 1] for i in range(1, len(r))]; ax = [0.] + [vx[i] - vx[i - 1] for i in range(1, len(r))]; jerk = max([jerk] + [abs(q) for q in az])
        # a one-frame step of the body is a rig snap, not a motion: soften it
        az = [max(-.09, min(.09, q)) for q in az]; ax = [max(-.09, min(.09, q)) for q in ax]
        s = [0., 0.]; sx = [0., 0.]
        for i, f in enumerate(r):
            for _ in range(SUB):
                h = 1 / SUB
                for q, ac in ((s, az[i]), (sx, ax[i])): q[1] += (-ac - 2 * HDAMP * w0 * q[1] - w0 * w0 * q[0]) * h; q[0] += q[1] * h
            tz, tx = HMAX * math.tanh(s[0] / HMAX), HMAX * math.tanh(sx[0] / HMAX); e = min(1., (r[-1] - f) / 3) if r[-1] != F1 else 1.
            hz[f], hx[f] = tz * e, tx * e * .6; ht[f] = math.radians(NOD) * math.tanh(sx[0] / HMAX) * e
    b = footbeat(n, m['HW']); n_b = len(b)
    for f, v in b.items():
        if f in hz: hz[f] = v
    m.update(runs=R, hz=hz, hx=hx, ht=ht); rep[n] = dict(head=[round(min(hz.values(), default=0), 3), round(max(hz.values(), default=0), 3)], jerk=round(jerk, 3), bounce_frames=n_b)
# ---- hats
def view_of(name): q = re.search(r'~(\w+)$', name); return q.group(1) if q else ('B' if re.search(r'_d_back', name) else 'F')
def kind_of(o):
    im = beancard.image_of(o); b = os.path.basename(im.filepath or im.name) if im else ''; return re.split(r'_h_', b)[0]
def pick(k, faces):                          # a kit can have two caps (C's army cap, J1's kepi): take the mask that leaves the least hat colour behind
    import glob, numpy as np
    c = [d for d in [os.path.join(D_, 'hatlayers', k)] + sorted(glob.glob(os.path.join(D_, 'hatlayers', k + '_*'))) if os.path.isdir(d)]
    if len(c) < 2: return c[0] if c else os.path.join(D_, 'hatlayers', k)
    f = next((x for x in faces if view_of(x.name) == 'F'), faces[0]); A = beancard.raw(beancard.image_of(f)); top = np.zeros(A.shape[:2], bool); top[int(A.shape[0] * .62):] = True; sat = (A[:, :, :3].max(2) - A[:, :, :3].min(2) > .3) & (A[:, :, 3] > .5) & top; best = []
    for d in c:
        M = beancard.raw(bpy.data.images.load(os.path.join(d, view_of(f.name) + '_mask.png'), check_existing=True))[:, :, 0] > .5
        best.append(((sat & ~M).sum() if M.shape == sat.shape else 1e9, d))
    return min(best)[1]
def mask_node(mat, img, invert):
    nt = mat.node_tree; tx = next(x for x in nt.nodes if x.type == 'TEX_IMAGE'); alpha = tx.outputs['Alpha']; L = list(alpha.links); t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; t.extension = 'EXTEND'
    if tx.inputs['Vector'].links: nt.links.new(tx.inputs['Vector'].links[0].from_socket, t.inputs['Vector'])
    m = nt.nodes.new('ShaderNodeMath'); m.operation = 'MULTIPLY'; nt.links.new(alpha, m.inputs[0]); src = t.outputs['Color']
    if invert: s = nt.nodes.new('ShaderNodeMath'); s.operation = 'SUBTRACT'; s.inputs[0].default_value = 1; nt.links.new(src, s.inputs[1]); src = s.outputs[0]
    nt.links.new(src, m.inputs[1])
    for l in L: nt.links.new(m.outputs[0], l.to_socket)
def hidekeys(o, on):
    fc = fcs2(o); last = None
    for f in FR:
        if on[f] != last: k = fc.keyframe_points.insert(f, 0. if on[f] else 1., options={'FAST'}); k.interpolation = 'CONSTANT'; last = on[f]
    fc.update()
def fcs2(o):
    ad = o.animation_data or o.animation_data_create(); A = bpy.data.actions.new(o.name + 'Action'); ad.action = A; return A.fcurves.new('hide_render')
nh = 0
for c in chars:
    if c.name not in T: continue
    n, m = c.name, meta[c.name]; W = m['HW']; k0 = hatk.get(n) or kind_of(m['faces'][0]); dr = pick(k0, m['faces']) if n not in hatk else os.path.join(D_, 'hatlayers', k0); k0 = os.path.basename(dr)
    if not os.path.isdir(dr): rep[n]['hat'] = None; continue
    # the hat is a body of its own: height over its seat y, tilt t
    legs = [o for o in O if o.type == 'CURVE' and re.match(re.escape(n) + r'_wleg[+-]1(\.\d+)?$', o.name)]; walk = vis(legs) if legs else {f: False for f in FR}
    onf = {x.name: [f for f, v in vis([x]).items() if v] for x in m['faces']}; P = T[n]; Y, TI = {}, {}; rest = 0.; side = 1; ups = 0
    for r in m['runs']:
        z = [P[f][0] + m['hz'][f] for f in r]; x_ = [0.] + [(P[r[i]][2] - P[r[i - 1]][2]).dot(P[r[i]][3]) for i in range(1, len(r))]; x_[0] = x_[1]; vz = [0.] + [z[i] - z[i - 1] for i in range(1, len(r))]; vz[0] = vz[1]
        fv = {f: (1 if view_of(x.name)[1:] == 'R' else -1 if view_of(x.name)[1:] == 'L' else 0) for x in m['faces'] for f in onf[x.name] if f in P}
        fly = lambda f: not walk[f] or any(f0 - 3 <= f <= f0 + 9 for f0, _ in pops.get(n, []))
        y, vy = 0., 0.; t, vt = 0., 0.; wt = 2 * math.pi / 8; top = 0.
        for i, f in enumerate(r):
            ah = max(-.12, min(.12, vz[i] - vz[i - 1])) if i else 0.; ah = ah * (KICK if ah < 0 else 1) if fly(f) else 0.; ax = max(-.09, min(.09, x_[i] - x_[i - 1])) if i else 0.
            for _ in range(SUB):
                h = 1 / SUB; vy += (-GRAV - ah) * h; y += vy * h
                if y <= 0:
                    if top > .03: ups += 1; rest = -(fv.get(f, 0) or side) * min(6., 60 * top)
                    y = vy = top = 0.
                top = max(top, y); back = -(fv.get(f, 0) or side) * 1.; goal = back * HATTILT * min(1., y / .1) if y > 0 else rest; vt += (-ax * 20 - 2 * .7 * wt * vt - wt * wt * (t - goal)) * h; t += vt * h
            Y[f] = MAXLIFT * math.tanh(y / MAXLIFT); TI[f] = max(-HATTILT, min(HATTILT, t))
        rest = 0.
    mx = max(Y.values(), default=0); rep[n].update(hat=k0, lift=round(mx, 3), at=max(Y, key=Y.get) if Y else None, landings=ups, tilt=round(max((abs(q) for q in TI.values()), default=0), 1))
    if not FIX: continue
    hp = m['hp']; f0 = m['faces'][0]; vs = [v.co for v in f0.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs); views = {}
    for o in m['faces']: views.setdefault(view_of(o.name), []).append(o)
    mk = beancard.raw(bpy.data.images.load(os.path.join(dr, 'F_mask.png'), check_existing=True))[:, :, 0] > .5; import numpy as np
    ys, xs = np.nonzero(mk); hgt, wid = mk.shape; row = np.percentile(ys, 12); seat = Vector((x0 + (x1 - x0) * float(xs.mean()) / wid, 0, z0 + (z1 - z0) * float(row) / hgt))
    em = O.new(n + '_hat', None); linklike.link_like(em, hp); em.parent = hp; BM = f0.matrix_parent_inverse @ f0.matrix_basis; em.location = BM @ seat; em.rotation_mode = 'XYZ'; em.hide_render = False
    for v, objs in views.items():
        mp = os.path.join(dr, v + '_mask.png')
        if not os.path.exists(mp): print('   no hat mask for', n, v); continue
        mimg = bpy.data.images.load(mp, check_existing=True); mimg.colorspace_settings.name = 'Non-Color'; mimg.pack(); cimg = bpy.data.images.load(os.path.join(dr, v + '_cut.png'), check_existing=True); cimg.colorspace_settings.name = 'Non-Color'; cimg.pack(); uimg = bpy.data.images.load(os.path.join(dr, v + '_under.png'), check_existing=True); uimg.pack(); on = vis(objs); src = objs[0]
        for kind, dy in (('hat', -.012), ('under', .004)):
            o = src.copy(); o.name = '%s_%s_%s' % (n, kind, v); o.animation_data_clear(); linklike.link_like(o, src); sl = next(i for i, s in enumerate(src.material_slots) if s.material); mat = src.material_slots[sl].material.copy(); mat.name = o.name; o.material_slots[sl].link = 'OBJECT'; o.material_slots[sl].material = mat
            if kind == 'hat': mask_node(mat, mimg, False); o.parent = em; o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = Matrix.Translation(-em.location + Vector((0, dy * W / .43, 0))) @ BM; hidekeys(o, on)
            else:
                next(x for x in mat.node_tree.nodes if x.type == 'TEX_IMAGE').image = uimg; o.location.y += dy; hidekeys(o, on)
        done = set()
        for o in objs:
            for s in o.material_slots:
                if s.material and s.material.name not in done and '_hat_' not in s.material.name:
                    if s.material.users > 1: s.link = 'OBJECT' if s.link == 'OBJECT' else s.link
                    if not s.material.get('hatcut'): mask_node(s.material, cimg, True); s.material['hatcut'] = 1
                    done.add(s.material.name)
    write(em, 'location', 2, {f: Y[f] * W for f in Y}); write(em, 'rotation_euler', 1, {f: math.radians(TI[f]) for f in TI}); nh += 1
if FIX:
    for c in chars:
        if c.name not in T: continue
        m = meta[c.name]; hp = m['hp']
        if not m['hz']: continue
        write(hp, 'location', 2, {f: v * m['HW'] for f, v in m['hz'].items()}); write(hp, 'location', 0, {f: v * m['HW'] for f, v in m['hx'].items()}); write(hp, 'rotation_euler', 1, m['ht'])
    sc['worn'] = 1; sc.frame_set(F0)
for n, r in rep.items(): print('   ', n, json.dumps(r))
print('WORN', 'done' if FIX else 'read', len(rep), 'people', nh, 'hats lifted off'); json.dump(rep, open(OUTJ, 'w'), indent=1)
if FIX: bpy.ops.wm.save_as_mainfile(filepath=FIX)
