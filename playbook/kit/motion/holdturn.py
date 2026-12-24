"""holdturn.py -- OUT.json [--contacts C.json] : held things follow the hand, and a gun is held like a gun (owner Dec 23 21:05Z, rule 3: "held objects rotate with the arm"; balloon 0:54 drumstick, 0:30 soldiers).
  STIFF   the lower arm turns by more than TURN degrees within half a second while the thing in its hand turns less than SHARE of that the same way (as seen in the picture)
  Things that must stay level or hang are left out: candle, lamp, cup, glass, plate, tray, bucket, bread, apple, sign on a string, and things that rest on the ground or are held by two hands or by two people. Word for a prop that is meant to stay level: gate_touch row with "level": true.
A gun (RIFLE, MUSKET, GUN, PISTOL) from 12 frames before its first shot (flash or smoke at the muzzle) to 6 after; without a shot, whenever somebody holds it less than 35 degrees from level:
  ONEHAND not two hands of one person on it: one at the trigger, one under the barrel, at least a fifth of the gun apart (set by eye: 24 % reads as two clear grips) (a pistol may be held with one)
  SIGHTS  the eye does not look along the barrel: the line of the barrel passes the middle of the head by more than .5 head
  STOCK   the butt is not at the shoulder (more than .45 head widths away)
A telescope:
  PUSH    it gets longer or shorter for 4 frames or more without a hand on each half (a quarter of its length apart)
INFERRED: Rick shows no such firing stance; the four rules are the usual way to hold a rifle. Contacts written into the blend win. Everything held but not measured is listed as NOTE with the reason; the eye has to judge those. Waiver: turn_ok = [{"kind","who","what","why","crop"}]. Result line: HOLDTURN OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; O = bpy.data.objects; TURN, SHARE, WIN = 45., .4, 15
LEVEL = re.compile(r'(candle|lamp|lantern|cup|mug|glass|beer|bottle|plate|tray|bucket|basket|sign|note|paper|page|book|pic_|umbrella|watch|rope|line|guy|key|bread|loaf|apple)', re.I); GUN = re.compile(r'^(RIFLE|MUSKET|GUN|PISTOL)', re.I); TEL = re.compile(r'^(TB|TELE|SPY|scope)', re.I); SHOT = re.compile(r'^(flash|smoke|muzzle)', re.I)
a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; EV = R.events_in() or R.events(a[a.index('--contacts') + 1] if '--contacts' in a else None)
T = sc.get('gate_touch'); T = kitrig.full(json.loads(T)) if isinstance(T, str) else []; OKS = [w for w in json.loads(sc.get('turn_ok', '[]')) if all(w.get(k) for k in ('kind', 'who', 'what', 'why'))]
F, tested, LEFT = [], 0, {}      # LEFT: held, but not measured, and why
def top(o):
    while o.parent: o = o.parent
    return o
def add(k, who, what, L, v):
    if not any(w['kind'] == k and who.split('_', 1)[-1].startswith(w['who'].split('_', 1)[-1]) and what.startswith(w['what']) for w in OKS): F.append(dict(kind=k, who=who, what=what, frames=sorted(L), v=v))
def body(prop): return O.get(prop) or next((o for o in O if o.name.startswith(prop) and o.type in ('MESH', 'EMPTY', 'CURVE')), None)
def pose(c, s, o, f):
    """picture angle of the lower arm, and how the thing is turned in the picture's plane"""
    sc.frame_set(f); n3 = O.get('%s_n3%s' % (c, s)); dg = bpy.context.evaluated_depsgraph_get(); M = sc.camera.matrix_world.normalized(); I = M.inverted()
    if not n3 or not R.shown(n3): return None
    r = R.tube(n3, dg)
    if r is None or len(r) < 5: return None
    X = r.mean(1); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]; k = int(np.searchsorted(L, .6 * L[-1])); p, q = I @ Vector(X[k]), I @ Vector(X[-1]); p, q = np.array(p[:2]) / -p.z, np.array(q[:2]) / -q.z
    return np.degrees(np.arctan2(*(q - p)[::-1])), (I.to_quaternion() @ o.matrix_world.to_quaternion()).to_matrix(), (I @ o.matrix_world.translation), Vector(X[-1])
def twist(A, B):
    """turn from A to B about the line of sight, in degrees"""
    D = B @ A.inverted(); return float(np.degrees(np.arctan2(D[1][0] - D[0][1], D[0][0] + D[1][1])))
wrap = lambda x: (x + 180) % 360 - 180
ROW = {}
for e in EV:
    if e.get('hand') and e.get('prop') and 'grab' in e: ROW.setdefault((e['char'] if e['char'] not in kitrig.ALIAS else kitrig.ALIAS[e['char']], re.sub('^h3', '', e['hand']), str(e['prop'])), set()).update(range(e['grab'], e['release'] + 1))
for t in T:
    if t.get('kind') == 'grip' and t.get('object') and not t.get('level'):
        for s in (('1', '-1') if t.get('part') in ('both', None) else (re.sub(r'^(h3|hand)\+?', '', t['part']),)): ROW.setdefault((t['who'], s, t['object']), set()).update(range(t['f0'], t['f1'] + 1))
def carried():
    """things nobody listed: a loose thing that stays within a hand's width of the same spot of a moving hand for 12 frames is held"""
    TOPS = {}
    for o in sc.objects:
        if o.type in ('MESH', 'CURVE') and R.ever(o):
            t = top(o)
            if (t.animation_data and t.animation_data.action or t.constraints) and '_' + 'root' not in t.name and not any(t.name.startswith(c.name) for S in R.shots() for c in R.chars(S)) and t.name not in {k[2] for k in ROW}: TOPS[t.name] = t
    P = {}
    for S, (f0, f1) in R.shots().items():
        H = [(c.name, s, O.get('%s_h3%s_hand' % (c.name, s))) for c in R.chars(S) for s in ('1', '-1')]
        for f in range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1)):
            sc.frame_set(f)
            for c, s, h in H:
                if not h or not R.shown(h): continue
                p = Vector(R.Card(h).points(5).mean(0))
                for n, t in TOPS.items():
                    q = t.matrix_world.inverted_safe() @ p
                    if (t.matrix_world.translation - p).length < .5: P.setdefault((c, s, n), {})[f] = (np.array(q), np.array(p))
    for k, L in P.items():
        fr = [f for f in L if all(f + i in L for i in range(12)) and np.ptp([L[f + i][0] for i in range(12)], axis=0).max() < .05 and np.ptp([L[f + i][1] for i in range(12)], axis=0).max() > .03]
        near = [f for f in L if all(f + i in L for i in range(12)) and np.ptp([L[f + i][0] for i in range(12)], axis=0).max() < .05]
        if near and not fr and min(np.linalg.norm(L[f][0]) for f in near) < .25: LEFT[k] = 'the hand keeps still'
        if fr and min(np.linalg.norm(L[f][0]) for f in fr) < .25: ROW.setdefault(k, set()).update(f + i for f in fr for i in range(12))
carried()
for o in sc.objects:
    if re.match(r'pov_hand|eyearm', o.name) and R.ever(o): LEFT['first person', o.name[-2:], 'whatever it holds'] = 'hands seen from inside are not measured'
lev = {t['object'] for t in T if t.get('level')}
for (c, s, prop), fr in ROW.items():
    o = body(prop)
    why = 'not found in the blend' if not o or c not in O else 'a gun, measured only when aimed' if GUN.search(prop) else 'gate_touch says level' if prop in lev else 'this kind may stay level' if LEVEL.search(prop) else 'held by two hands' if any(k[2] == prop and k[:2] != (c, s) for k in ROW) else ''
    if why: LEFT[c, s, prop] = why; continue
    fr = sorted(f for f in fr if sc.frame_start <= f <= sc.frame_end); P = {f: pose(c, s, o, f) for f in fr}; P = {f: p for f, p in P.items() if p}; tested += len(P); bad = {}
    if not P: LEFT[c, s, prop] = 'its arm is never in sight'
    for f in P:
        for g in range(f + 3, f + WIN + 1):
            if g not in P: break
            u = np.cumsum([0] + [wrap(P[k + 1][0] - P[k][0]) for k in range(f, g) if k + 1 in P])[-1]
            if abs(u) >= TURN:
                w = twist(P[f][1], P[g][1])
                if w * np.sign(u) < SHARE * abs(u): bad[f] = max(bad.get(f, (0, 0)), (abs(u), w * np.sign(u)))
                break
    if bad: m = max(bad.values()); add('STIFF', c + ' ' + s, prop, bad, 'the lower arm turns %.0f degrees, the thing %.0f' % m)
# guns
for S, (f0, f1) in R.shots().items():
    CH = R.chars(S); G = sorted({top(o).name for o in sc.objects if GUN.search(top(o).name)})
    for g in G:
        PT = [o for o in [O[g]] + list(O[g].children_recursive) if o.type in ('MESH', 'CURVE')]; brl = next((o for o in PT if 'barrel' in o.name), None); butt = next((o for o in PT if 'butt' in o.name), None)
        if not PT: continue
        SH = [o for o in O if SHOT.search(o.name) and o.type in ('MESH', 'CURVE')]; rows = {}; first = None
        def ends():
            V = np.concatenate([np.array([o.matrix_world @ Vector(c) for c in o.bound_box]) for o in PT if R.shown(o)] or [np.zeros((0, 3))])
            if len(V) < 4: return None
            m = V.mean(0); ax = np.linalg.svd(V - m, full_matrices=False)[2][0]; t = (V - m) @ ax; e = [m + ax * t.min(), m + ax * t.max()]
            if butt: b = np.mean([np.array(butt.matrix_world @ Vector(c)) for c in butt.bound_box], 0); e.sort(key=lambda x: np.linalg.norm(x - b))
            return e      # butt, muzzle
        for f in range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1)):
            sc.frame_set(f); e = ends()
            if e is None: continue
            if any(R.shown(o) and np.linalg.norm(np.array(o.matrix_world @ (sum((Vector(c) for c in o.bound_box), Vector()) / 8)) - e[1]) < .5 * np.linalg.norm(e[1] - e[0]) for o in SH): first = f; break
        def level(f):
            sc.frame_set(f); e = ends()
            if e is None: return False
            v = Vector(e[1] - e[0]); return abs(v.z) < .57 * v.length and any((Vector(R.Card(h).points(5).mean(0)) - Vector((e[0] + e[1]) / 2)).length < .6 * v.length for c in CH for s in ('1', '-1') for h in [O.get('%s_h3%s_hand' % (c.name, s))] if h and R.shown(h))
        AIM = range(max(f0, first - 12), min(f1, first + 7)) if first is not None else [f for f in range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1)) if level(f)]
        if len(AIM): LEFT = {k: w for k, w in LEFT.items() if k[2] != g}      # aimed, so measured below
        for f in AIM:
            sc.frame_set(f); e = ends(); dg = bpy.context.evaluated_depsgraph_get(); I = np.array(sc.camera.matrix_world.normalized().inverted())
            if e is None: continue
            pj = lambda P: (lambda q: q[..., :2] / -q[..., 2:])(np.atleast_2d(P) @ I[:3, :3].T + I[:3, 3]); a_, b_ = pj(e[0])[0], pj(e[1])[0]; n = np.linalg.norm(b_ - a_); tested += 1; best = None
            own = {k[0] for k, fr in ROW.items() if k[2] == g and f in fr} & {c.name for c in CH}; gy = float((I @ np.r_[(e[0] + e[1]) / 2, 1])[2])      # a gun belongs to one person: the one written down for it, else the nearest in the picture and in depth
            for c in CH:
                if own and c.name not in own: continue
                hs = []
                for s in ('1', '-1'):
                    h, n3 = O.get('%s_h3%s_hand' % (c.name, s)), O.get('%s_n3%s' % (c.name, s))
                    if h and R.shown(h) and n3 and R.shown(n3): hs.append(pj(R.Card(h).points(5).mean(0))[0])
                fc = next((o for o in c.children_recursive if '_d_' in o.name and '_SHW' not in o.name and o.type == 'MESH' and R.shown(o)), None); tor = next((o for o in c.children_recursive if o.type == 'MESH' and R.TORSO.search(o.name) and R.shown(o)), None)
                if not fc or not tor: continue
                H = pj(R.Card(fc).points(9)); hw = np.ptp(H[:, 0]); hm = H.mean(0); B = pj(R.Card(tor).points(9)); sh = np.array([B[:, 0].mean(), B[:, 1].max() - .15 * np.ptp(B[:, 1])]); u = (b_ - a_) / n; on = []
                for h in hs: t = float((h - a_) @ u); d = abs(float((h - a_) @ np.array([-u[1], u[0]]))); on += [t / n] if d < .22 * hw and -.1 * n < t < 1.1 * n else []
                far = np.linalg.norm(hm - (a_ + b_) / 2) / hw + abs(float((I @ np.r_[R.Card(tor).points(9).mean(0), 1])[2]) - gy) / R.headw(c)
                if (on or own) and (best is None or far < best[0]): best = (far, c.name, on, abs(float((hm - a_) @ np.array([-u[1], u[0]]))) / hw, np.linalg.norm(a_ - sh) / hw)
            if best is None: rows.setdefault(('ONEHAND', 'nobody'), []).append((f, 'no hand on it')); continue
            _, who, on, eye, st = best
            if not GUN.search(g).group(1).upper().startswith('PISTOL') and (len(on) < 2 or abs(on[0] - on[1]) < .2): rows.setdefault(('ONEHAND', who), []).append((f, '%d hand%s on it%s' % (len(on), 's' * (len(on) != 1), ', too close together: %.0f %% of the gun apart' % (100 * abs(on[0] - on[1])) if len(on) > 1 else '')))
            if eye > .5: rows.setdefault(('SIGHTS', who), []).append((f, 'the barrel passes %.1f head widths beside the eyes' % eye))
            if st > .45: rows.setdefault(('STOCK', who), []).append((f, 'the butt is %.1f head widths from the shoulder' % st))
        for (k, who), L in rows.items():
            if len(L) >= 4: add(k, who, g, [f for f, _ in L], L[len(L) // 2][1])
# telescopes: opened and closed with two hands, one on each half
    for g in sorted({top(o).name for o in sc.objects if TEL.search(top(o).name)}):
        PT = [o for o in [O[g]] + list(O[g].children_recursive) if o.type in ('MESH', 'CURVE') and R.ever(o)]; LN, bad = {}, []
        if not PT or not CH: continue
        for f in range(max(f0, sc.frame_start), min(f1, sc.frame_end + 1)):
            sc.frame_set(f); L = [np.array([o.matrix_world @ Vector(c) for c in o.bound_box]) for o in PT if R.shown(o)]
            if not L: continue
            V = np.concatenate(L); m = V.mean(0); ax = np.linalg.svd(V - m, full_matrices=False)[2][0]; t = (V - m) @ ax; LN[f] = (np.ptp(t), m + ax * t.min(), m + ax * t.max())
        for f in LN:
            if f - 3 not in LN or abs(LN[f][0] - LN[f - 3][0]) < .04 * LN[f][0]: continue
            sc.frame_set(f); I = np.array(sc.camera.matrix_world.normalized().inverted()); pj = lambda P: (lambda q: q[..., :2] / -q[..., 2:])(np.atleast_2d(P) @ I[:3, :3].T + I[:3, 3]); a_, b_ = pj(LN[f][1])[0], pj(LN[f][2])[0]; n = np.linalg.norm(b_ - a_); u = (b_ - a_) / max(n, 1e-6); tested += 1; ok = 0
            for c in CH:
                on = []; hw = R.headw(c) * abs(c.matrix_world.to_scale().x) / max(.1, np.linalg.norm(np.array(c.matrix_world.translation) - np.array(sc.camera.matrix_world.translation)))
                for s in ('1', '-1'):
                    h, n3 = O.get('%s_h3%s_hand' % (c.name, s)), O.get('%s_n3%s' % (c.name, s))
                    if h and R.shown(h) and n3 and R.shown(n3): q = pj(R.Card(h).points(5).mean(0))[0]; t = float((q - a_) @ u) / max(n, 1e-6); d = abs(float((q - a_) @ np.array([-u[1], u[0]]))); on += [t] if d < .25 * hw and -.12 < t < 1.12 else []
                ok |= len(on) == 2 and abs(on[0] - on[1]) > .25
            if not ok: bad.append(f)
        if len(bad) >= 4: add('PUSH', S, g, bad, 'it gets longer or shorter without a hand on each half')
F.sort(key=lambda x: (x['kind'], x['who'])); R.finish('HOLDTURN', F, tested, '%d looks at held things, %d held things not measured, %d faults' % (tested, len({k[2] for k in LEFT}), len(F)), 'things are held, none of them measured: see NOTE' if LEFT else 'no held thing found')
for (c, s, p), w in sorted(LEFT.items()): print('   NOTE not measured', c, s, '<>', p + ':', w)
for x in F: print('  ', x['kind'], x['who'], '<>', x['what'], R.spans(x['frames']), x['v'])
for w in OKS: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested, left=[(*k, w) for k, w in LEFT.items()]), open(next(x for x in a if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
