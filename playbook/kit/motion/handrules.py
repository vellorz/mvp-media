"""handrules.py -- OUT.json [--contacts C.json] : hands hold things where a person would, and rest where a person would (issue rows 60, 61, 63; owner Dec 22 19:13Z:
"she is holding the basket by the fruit", "his hands and arms are in an awkward position"; ours: the key stays in the lock after he pocketed it). Contacts are read from the blend.
GRIPZONE  WRONGSPOT  the hand is more than GRIP (.14 HW, in the picture) from the holding spot of the thing it holds, or something else of that thing (fruit) is nearer.
          Holding spot: scene property grip = {"prop": ["object", ...]}, else its part named handle, stick, shaft, bow, rim, strap, stem or cord. For a hanging thing (basket, bucket,
          pail, lantern, kettle, bag) only the upper third of the handle counts. A held thing without a known spot is a NOTE
RESTARMS  CHEST      a still hand without a job lies on the chest or under the chin for more than 8 frames        ARMOUT  it sticks out to the side for more than 8 frames
          A job = a contact with a thing that is not the person's own body, or a rest pose named for that arm in scene arm_rest (chin, crossed, wave, front, hold ...; not down/hip/behind)
KEYLEFT   a key (or bolt, plug, card) is still in its hole more than 12 frames after the hand let go of it, unless its contacts event says "left": "why"
Q still looks at every held pose next to a Rick rest pose: this finds two known awkward shapes, not taste. Limits by eye; cannot run on a Rick video.
One line per rule, then the result line: HANDRULES OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
GRIP, HOLDF = float(os.environ.get('GRIP', .14)), 8; O = bpy.data.objects
SPOT, HANGS = re.compile(r'handle|stick|shaft|bow$|bow\.|rim|strap|stem|cord', re.I), re.compile(r'basket|bucket|pail|lantern|kettle|bag', re.I); KEY, HOLE = re.compile(r'key(?!hole)|bolt|plug|card$', re.I), re.compile(r'keyhole|lock_hole|slot', re.I)
def top(o):
    while o.parent and not re.search('SETROOT', o.parent.name): o = o.parent
    return o
def geo(o):
    """a prop may be an empty that only carries its parts"""
    return [q for q in [o] + list(o.children_recursive) if q.type in ('MESH', 'CURVE')] if o.type == 'EMPTY' else [o]
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out = next(x for x in a if x.endswith('.json')); ev = rr.events(a[a.index('--contacts') + 1]) if '--contacts' in a else rr.events_in(); sc = bpy.context.scene
    S = rr.shots(); names = rr.people()[0]; G = sc.get('grip'); G = json.loads(G) if isinstance(G, str) else dict(G or {}); AR = sc.get('arm_rest'); AR = json.loads(AR) if isinstance(AR, str) else list(AR or [])
    holds = [e for e in ev if e.get('hand') and e.get('kind', 'hold') in ('hold', 'grab', 'pull', 'carry') and 'grab' in e and e.get('prop') in O and not any(str(e['prop']).startswith(n + '_') for n in names)]
    ownbody = lambda e: any(str(e.get('prop', '')).startswith(n + '_') for n in names)
    zone, note = {}, set()
    for e in holds:
        p = e['prop']
        if p in zone: continue
        r = top(O[p]); fam = [o for o in [r] + list(r.children_recursive) if o.type == 'MESH' and len(o.data.vertices)]; z = [q for x in G.get(p, G.get(r.name, [])) if x in O for q in geo(O[x])] or (geo(O[p]) if SPOT.search(p) else [o for o in fam if SPOT.search(o.name)])
        zone[p] = (z, [o for o in fam if o not in z and o is not r and re.search('apple|fruit|bread|fish|tart|egg|flower|loaf|content|fill', o.name)], bool(HANGS.search(r.name) or HANGS.search(p)))
        if not z: note.add(p)
    keys = [o for o in O if o.type == 'MESH' and KEY.search(o.name) and not re.search(r'plate|lock|hole|_SHW', o.name)]; holes = [o for o in O if o.type == 'MESH' and HOLE.search(o.name)]; kf = {}
    bad, hist, seen = {}, {}, dict(GRIPZONE=0, RESTARMS=0, KEYLEFT=0); hit = lambda k, w, f, v: bad.setdefault((k, w), {}).__setitem__(f, v)
    SP = {}
    def pts(o):
        """points spread evenly over a surface (a long pole has corners only at its ends)"""
        if o.name not in SP:
            me = o.data if o.type == 'MESH' else bpy.data.meshes.new_from_object(o); me.calc_loop_triangles(); V = np.array([v.co[:] for v in me.vertices]); T = np.array([t.vertices[:] for t in me.loop_triangles])
            if len(T): A = V[T]; w = np.linalg.norm(np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]), axis=1) + 1e-12; g = np.random.default_rng(1); k = g.choice(len(T), 400, p=w / w.sum()); u = np.sort(g.random((400, 2)), axis=1); V = A[k, 0] * u[:, :1] + A[k, 1] * (u[:, 1:] - u[:, :1]) + A[k, 2] * (1 - u[:, 1:])
            SP[o.name] = V
        M = np.array(o.matrix_world); return SP[o.name] @ M[:3, :3].T + M[:3, 3]
    TH = [o for o in O if o.type == 'MESH' and len(o.data.polygons) > 5 and '_SHW' not in o.name and min(o.dimensions) > .003]
    def works(p, r):
        """the hand touches a solid thing (door, spoon, tray): it has a job even when nobody listed the contact; painted body parts are flat and don't count"""
        for o in TH:
            if not rr.shown(o): continue
            M = np.array(o.matrix_world); B = np.array(o.bound_box) @ M[:3, :3].T + M[:3, 3]
            if (p < B.min(0) - r).any() or (p > B.max(0) + r).any() or not rr.solid(o): continue
            q = rr.solid(o).find_nearest(Vector(np.linalg.solve(M[:3, :3], p - M[:3, 3])))[0]
            if q and np.linalg.norm(M[:3, :3] @ np.array(q) + M[:3, 3] - p) < r: return True
        return False
    for f in range(sc.frame_start, sc.frame_end + 1):
        sc.frame_set(f); cam = sc.camera; dg = bpy.context.evaluated_depsgraph_get(); Q = np.array(cam.matrix_world.normalized().inverted()); hands = []
        def scr(X): q = np.atleast_2d(X) @ Q[:3, :3].T + Q[:3, 3]; return q[:, :2] / -q[:, 2:3]
        for n in names:
            s0, s1 = S[n.split('_')[0]]; c = O[n]; t = next((o for o in c.children_recursive if o.type == 'MESH' and rr.TORSO.search(o.name) and '_SHW' not in o.name and rr.shown(o)), None)
            if not s0 <= f <= s1 or not t: continue
            p = rr.Card(t).points(15); see = rr.inframe(p, cam).any(); hw = rr.headw(c) / -(Q[2, :3] @ np.array(t.matrix_world.translation) + Q[2, 3]); s = scr(p) / hw; lo, H = s[:, 1].min(), np.ptp(s[:, 1]); mid, half = (s[:, 0].min() + s[:, 0].max()) / 2, np.ptp(s[:, 0]) / 2
            for sd in ('1', '-1'):
                o = O.get('%s_n3%s' % (n, sd)); T = rr.tube(o, dg) if o and rr.shown(o) else None; J = [e for e in ev if e.get('char') == n and e.get('hand') == 'h3' + sd]; w = '%s hand %s' % (n, sd)
                if T is None: continue
                h = [x for x in c.children_recursive if x.type == 'MESH' and x.name.startswith('%s_h3%s_hand' % (n, sd)) and '_SHW' not in x.name and rr.shown(x)]; h = rr.Card(h[0]) if h else None; tip = h.points(7).mean(0) if h is not None and h.A is not None else T[-1].mean(0); hands.append(tip)
                if not see: continue
                for e in holds:
                    if e['char'] != n or e['hand'] != 'h3' + sd or not e['grab'] <= f <= e['release'] or not rr.inframe(tip[None], cam).any(): continue
                    z, rest, hang = zone[e['prop']]
                    if not z or not all(rr.shown(o) for o in z): continue
                    P = np.concatenate([pts(o) for o in z]); P = P[P[:, 2] > P[:, 2].max() - .34 * np.ptp(P[:, 2])] if hang else P; seen['GRIPZONE'] += 1; d = float(np.linalg.norm(scr(P) - scr(tip), axis=1).min() / hw); r = min((float(np.linalg.norm(scr(pts(o)) - scr(tip), axis=1).min() / hw) for o in rest), default=9.)
                    if d > GRIP or r < d - .01 and hang: hit('WRONGSPOT', w + ' on ' + e['prop'], f, d)
                x, y = (scr(tip)[0] / hw - (mid, lo)) / (half, H); hist.setdefault(w, {})[f] = scr(tip)[0] / hw - (mid, lo); seen['RESTARMS'] += 1
                if any(e.get('grab', e.get('f0', 1e9)) <= f <= e.get('release', e.get('f1', -1)) and not ownbody(e) for e in J) or any(q[0] == n and str(q[1]) == sd and q[2] <= f <= q[3] and q[4] not in ('down', 'hip', 'behind') for q in AR): continue
                k = 'CHEST' if abs(x) < .8 and .4 < y < 1.3 else 'ARMOUT' if abs(x) > 2.2 and y > .3 else None; q = hist[w].get(f - 2)
                if k and (q is None or np.linalg.norm(hist[w][f] - q) < .16) and not works(tip, .15 * rr.headw(c)): hit(k, w, f, float(y if k == 'CHEST' else x))
        for k in keys:
            if not rr.shown(k) or not holes or not rr.inframe(np.array(k.matrix_world.translation)[None], cam).any(): continue
            K = pts(k); near = min(float(np.linalg.norm(K - np.array(h.matrix_world.translation), axis=1).min()) for h in holes)
            if near < .05: seen['KEYLEFT'] += 1; kf.setdefault(k.name, {}).setdefault(f, []).append(min((float(np.linalg.norm(K - np.array(q), axis=1).min()) for q in hands), default=9.))
    held = [e for e in ev if e.get('kind') in ('hold', 'grab', 'turn', 'pull') and KEY.search(str(e.get('prop', ''))) and not HOLE.search(str(e.get('prop')))]
    for w, F in kf.items():
        rel = [e['release'] for e in held if not e.get('left') and any(top(O[e['prop']]) == top(O[w]) for _ in (0,) if e['prop'] in O)]
        if any(e.get('left') for e in held): continue
        L = [f for f in F if min(F[f]) > .1 and rel and f > max(rel)]
        if len(L) > 12: [hit('KEYLEFT', w, f, min(F[f])) for f in L]
    rows, RULE = [], dict(WRONGSPOT='GRIPZONE', CHEST='RESTARMS', ARMOUT='RESTARMS', KEYLEFT='KEYLEFT')
    for (k, w), F in sorted(bad.items()):
        need = 3 if k == 'WRONGSPOT' else HOLDF + 1 if k != 'KEYLEFT' else 13; keep, run = [], []
        for f in sorted(F) + [10 ** 9]:
            if run and f > run[-1] + 2: keep += run if run[-1] - run[0] + 1 >= need else []; run = []
            run.append(f)
        if keep: rows.append(dict(rule=RULE[k], kind=k, who=w, frames=keep, value=round(float(np.median([F[f] for f in keep])), 2)))
    for r in ('GRIPZONE', 'RESTARMS', 'KEYLEFT'):
        q = [x for x in rows if x['rule'] == r]; print(' ', r.lower(), 'fail' if q else 'ok' if seen[r] else 'nothing to test', '%d tested' % seen[r]); [print('    ', x['kind'], x['who'], rr.spans(x['frames']), x['value']) for x in q]
    if note: print('   NOTE no holding spot known (name it in scene grip):', ', '.join(sorted(note)))
    st = rr.finish('HANDRULES', rows, seen['RESTARMS'], '| fail: %s | nothing to test: %s' % (', '.join(sorted({x['rule'].lower() for x in rows})) or 'none', ', '.join(k.lower() for k, v in seen.items() if not v) or 'none')); json.dump(dict(state=st, faults=rows, notes=sorted(note)), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if st == 'FAIL' else 0)
main()
