"""touchcheck.py -- OUT.json : hands really hold, press and wear what the scene says (owner Dec 23 04:32Z, point 6: ropes, pillow, lamp, key; "hands wrong colour"; "unclear what he holds").
Reads the scene property gate_touch = [{"kind","who","part","object","against","f0","f1","why"}], written with the shot plan, and then looks by itself for hands and things nobody listed.
  grip    part h31 / h3-1 / both on "object": the hand's middle must lie on the thing in the picture (under ON hand widths away) and within REACH of it in depth, on 9 of 10 frames; a rope or handle goes through the fist, so the hand is drawn in front
  press   both hands on "object" and the object against "head" or "ears": hands on its two sides, not under it, and it covers the ears' height
  wear    "object" sits on the face or head and moves with it       sit, behind, joined: see setclip.py and partjoin.py       text: see textcheck.py
Without a row:
  BESIDE   a hand stays right next to a moving thing or rope for 8 frames or more and moves with it, but never touches it (owner: the people at the balloon ropes; the pillow over the head)
  NOROW    a hand on or next to such a thing with neither a hold in gate_contacts nor a row here: a forgotten row is a fault, not a pass
  GLOVE    a round thing hardly bigger than the hand hides it for more than half a second: it reads as a hand of another colour
  IDLE     a tool made for the hand (pen, quill, spoon, fork, hammer, brush, bow, telescope ...) lies within reach of a person and nobody touches it in the whole shot
  KEYSTEPS a key, lock, gate or lid moves and the scene has no steps table (gate_steps): the order put in, turn, lock reacts, take out is unproven
The hand's place is the middle of its painted fist. BESIDE leaves out things more than 45 hand widths wide, but not ropes. Balls of the hand's own ink colour are fists, not things.
Waiver: touch_ok = [{"kind","a","why"}] (a = beginning of the person's or thing's name). Result line: TOUCHCHECK OK / FAIL / NOT RUN."""
import bpy, sys, os, re, json, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kitrig, rigread as R
kitrig.adopt(); sc = bpy.context.scene; O = bpy.data.objects
ON, REACH, NEAR, RUN = .8, .12, 3.2, 8
SKIP = re.compile(r'(_SHW|cloud|smoke|puff|shadow|sky|glow|spark|steam|star|dust|flame|moon|leaf|leaves|clump|grass|^ink\d|writing|Grid|land|glass|pane|seg)', re.I)
TOOL = re.compile(r'(^|_)(pen|quill|feather|spoon|fork|knife|hammer|brush|bow|spy|tele|saw|broom|baton)(\b|_|\.|$)', re.I); KEYS = re.compile(r'^(key|lock|padlock|gate|lid|bolt)(\b|_|\.|$)', re.I)
T = sc.get('gate_touch'); T = kitrig.full(json.loads(T)) if isinstance(T, str) else []; W = [w for w in json.loads(sc.get('touch_ok', '[]')) if w.get('kind') and w.get('a') and w.get('why')]
CON = R.events_in(); HELD = {}; F, tested = [], 0
for e in CON:
    if 'hand' not in e or 'grab' not in e: continue
    HELD.setdefault((e['char'] if not e['char'] in kitrig.ALIAS else kitrig.ALIAS[e['char']], re.sub('^h3', '', e['hand'])), []).append((e['grab'], e['release'], str(e.get('prop'))))
for t in T:
    if t.get('kind') in ('grip', 'press'):
        for s in (('1', '-1') if t.get('part') in ('both', None) else (re.sub(r'^(h3|hand)\+?', '', t['part']),)): HELD.setdefault((t['who'], s), []).append((t['f0'], t['f1'], t['object']))
def top(o):
    while o.parent: o = o.parent
    return o
ONE = re.compile(r'(pen|quill|brush|chalk|spoon|fork|watch|coin|key|match|cigar|drum)', re.I)      # held with one hand
def moving(o):
    if o.type == 'CURVE' and o.data.animation_data and o.data.animation_data.action or o.modifiers and o.type == 'CURVE': return True
    while o:
        if o.animation_data and o.animation_data.action or o.constraints: return True
        o = o.parent
    return False
_G = {}
def geo(o, dg):
    """(corner points and points along the edges, search tree), in the thing's own space; ropes that bend are read again on every frame"""
    live = o.type == 'CURVE' and (o.data.animation_data or o.modifiers)
    if o.name not in _G or live:
        e = o.evaluated_get(dg)
        try: me = e.to_mesh()
        except RuntimeError: me = None
        if me is None or not len(me.vertices): _G[o.name] = None; return None
        me.calc_loop_triangles(); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); V = V.reshape(-1, 3); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', T); T = T.reshape(-1, 3); e.to_mesh_clear()
        E = np.concatenate([T[:, [0, 1]], T[:, [1, 2]]]) if len(T) else np.zeros((0, 2), int); E = E[:: max(1, len(E) // 150)]
        _G[o.name] = (np.concatenate([V[:: max(1, len(V) // 150)]] + [V[E[:, 0]] * (1 - u) + V[E[:, 1]] * u for u in np.linspace(.1, .9, 7)]), BVHTree.FromPolygons([tuple(v) for v in V], [tuple(map(int, t)) for t in T]) if len(T) else None)
    return _G[o.name]
def pts(o, dg):
    g = geo(o, dg)
    if g is None: return None
    M = np.array(o.matrix_world); return g[0] @ M[:3, :3].T + M[:3, 3]
RING = [(0., 0., 0.)] + [(d, d * np.cos(t), d * np.sin(t)) for d, n in ((.4, 6), (.7, 8), (1.2, 10), (1.8, 12), (2.5, 14), (3.1, 16)) for t in np.arange(n) * 2 * np.pi / n]
def look(cam, q, u, L):
    """rays through the hand's middle and rings around it: (distance in the picture in hand widths, how far behind or before the hand, is the hand's middle covered)"""
    M = cam.matrix_world.normalized(); C = M.translation; best = None
    for d, x, y in RING:
        w = Vector((q[0] / -q[2] + x * u, q[1] / -q[2] + y * u, -1)); hit = None
        for o in L:
            t = geo(o, bpy.context.evaluated_depsgraph_get()); t = t and t[1]
            if not t: continue
            I = o.matrix_world.inverted_safe(); a, b = I @ C, I @ (M @ (w * 30)); h = t.ray_cast(a, (b - a).normalized(), (b - a).length)
            if h[0] is not None:
                z = -(M.inverted() @ (o.matrix_world @ h[0])).z
                if hit is None or z < hit: hit = z
        if hit is not None: return d, hit + q[2], d == 0. and hit < -q[2]
    return None
def runs(L, n):
    out = []
    for f in sorted(L):
        if out and f <= out[-1][1] + 2: out[-1][1] = f
        else: out.append([f, f])
    return [x for x in out if x[1] - x[0] + 1 >= n]
def waived(k, *a): return any(w['kind'] == k and any(str(x).startswith(w['a']) or str(x).split('_', 1)[-1].startswith(w['a']) for x in a) for w in W)
def add(k, who, what, a, b, v): 
    if not waived(k, who, what): F.append(dict(kind=k, who=who, what=what, f0=a, f1=b, v=v))
for S, (f0, f1) in R.shots().items():
    a, b = max(f0, sc.frame_start), min(f1, sc.frame_end + 1); C = R.chars(S); NM = tuple(c.name + '_' for c in C)
    THG = {}
    for o in sc.objects:
        if o.type in ('MESH', 'CURVE') and not o.name.startswith(NM) and top(o).name + '_' not in NM and not SKIP.search(o.name) and not SKIP.search(top(o).name) and R.ever(o) and not (o.material_slots and all(m.material and m.material.name.startswith('RK_ink') for m in o.material_slots)) and (moving(o) or TOOL.search(o.name) or TOOL.search(top(o).name) or any(t.get('object') and (o.name.startswith(t['object']) or top(o).name.startswith(t['object'])) for t in T)): THG.setdefault(top(o).name if o.parent else o.name, []).append(o)
    D, POS = {}, {}      # (person, side, thing) -> {frame: (distance in the picture in hand widths, depth gap, offset of the hand in the thing's nearest point, hidden)}
    seen_tool, touch_tool = {}, set()
    for f in range(a, b):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; I = np.array(cam.matrix_world.normalized().inverted()); PP = {}
        for g, L in THG.items():
            Q = [p for p in (pts(o, dg) for o in L if R.shown(o)) if p is not None]
            if Q:
                p = np.concatenate(Q) @ I[:3, :3].T + I[:3, 3]; p = p[p[:, 2] < -.05]
                if len(p) and len(p) < 60000: PP[g] = np.c_[p[:, :2] / -p[:, 2:], p[:, 2], p[:, :2]]
        k0 = cam.data.lens / 36. * 16 / 9
        for c in C:
            for s in ('1', '-1'):
                h = O.get('%s_h3%s_hand' % (c.name, s)); arm = O.get('%s_n3%s' % (c.name, s))
                if not h or not R.shown(h) or not arm or not R.shown(arm): continue
                q = R.Card(h).points(5).mean(0); q = I[:3, :3] @ q + I[:3, 3]; r = R.headw(c) * abs(c.matrix_world.to_scale().x) * .105
                if q[2] > -.05 or abs(q[0] / q[2]) * k0 > .52 or abs(q[1] / q[2]) * k0 > .92 or r / -q[2] * k0 < .004: continue
                tested += 1; m = q[:2] / -q[2]; u = r / -q[2]
                for g, p in PP.items():
                    d = np.hypot(p[:, 0] - m[0], p[:, 1] - m[1]) / u; i = int(d.argmin())
                    if d[i] < NEAR + 1.5 or (p[:, 0].min() < m[0] < p[:, 0].max() and p[:, 1].min() < m[1] < p[:, 1].max()):
                        k = look(cam, q, u, [o for o in THG[g] if R.shown(o)])
                        near = d < max(d[i] + .4, 1.); dz = float(np.abs(p[near, 2] - q[2]).min()); ext = max(np.ptp(p[:, 0]), np.ptp(p[:, 1])) / u
                        dd = float(d[i])
                        if k and k[0] <= dd: dd, dz = k[0], min(abs(k[1]), dz) if k[0] < 1 else dz
                        elif not k and dd > NEAR: continue
                        D.setdefault((c.name, s, g), {})[f] = (dd, dz, (q - np.array([*p[i, 3:5], p[i, 2]])), ext, bool(k and k[2]))
                        if dd < 1. and dz < .15: touch_tool.add(g)
            root = np.array(c.matrix_world.translation)
            for g, L in THG.items():
                if (TOOL.search(g) or any(TOOL.search(o.name) for o in L)) and g in PP: 
                    w = np.array(L[0].matrix_world @ (sum((Vector(x) for x in L[0].bound_box), Vector()) / 8)); near = np.hypot(*(w - root)[:2]) < .95 and w[2] > root[2] + .3
                    if near: seen_tool.setdefault((c.name, g), []).append(f)
    BAD, BAG = set(), set()
    for (c, s, g), L in D.items():
        cov = lambda f: any(x <= f <= y and (g.startswith(p) or p.startswith(g) or any(o.name.startswith(p) for o in THG[g])) for x, y, p in HELD.get((c, s), []))
        on = {f for f, v in L.items() if v[0] <= ON and v[1] < REACH}; nx = {f for f, v in L.items() if f not in on and v[0] <= NEAR and v[1] < .30}
        for x, y in runs(on | nx, RUN):
            fr = [f for f in range(x, y + 1) if f in L]; off = np.array([L[f][2] for f in fr]); stay = np.median([np.ptp(off[i:i + RUN], axis=0).max() for i in range(0, max(1, len(off) - RUN + 1), 4)]) < .035; n = sum(f in on for f in fr); lab = sum(cov(f) or n and any(x <= f <= y for x, y, _ in HELD.get((c, s), [])) for f in fr) > .5 * len(fr)
            if not stay: continue
            if n < .25 * len(fr) and np.median([L[f][3] for f in fr]) > 45 and not all(o.type == 'CURVE' for o in THG[g]): continue      # a balloon or a wall of bars next to a hand is no missed grip
            if n < .25 * len(fr) and ONE.search(g) and any((c, q, g) in D and sum(D[c, q, g].get(f, (9,))[0] <= NEAR for f in fr) > .5 * len(fr) or any(p.startswith(g) or g.startswith(p) for _, _, p in HELD.get((c, q), [])) for q in ('1', '-1') if q != s): continue      # a pen takes one hand, the other may lie beside it
            if n < .25 * len(fr): add('BESIDE', c + ' ' + s, g, x, y, '%.1f hand widths away' % np.median([L[f][0] for f in fr])); BAD.add((c, g))
            elif not lab and g not in BAG and (c, g) not in BAD: BAG.add(g); add('NOROW', c + ' ' + s, g, x, y, 'touches it, not listed')
        gl = runs([f for f, v in L.items() if v[4] and 1.1 < v[3] < 5.2], 16)
        for x, y in gl: add('GLOVE', c + ' ' + s, g, x, y, '%.1f hand widths big' % np.median([L[f][3] for f in range(x, y + 1) if f in L]))
    for (c, g), L in seen_tool.items():
        if any(g2 == g and len(L2) > len(L) for (_, g2), L2 in seen_tool.items()): continue      # only the person who is there longest
        if g not in touch_tool and len(L) >= 15 and not any(g2 == g for (_, g2) in BAD): add('IDLE', c, g, L[0], L[-1], 'nobody touches it')
    for t in T:
        if t.get('kind') not in ('grip', 'press', 'wear') or not (a <= t['f0'] < b): continue
        g = next((k for k in THG if k.startswith(t['object']) or any(o.name.startswith(t['object']) for o in THG[k])), None)
        if not g: add('ROW', t['who'], t['object'], t['f0'], t['f1'], 'no such thing in the scene'); continue
        if t['kind'] == 'wear': continue
        sd = ('1', '-1') if t.get('part') in ('both', None) or t['kind'] == 'press' else (re.sub(r'^(h3|hand)\+?', '', t['part']),); n = range(t['f0'], min(t['f1'], b - 1) + 1); far = {}
        for s in sd:
            L = D.get((t['who'], s, g), {}); ok = sum(f in L and L[f][0] <= ON and L[f][1] < REACH for f in n)
            if ok < .9 * len(n): add('GRIP', t['who'] + ' ' + s, g, t['f0'], t['f1'], 'on it %d of %d frames' % (ok, len(n)))
        if t['kind'] == 'press':
            f = (t['f0'] + min(t['f1'], b - 1)) // 2; sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); P = np.concatenate([p for p in (pts(o, dg) for o in THG[g] if R.shown(o)) if p is not None]); hd = next((R.Card(o) for o in O[t['who']].children_recursive if '_d_' in o.name and R.shown(o) and o.type == 'MESH'), None)
            if hd:
                H = hd.points(15); mid = (H[:, 2].min() + H[:, 2].max()) / 2
                if P[:, 2].min() > mid + .1 * np.ptp(H[:, 2]): add('PRESS', t['who'], g, f, f, 'it floats over the head: it must come down to the ears')
if any(KEYS.search(o.name) and moving(o) and R.ever(o) for o in sc.objects) and not sc.get('gate_steps'): add('KEYSTEPS', '', ' '.join(sorted({o.name for o in sc.objects if KEYS.search(o.name) and moving(o)})[:4]), sc.frame_start, sc.frame_end, 'no steps table')
F.sort(key=lambda x: (x['kind'], x['who'], x['f0'])); R.finish('TOUCHCHECK', F, tested, '%d hand-frames, %d rows, %d faults' % (tested, len(T), len(F)))
for x in F: print('  ', x['kind'], x['who'], '<>', x['what'], 'f%d-%d' % (x['f0'], x['f1']), x['v'])
for w in W: print('   WAIVED', json.dumps(w))
json.dump(dict(faults=F, tested=tested), open(next(x for x in sys.argv if x.endswith('.json')), 'w'), default=str); sys.stdout.flush(); os._exit(0)
