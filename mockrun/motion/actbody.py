"""actbody.py (track M, owner Dec 22 02:31Z, point 3): "Even small actions should involve the whole body: a turn, a step, a weight shift."
On a finished blend, per character:
  ACTION  a fast hand move (> .35 head widths relative to the body inside 10 f) or a contact. The torso goes first: PREP degrees the other way
          4 f before the hand starts, then ACT degrees toward the target with a small dip and rise of the hips, one overshoot, held while the hand
          works, let go over 10 f. The head follows 2 f later and stays more level than the body.
  FROZEN  no part of the body leaves a box of STILL (.1) head widths for more than FRMAX frames. Filled with a slow weight shift, own rhythm and size per character.
Feet are not moved (no steps, no turns: those are new poses for the builder). Hands with a contact stay exactly on the prop: they are re-keyed.
Belly laughs and walks are left alone. Sizes are by eye. Prep 4 f and action 6 f lie inside Rick's 5-12 f gesture (Q21).
  python bpyrun.py -- X.blend actbody.py CONTACTS.json OUT.json [--fix OUT.blend] [--shots S20] [--act CHAR:SIDE:F0-F1-F2:DEG,...]   env PREP 3 ACT 8 FRMAX 24      BEFORE pushpose and armpose; run it ONCE
"""
import bpy, sys, os, re, json, math, random, zlib
from mathutils import Vector, Matrix
a = sys.argv[sys.argv.index('--') + 1:]; CJ, OUTJ = a[:2]
def arg(k, d=None): return a[a.index(k) + 1] if k in a else d
FIX = arg('--fix'); ONLY = set(filter(None, (arg('--shots', '') or '').split(','))); E = os.environ.get; PREP, ACT, FRMAX = float(E('PREP', 3)), float(E('ACT', 8)), int(E('FRMAX', 24)); STILL = float(E('STILL', .1))
O = bpy.data.objects; sc = bpy.context.scene; shots = sc.get('shots'); shots = json.loads(shots) if isinstance(shots, str) else dict(shots or {})
ev = json.load(open(CJ)); ev = ev.get('events', ev) if isinstance(ev, dict) else ev
if FIX and sc.get('actbody'): print('ACTBODY already done on this blend, nothing changed'); sys.exit(0)
GIVEN = []                  # planned big actions: --act S23_baker:1:1690-1698-1720:14  (hand side, hand starts - arrives - lets go, degrees)
for g in filter(None, (arg('--act', '') or '').split(',')): q = g.split(':'); GIVEN.append((q[0], q[1], *map(int, q[2].split('-')), float(q[3]) if len(q) > 3 else 12.))
def ease(q): q = max(0., min(1., q)); return q * q * (3 - 2 * q)
def act(f, h0, h1, rel):
    """lean factor over time: hand starts h0, arrives h1, is done at rel (1 = ACT degrees toward the target)"""
    s = h0 - 3; p = PREP / max(ACT, .01)
    if f < s - 4 or f > rel + 10: return 0.
    if f < s: return -p * ease((f - s + 4) / 4)
    if f <= h1: return -p + (1.18 + p) * ease((f - s) / max(3, h1 - s))
    v = 1 + .18 * math.exp(-(f - h1) / 3) * math.cos((f - h1) * .9)
    return v * (1 - ease((f - rel) / 10)) if f > rel else v
faults, rows, plan = [], {}, {}
for S, (f0, f1) in sorted(shots.items()):
    if ONLY and S not in ONLY: continue
    cs = [o for o in O if o.type == 'EMPTY' and o.name.split('_')[0] == S and not o.name.endswith('_SHW') and O.get(o.name + '_whole') and O.get(o.name + '_lean') and O.get(o.name + '_h31')]
    T = {c.name: {} for c in cs}; HWs = {}
    for c in cs:
        fc = next((x for x in c.children_recursive if '_d_' in x.name and x.type == 'MESH'), None); HWs[c.name] = fc.dimensions.x * 810 / 1024 if fc else .43
    wl = {c.name: [o for o in O if o.name.startswith(c.name + '_wleg') and o.type == 'CURVE'] for c in cs}
    for f in range(f0, f1 + 1):
        sc.frame_set(f); m = (O.get('cam_' + S) or sc.camera).matrix_world.to_3x3(); R, U, Z = (m.col[i].normalized() for i in range(3))
        for c in cs:
            if c.hide_render: continue
            L = O[c.name + '_lean'].matrix_world.copy(); hp = O.get(c.name + '_hp')
            T[c.name][f] = dict(L=L, R=R, Z=Z, h={s: O['%s_h3%s' % (c.name, s)].matrix_world.translation.copy() for s in ('1', '-1')}, hd=(hp.matrix_world.translation.copy() if hp else L.translation.copy()), hr=hp.matrix_world.to_euler().y if hp else 0, g=O[c.name + '_whole'].matrix_world.translation.copy(), w=any(not o.hide_render for o in wl[c.name]))
    for c in cs:
        n = c.name; D = T[n]; F = sorted(D); HW = HWs[n]
        if len(F) < 12: continue
        for f in F:                                  # walk legs under someone who stands still are not a walk (queue people stand on the walk card)
            if D[f]['w']:
                q = [D[k]['g'] for k in range(f - 6, f + 7) if k in D]; D[f]['w'] = max(math.hypot(u.x - v.x, u.y - v.y) for u in (q[0], q[-1]) for v in q) > .06 * HW
        acts = []; body = [f for f in F if not D[f]['w']]
        laugh = [(e['f0'], e['f1']) for e in ev if e.get('kind') == 'bellylaugh' and e.get('char') == n] + [tuple(x[1:]) for x in json.loads(sc.get('reactions', '[]')) if x[0] == n]
        for s in ('1', '-1'):
            loc = {f: D[f]['L'].inverted() @ D[f]['h'][s] for f in F}; sz = D[F[0]]['L'].to_scale().x; f = F[0]
            while f < F[-1] - 3:
                g = next((g for g in range(f + 3, min(f + 11, F[-1])) if g in loc and f in loc and (loc[g] - loc[f]).length * sz > .35 * HW), None)
                if g is None: f += 1; continue
                while g + 1 in loc and g - f < 14 and (loc[g + 1] - loc[g]).length * sz > .02 * HW: g += 1
                c_ = next((e for e in ev if e.get('char') == n and e.get('hand') == 'h3' + s and 'grab' in e and e['grab'] - 8 <= g <= e['grab'] + 8), None)
                acts.append([f, g, c_['release'] if c_ else g + 9, s]); f = g + 6
        acts.sort(); keep = []; given = [x for x in GIVEN if x[0] == n]
        for x in acts:                               # one body: near actions melt into one
            if keep and x[0] - keep[-1][2] < 12: keep[-1][2] = max(keep[-1][2], x[2]); continue
            keep.append(x)
        keep = [x for x in keep if not any(p - 12 <= x[0] <= q + 12 for p, q in laugh) and not any(D[f]['w'] for f in range(x[0] - 6, min(x[2] + 8, F[-1])) if f in D)]
        stiff = []
        for x in keep:
            w = [f for f in range(x[0] - 7, x[1] + 6) if f in D]; r = [math.degrees(math.atan2(D[f]['L'].to_3x3().col[2].dot(D[f]['R']), D[f]['L'].to_3x3().col[2].z)) for f in w]
            if w and max(r) - min(r) < 8 and not any(g[2] - 10 <= x[0] <= g[4] + 10 for g in given): stiff.append(x)
        stiff += [[g[2], g[3], g[4], g[1], g[5]] for g in given]
        fz, run = [], []
        P = {f: [D[f]['L'].translation, D[f]['hd'], D[f]['h']['1'], D[f]['h']['-1'], Vector((D[f]['hr'] * HW, 0, 0))] for f in F}; i = 0
        while i < len(F):                            # same meaning as movecheck.py: no point leaves a box of STILL head widths
            lo = [v.copy() for v in P[F[i]]]; hi = [v.copy() for v in lo]; j = i
            while j + 1 < len(F) and F[j + 1] == F[j] + 1:
                q = P[F[j + 1]]; lo2 = [Vector(map(min, u, v)) for u, v in zip(lo, q)]; hi2 = [Vector(map(max, u, v)) for u, v in zip(hi, q)]
                if max((u - v).length for u, v in zip(hi2, lo2)) > STILL * HW: break
                lo, hi, j = lo2, hi2, j + 1
            if j - i + 1 > FRMAX:
                if fz and F[i] - fz[-1][1] < 4: fz[-1] = (fz[-1][0], F[j])
                else: fz.append((F[i], F[j]))
                i = j + 1
            else: i += 1
        rows[n] = dict(actions=len(keep), arm_only=[x[:3] for x in stiff], frozen=fz)
        for x in stiff: faults.append((n, 'ARMONLY', 'only the arm moves f%d-%d' % (x[0], x[1])))
        for x in fz: faults.append((n, 'FROZEN', 'f%d-%d' % x))
        plan[n] = (F, D, HW, stiff, fz)
print('ACTBODY', 'FAIL' if faults else 'OK', len(rows), 'characters')
for x in faults: print('  ', *x)
json.dump(rows, open(OUTJ, 'w'), indent=1)
if FIX:
    def keys(o, path, i, d):
        ad = o.animation_data or o.animation_data_create()
        if not ad.action: ad.action = bpy.data.actions.new(o.name + 'Action')
        fc = ad.action.fcurves.find(path, index=i); st = getattr(o, path)[i]; ed = {f: fc.evaluate(f) if fc and len(fc.keyframe_points) else st for f in (min(d) - 1, max(d) + 1)}; fc = fc or ad.action.fcurves.new(path, index=i)
        for f, v in {**ed, **d}.items(): k = fc.keyframe_points.insert(f, v, options={'FAST'}); k.interpolation = 'LINEAR'
        fc.update()
    for n, (F, D, HW, stiff, fz) in plan.items():
        rr = random.Random(zlib.crc32(n.encode())); deg, hip, dip, hd = {}, {}, {}, {}
        for x in stiff:
            t = min(x[1], F[-1]); side = 1 if (D[t]['h'][x[3]] - D[t]['L'].translation).dot(D[t]['R']) > 0 else -1; amp = x[4] if len(x) > 4 else ACT * rr.uniform(.85, 1.15)
            for f in range(x[0] - 7, x[2] + 13):
                if f not in D: continue
                k = act(f, *x[:3]); deg[f] = deg.get(f, 0) + side * amp * k; hip[f] = hip.get(f, 0) + side * .05 * HW * k; dip[f] = dip.get(f, 0) - .035 * HW * max(0, 1 - abs(f - x[0] + 1) / 4); hd[f] = hd.get(f, 0) - side * amp * .55 * act(f - 2, *x[:3])
        per, am, ph = rr.uniform(38, 58), rr.uniform(2.6, 3.6), rr.uniform(0, 6.28)
        for p, q in fz:
            for f in range(max(F[0], p - 6), min(F[-1], q + 6) + 1):
                k = ease((f - p + 6) / 10) * ease((q + 6 - f) / 10); w = math.sin(ph + 6.283 * f / per); deg[f] = deg.get(f, 0) + am * w * k; hip[f] = hip.get(f, 0) + .03 * HW * w * k; hd[f] = hd.get(f, 0) + 1.6 * am * math.sin(ph + 1 + 6.283 * f / per / 1.6) * k
        fr = sorted(f for f in deg if not D[f]['w'])
        if not fr: continue
        lean, hp = O[n + '_lean'], O.get(n + '_hp'); LR, LL, HR, HL = {}, {}, {}, {}
        for f in fr:
            sc.frame_set(f); d = D[f]; M = lean.matrix_world.copy(); R_ = Matrix.Rotation(-math.radians(deg[f]), 3, d['Z']); pos = M.translation + d['R'] * hip[f] + Vector((0, 0, dip.get(f, 0)))
            hold = [s for s in ('1', '-1') if any(e.get('char') == n and e.get('hand') == 'h3' + s and 'grab' in e and e['grab'] - 1 <= f <= e['release'] + 1 and (e.get('kind') != 'hold' or e.get('into') or e.get('world')) for e in ev)]
            loc = (lean.parent.matrix_world @ lean.matrix_parent_inverse).inverted() @ Matrix.LocRotScale(pos, (R_ @ M.to_3x3()).to_quaternion(), M.to_scale()); LR[f], LL[f] = loc.to_euler('XYZ', lean.rotation_euler), loc.translation.copy()
            old = {s: O['%s_h3%s' % (n, s)].matrix_world.translation.copy() for s in hold}
            if hp: hq = hp.rotation_euler.copy(); X = hp.matrix_world.to_3x3().normalized().inverted() @ d['Z']; HR[f] = (hq.to_matrix() @ Matrix.Rotation(-math.radians(hd.get(f, 0)), 3, X)).to_euler('XYZ', hq)
            N = lean.parent.matrix_world @ lean.matrix_parent_inverse @ loc
            for s in hold: h = O['%s_h3%s' % (n, s)]; HL.setdefault(s, {})[f] = (N @ h.matrix_parent_inverse).inverted() @ old[s] if h.parent == lean else h.location.copy()
        for i in range(3):
            keys(lean, 'rotation_euler', i, {f: LR[f][i] for f in fr}); keys(lean, 'location', i, {f: LL[f][i] for f in fr})
            if HR: keys(hp, 'rotation_euler', i, {f: HR[f][i] for f in fr})
            for s, h in HL.items(): keys(O['%s_h3%s' % (n, s)], 'location', i, {f: h[f][i] for f in h})
        print('ACTBODY_FIX', n, '%d actions, %d frozen stretches' % (len(stiff), len(fz)))
    sc['actbody'] = 1; sc.frame_set(sc.frame_start); bpy.ops.wm.save_as_mainfile(filepath=FIX)
