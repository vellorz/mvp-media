"""gripfix.py (track M, owner notes Dec 22 02:31Z: "spoon covers his hand, his hand should visibly grip it"; "his hand is too far from the door, yet the door still opens").
Two jobs, run separately because armpose sits between them:
  --follow  the hand is ON the handle for as long as the door/lid moves. For contacts of kind "pull", contacts with "handle": OBJECT, and a "push" on a prop
            that has its own handle/hasp/knob part. The contact window grows to cover the whole time the prop moves; the hand eases in 8 f before and out 6 f after.
            Run after pushpose, before armpose. TOOFAR = the handle is more than MAXARM head widths from the shoulder: the body has to step there, this script won't stretch the arm
  --front   the mitten is drawn in front of what it holds, so the shaft runs behind the fist. Only the mitten card moves, along its own sight line, and only as far as needed (MAXUP)
            Run after armpose. "behind": true in a contact leaves that one alone
Check (no flag): COVERED = the prop hides more than a third of the mitten; NOGRIP = the mitten is not over the prop at all (> GAP mitten radii away on screen); OFFHANDLE, TOOFAR
  python bpyrun.py -- X.blend gripfix.py CONTACTS.json OUT.json [--follow OUT.blend OUT_CONTACTS.json | --front OUT.blend]     env MAXARM 1.35 MAXUP .3 GAP .8
"""
import bpy, sys, os, re, json, math
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import beancard, numpy as np
a = sys.argv[sys.argv.index('--') + 1:]; CJ, OUTJ = a[:2]; MODE = 'follow' if '--follow' in a else 'front' if '--front' in a else 'check'
MAXARM, MAXUP, GAP = (float(os.environ.get(k, d)) for k, d in (('MAXARM', 1.35), ('MAXUP', .3), ('GAP', .8)))
O = bpy.data.objects; sc = bpy.context.scene; ev = json.load(open(CJ)); L = ev.get('events', ev) if isinstance(ev, dict) else ev
sh = sc.get('shots'); sh = json.loads(sh) if isinstance(sh, str) else {k: list(v) for k, v in dict(sh or {}).items()}
HREG = re.compile(r'handle|hasp|knob|ringpull', re.I); BODY = re.compile(r'_btop|_head|_d_|_hp$'); _PB = {}; faults = []; D = {}
def ease(q): q = max(0., min(1., q)); return q * q * (3 - 2 * q)
def fault(k, e, fs, what): faults.append(dict(kind=k, char=e['char'], hand=e['hand'], prop=e['prop'], frames=[fs[0], fs[-1]], n=len(fs), what=what))
def pbox(o):                      # painted centre and radius of a mitten card, in its own space
    if o.name not in _PB:
        im = beancard.image_of(o); vs = [v.co for v in o.data.vertices]; x0, x1 = min(v.x for v in vs), max(v.x for v in vs); z0, z1 = min(v.z for v in vs), max(v.z for v in vs); b = (0, 1, 0, 1)
        if im is not None:
            ys, xs = np.nonzero(beancard.raw(im)[:, :, 3] > .5)
            if len(xs): w, h = im.size; b = (xs.min() / w, (xs.max() + 1) / w, ys.min() / h, (ys.max() + 1) / h)
        X = [x0 + (x1 - x0) * float(q) for q in b[:2]]; Z = [z0 + (z1 - z0) * float(q) for q in b[2:]]
        _PB[o.name] = Vector((sum(X) / 2, 0, sum(Z) / 2)), min(X[1] - X[0], Z[1] - Z[0]) / 2
    return _PB[o.name]
def hw(c): fc = next((x for x in c.children_recursive if '_d_' in x.name and x.type == 'MESH' and '_SHW' not in x.name), None); return fc.dimensions.x * 810 / 1024 if fc else .43
def mitt(e):
    h3 = O['%s_%s' % (e['char'], e['hand'])]; ms = [m for m in h3.children_recursive if m.type == 'MESH' and '_SHW' not in m.name]; return h3, ms
def shotcam(f, e):
    for s, (x, y) in sh.items():
        if x <= f < y and O.get('cam_' + s): return O['cam_' + s]
    return O.get('cam_' + e['shot']) or sc.camera
def parts(p): return [m for m in [p] + list(p.children_recursive) if m.type == 'MESH' and '_SHW' not in m.name]
def handle(e):
    p = O[e['prop']]; hn = e.get('handle')
    if isinstance(hn, str) and O.get(hn): return O[hn]
    c = [m for m in parts(p) if m != p and HREG.search(m.name)]
    if c and (hn or e.get('kind') in ('pull', 'push')) and max(c[0].dimensions) < .5: return c[0]
    return p if e.get('kind') == 'pull' else None
def mid(o): return o.matrix_world @ (sum((Vector(b) for b in o.bound_box), Vector()) / 8)
J = [e for e in L if e.get('hand') in ('h31', 'h3-1') and e.get('prop') in O and e['char'] in O and not BODY.search(e['prop'])]
def put(o, f, l):
    for i in range(3): D.setdefault((o.name, i), {})[f] = l[i]
# ---- hand on the handle
for e in J:
    H = handle(e)
    if not H: continue
    g, r = e['grab'], e['release']; s0, s1 = sh.get(e['shot'], (g - 20, r + 20)); others = [x for x in J if x is not e and x['char'] == e['char'] and x['hand'] == e['hand']]
    lo = max([s0] + [x['release'] + 6 for x in others if x['release'] <= g]); hi = min([s1 - 1] + [x['grab'] - 6 for x in others if x['grab'] >= r]); P = {}
    for f in range(max(s0, g - 25), min(s1, r + 26)): sc.frame_set(f); P[f] = mid(H)
    # everything the prop does without a break longer than 3 f around the planned window
    mv = [f for f in P if f - 1 in P and (P[f] - P[f - 1]).length > .002]; span = [f for f in mv if g <= f <= r]
    if span:
        x, y = span[0], span[-1]
        for f in reversed([m for m in mv if m < x]):
            if x - f <= 3: x = f
        for f in [m for m in mv if m > y]:
            if f - y <= 3: y = f
        g2, r2 = max(lo, min(g, x - 1)), min(hi, max(r, y))
    else: g2, r2 = g, r
    h3, ms = mitt(e); c = O[e['char']]; W = hw(c); sd = e['hand'][2:]; off, far = [], []; ap = O.get('%s_ap%s' % (e['char'], sd))
    for f in range(g2 - 8, r2 + 7):
        if f not in P: continue
        sc.frame_set(f); w = ease((f - g2 + 8) / 8) if f < g2 else 1 - ease((f - r2) / 6); m = next((x for x in ms if not x.hide_render), ms[0] if ms else None)
        now = m.matrix_world @ pbox(m)[0] if m else h3.matrix_world.translation; d = P[f] - now; cam = shotcam(f, e).matrix_world; R, U = cam.to_3x3().col[0].normalized(), cam.to_3x3().col[1].normalized()
        if g2 <= f <= r2:
            if math.hypot(d.dot(R), d.dot(U)) > .2 * W: off.append((f, d.length / W))
            if ap: q = P[f] - ap.matrix_world.translation; q = math.hypot(q.dot(R), q.dot(U)) / W; q > MAXARM and far.append((f, q))
        if MODE == 'follow':
            t = h3.matrix_world.translation + d; pm = h3.parent.matrix_world @ h3.matrix_parent_inverse if h3.parent else None; l = pm.inverted() @ t if pm else t; put(h3, f, h3.location.lerp(l, w))
    if off and MODE != 'follow': fault('OFFHANDLE', e, [x[0] for x in off], 'hand up to %.1f HW from %s while it moves' % (max(x[1] for x in off), H.name))
    if far: fault('TOOFAR', e, [x[0] for x in far], '%s is up to %.2f HW from the shoulder, the body must step there' % (H.name, max(x[1] for x in far)))
    if MODE == 'follow':
        print('GRIPFIX follow', e['char'], e['hand'], 'on', H.name, 'f%d-%d (planned f%d-%d)' % (g2, r2, g, r)); e['grab'], e['release'] = g2, r2; e['handle'] = H.name; e['kind'] = 'pull'
# ---- mitten in front of what it holds
if MODE != 'follow':
    for e in J:
        h3, ms = mitt(e); PR = [O[e['prop']]] + ([O[e['handle']]] if isinstance(e.get('handle'), str) and e['handle'] in O else []); PR = [m for p in PR for m in parts(p)]; cov, no, up = [], [], {}
        if not ms: continue
        for f in range(e['grab'], e['release'] + 1):
            sc.frame_set(f); m = next((x for x in ms if not x.hide_render), None)
            if not m or O[e['char']].hide_render: continue
            C, rad = pbox(m); M = m.matrix_world; cp = shotcam(f, e).matrix_world.translation; p0 = M @ C; dc = (p0 - cp).length; hidden = 0; n = 0; need = 0.; near = 9.; dg = bpy.context.evaluated_depsgraph_get(); E = [(x.evaluated_get(dg), x.matrix_world.inverted()) for x in PR if not x.hide_render]
            if not E: continue
            for k in (0, .55, .95, 1.4, 1.8):
                for j in range(1 if k == 0 else 10):
                    t = math.tau * j / 10; p = M @ (C + Vector((math.cos(t), 0, math.sin(t))) * rad * k); v = (p - cp).normalized(); dp = (p - cp).length; b = None
                    for x, inv in E:
                        o_ = inv @ cp; d_ = inv.to_3x3() @ v; h = x.ray_cast(o_, d_.normalized())
                        if h[0]: q = (x.matrix_world @ h[1] - cp).length; b = q if b is None else min(b, q)
                    if b is not None: near = min(near, k)
                    if k <= .95:
                        n += 1
                        if b is not None and b < dp: hidden += 1; need = max(need, dp - b)
            if near > GAP: no.append(f)
            if hidden / n > .33: cov.append(f)
            if hidden: up[f] = (min(MAXUP, need + .006), p0, cp, m)
        if cov and not e.get('behind') and MODE == 'check': fault('COVERED', e, cov, 'the prop hides the mitten on %d frames' % len(cov))
        if no and e.get('kind') != 'push': fault('NOGRIP', e, no, 'the mitten is not on the prop on %d of %d frames' % (len(no), e['release'] - e['grab'] + 1))
        big = max((sorted(x.dimensions)[1] for x in PR), default=0) > .5          # a door or a gate leaf: a hand behind it is really behind it, lifting would push it through
        if big and MODE == 'front' and up: print('GRIPFIX left', e['char'], e['hand'], 'behind', e['prop'])
        if MODE == 'front' and up and not big and not e.get('behind'):
            top = max(u[0] for u in up.values())
            for f in range(e['grab'], e['release'] + 1):          # one depth for the whole hold: no flicker
                sc.frame_set(f); cp = shotcam(f, e).matrix_world.translation
                for m in ms:
                    pm = m.parent.matrix_world @ m.matrix_parent_inverse; t = m.matrix_world.translation; put(m, f, pm.inverted() @ (t + (cp - t).normalized() * top))
            print('GRIPFIX front', e['char'], e['hand'], 'over', e['prop'], 'f%d-%d by %.3f' % (e['grab'], e['release'], top))
if MODE != 'check':
    for (nm, i), d in D.items():
        o = O[nm]; ad = o.animation_data or o.animation_data_create(); A = ad.action or bpy.data.actions.new(nm + 'Action'); ad.action = A; fc = A.fcurves.find('location', index=i); st = o.location[i]
        has = fc and len(fc.keyframe_points); ks = sorted(d); keep = {f: (fc.evaluate(f) if has else st) for k in ks for f in (k - 1, k + 1) if f not in d}; fc = fc or A.fcurves.new('location', index=i)
        for f, v in list(keep.items()) + list(d.items()): kp = fc.keyframe_points.insert(f, v, options={'FAST'}); kp.interpolation = 'LINEAR'
        fc.update()
    sc.frame_set(sc.frame_start)
print('GRIPFIX', 'FAIL' if faults else 'OK', len(J), 'hand jobs', len(D) // 3, 'cards keyed')
for x in faults: print('  ', x['kind'], x['char'], x['hand'], 'f%d-%d' % tuple(x['frames']), x['what'])
json.dump(dict(faults=faults), open(OUTJ, 'w'), indent=1)
if MODE == 'follow': json.dump(ev, open(a[a.index('--follow') + 2], 'w'), indent=1)
if MODE != 'check': bpy.ops.wm.save_as_mainfile(filepath=a[a.index('--' + MODE) + 1])
