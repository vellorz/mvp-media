"""armsmooth.py (track M, owner Dec 22 02:31Z: "his arm glitches and morphs for a moment"). Repairs what armjump.py found on arms: BLIP, JUMP, MORPH, BLINK.
Around every fault the arm's own controls (shoulder, elbow, hand) are replaced by one smooth curve from PAD frames before to PAD frames after.
A hand that is on something fixed (push, pull, knock, key in a hole, world contact) is never moved, then only the elbow is smoothed. A prop that hangs on the hand moves with it.
A frame on which the body card turns stays a cut: the curve is not drawn across it.
  python bpyrun.py -- X.blend armsmooth.py ARMJUMP.json CONTACTS.json --fix OUT.blend [--pad 4]
"""
import bpy, sys, re, json, math
from mathutils import Vector
a = sys.argv[sys.argv.index('--') + 1:]; AJ, CJ = a[:2]; OUT = a[a.index('--fix') + 1]; PAD = int(a[a.index('--pad') + 1]) if '--pad' in a else 4
O = bpy.data.objects; sc = bpy.context.scene; ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev; J = json.load(open(AJ)); J = J.get('faults', J) if isinstance(J, dict) else J
TORSO = re.compile(r'_btop(_y([+-]\d+))?$'); W = {}
shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
for x in J:
    m = re.match(r'(.+) arm (-?1)$', x['who'])
    if m and x['kind'] in ('BLIP', 'JUMP', 'MORPH', 'BLINK'): W.setdefault(m.groups(), set()).update(f + d for f in (x['frames'][0], x['frames'][-1]) for d in range(-PAD, PAD))
def fc(o, i): ad = o.animation_data; return ad.action.fcurves.find('location', index=i) if ad and ad.action else None
n = 0
for (c, s), fs in W.items():
    root = O.get(c)
    if not root: continue
    tor = [o for o in root.children_recursive if o.type == 'MESH' and '_SHW' not in o.name and TORSO.search(o.name)]; ds = sorted(fs); runs = []
    for f in ds:
        if runs and f - runs[-1][-1] <= 2: runs[-1] += list(range(runs[-1][-1] + 1, f + 1))
        else: runs.append([f])
    fixed = {f for e in ev if e.get('char') == c and e.get('hand') == 'h3' + s and 'grab' in e and (e.get('kind') != 'hold' or e.get('into') or e.get('world')) for f in range(e['grab'] - 1, e['release'] + 2)}
    # a hand picking up a loose prop is at a fixed place on the first and last frame of the hold
    fixed |= {f for e in ev if e.get('char') == c and e.get('hand') == 'h3' + s and e.get('kind') == 'hold' for f in (e['grab'] - 1, e['grab'], e['release'], e['release'] + 1)}
    for r in runs:
        def view(f): sc.frame_set(f); return next((o.name for o in tor if not o.hide_render), None)
        V = {f: view(f) for f in range(r[0] - 1, r[-1] + 2)}; seg = [[r[0] - 1]]
        for f in range(r[0], r[-1] + 2):
            if V[f] == V[f - 1] and not any(f in v for v in shots.values()): seg[-1].append(f)
            else: seg.append([f])
        for g in seg:
            if len(g) < 4: continue
            for nm in ('ap', 'b3', 'b3b', 'h3'):
                o = O.get('%s_%s%s' % (c, nm, s))
                if not o: continue
                for i in range(3):
                    k = fc(o, i)
                    if not k or not len(k.keyframe_points): continue
                    v = {f: k.evaluate(f) for f in range(g[0] - 1, g[-1] + 2)}; an = [g[0]] + [f for f in g[1:-1] if nm == 'h3' and f in fixed] + [g[-1]]; new = {}
                    for x, y in zip(an, an[1:]):
                        if y - x < 2: continue
                        L = y - x; lim = abs(v[y] - v[x]) * 1.5 + .004; m0 = (v[x] - v[x - 1]) if x == g[0] and V.get(x - 1) == V[x] else 0.; m1 = (v[y + 1] - v[y]) if y == g[-1] and V.get(y + 1) == V[y] else 0.
                        m0, m1 = (max(-lim, min(lim, q * L)) for q in (m0, m1))
                        for f in range(x + 1, y): t = (f - x) / L; new[f] = (2*t**3 - 3*t*t + 1) * v[x] + (t**3 - 2*t*t + t) * m0 + (3*t*t - 2*t**3) * v[y] + (t**3 - t*t) * m1
                    for f, q in new.items(): p = k.keyframe_points.insert(f, q, options={'FAST'}); p.interpolation = 'LINEAR'
                    k.update()
            # the arm keeps its length: when hand and shoulder come close the elbow goes out instead of the arm shrinking
            C = {nm: O.get('%s_%s%s' % (c, nm, s)) for nm in ('ap', 'b3', 'b3b', 'h3')}
            if all(C.values()):
                K = {(nm, i): fc(o, i) for nm, o in C.items() for i in (0, 2)}; ev_ = lambda nm, f: Vector((K[nm, 0].evaluate(f) if K[nm, 0] else C[nm].location[0], K[nm, 2].evaluate(f) if K[nm, 2] else C[nm].location[2])); st = {}
                for f in g:
                    A, B, B2, H = (ev_(q, f) for q in ('ap', 'b3', 'b3b', 'h3')); d = H - A; st[f] = (A, B, B2, H, (B - A).length + (B2 - B).length + (H - B2).length, (d.x * (B - A).y - d.y * (B - A).x) + (d.x * (B2 - A).y - d.y * (B2 - A).x))
                L0, L1 = st[g[0]][4], st[g[-1]][4]; sg = 1 if (st[g[0]][5] if abs(st[g[0]][5]) > abs(st[g[-1]][5]) else st[g[-1]][5]) > 0 else -1
                for f in g[1:-1]:
                    A, B, B2, H, L, _ = st[f]; t = (f - g[0]) / (g[-1] - g[0]); want = L0 + (L1 - L0) * t; d = (H - A).length
                    if d < 1e-4 or L >= want * .97: continue
                    nrm = Vector((-(H - A).y, (H - A).x)) / d * sg; b = math.sqrt(max(0., ((want - d / 3) / 2) ** 2 - (d / 3) ** 2)); w = min(1., (f - g[0]) / 2, (g[-1] - f) / 2)
                    for nm, k_, old in (('b3', 1 / 3, B), ('b3b', 2 / 3, B2)):
                        q = old.lerp(A.lerp(H, k_) + nrm * b, w)
                        for i, v_ in ((0, q.x), (2, q.y)):
                            if K[nm, i]: K[nm, i].keyframe_points.insert(f, v_, options={'FAST'}).interpolation = 'LINEAR'; K[nm, i].update()
            n += 1
print('ARMSMOOTH', 'done' if n else 'NOTHING', n, 'stretches on', len(W), 'arms'); sc.frame_set(sc.frame_start)
if n: bpy.ops.wm.save_as_mainfile(filepath=OUT)
