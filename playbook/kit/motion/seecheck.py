"""seecheck.py -- OUT.json [STEPS.json] [--contacts C.json] : five faults a viewer sees at once and that kept coming back (independent verifier, Dec 22 21:44Z, set up at the owner's request).
People and loose things are drawn into a small picture (240 x 426) with their distance, frame by frame, so every test is about what the camera sees.
  NOHAND    a loose thing is in the air for more than 3 frames: no drawn hand on it, nothing it lies on or hangs from, not worn on a body, not falling. A hand hidden in its own sleeve is no hand
  POPIN     a thing, or an arm with its hand, is in the picture on one frame and was not there on the frame before, away from the picture's edge, and nothing of its size gave way to it
  POPOUT    the same, gone from one frame to the next
  THROUGH   a loose thing cuts through a sleeve, arm, body or head: part of it in front, part behind, and the two meet (2 frames or more). The back edge of a tray against its bearer's coat: a NOTE
  SUNK      more than 35 % of a thing the contacts say a hand holds is hidden by the sleeve of that same arm, bits of it showing (over 2 frames). Not in the contacts: a NOTE to look at
  OVERFACE  a loose thing covers more than FACE (6 %) of somebody's eyes and mouth, or HEAD (1.8 %) of the face around them, for more than 2 frames. Food and spoons: a NOTE
  ARMFACE   somebody else's arm or hand covers more than FACE of a person's eyes and mouth for more than 3 frames. Soldiers aiming in a row overlap: a note while less than a quarter is covered
  FACESWAP  a person's drawings within one shot don't show the same person: a moustache, black or brown, on and off (hair, hats and glasses are not tested)
Allowed where the story wants it: "see_ok" in STEPS.json (or scene property see_ok) = [{"kind": .., "thing": .., "who": .., "frames": [a, b], "why": ..}], all five needed. Flights in STEPS.json are never NOHAND.
Limits by eye, on the scenes the verifier failed (they fail here too). It cannot run on a Rick video. Result line: SEECHECK OK / FAIL / NOT RUN."""
import bpy, re, sys, os, json, math
import numpy as np
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import rigread as rr
W, H = 240, 426; PX = W * H; FACE, HEAD, SMALL, ARM, OUT, NEAR = .06, .018, .0025, .002, .45, .7      # shares: face, wider face, thing in the picture, limb in the picture; head widths; metres
FOOD = re.compile('drum(?!mer)|chicken|carrot|tart|cake|bread|spoon|cup|mug|apple|fork', re.I)      # eaten or tasted: a NOTE, look whether it is
FX = re.compile(r'(^|_)fx_|_SHW$|shadow|steam|smoke|flame|glow|halo|beam|bubble|thought|puff|dust|flour|crumb|spark|burst|motes|ember|cloud|tear|sweat|_count\d|drop|confetti|glass|_gap|keyhole|cavity|sunlight|sky|_fill$|sunray|flash|trail|streak|pov_|^S\d+_whip', re.I)
FIXED = re.compile(r'door|leaf|gate|lid|hasp|hinge|barrel|shackle|curtain|sign|banner|flag|leaves|tree|bush|cart|wheel|tram|pendul|clock|BOX_|bolt|_chain|cord|lantern|lamp|plank|wall|floor|shutter|window|awning', re.I)
RIG = re.compile(r'_(btop|oldtop|contact\d|body|arm-?1|h-?1|h3-?1|n3|noodle|head|hat|under|d|shadow|sleeve|wleg|actleg|actfoot|eye|mouth|brow)(?=[_\W\d]|$)|cap-?1$')      # a person's own parts; anything else with their name is a thing they carry
KITFX = re.compile(r'^(mask|straws?h?|kick|minip|fatp|pennant|napline|eyering)(\.\d+)?$')      # videokit: smoke, straw, bunting, the edge of a thought cloud
HEADGEAR, BIRD = re.compile('hat|cap|helmet|beret|kepi', re.I), re.compile('bird|pigeon|gull|dove|duck|swan|goose|geese|crow|sparrow|bee|butterfl', re.I)
def sampler(V, T, n):
    """fixed places on the triangles, so a mesh that bends keeps its points"""
    A = V[T]; w = np.linalg.norm(np.cross(A[:, 1] - A[:, 0], A[:, 2] - A[:, 0]), axis=1); r = np.random.default_rng(1)
    if w.sum() <= 0: return None
    k = r.choice(len(T), n, p=w / w.sum()); u = np.sort(r.random((n, 2)), axis=1); return T[k], np.c_[u[:, 0], u[:, 1] - u[:, 0], 1 - u[:, 1]]
def tris(me):
    me.calc_loop_triangles(); T = np.empty(len(me.loop_triangles) * 3, int); me.loop_triangles.foreach_get('vertices', T); V = np.empty(len(me.vertices) * 3); me.vertices.foreach_get('co', V); return V.reshape(-1, 3), T.reshape(-1, 3)
def grow(D):
    """close the holes between the points: each empty pixel takes the nearest distance of its neighbours when at least 3 are drawn"""
    P = np.pad(D, 1, constant_values=np.inf); N = np.stack([P[1 + a:H + 1 + a, 1 + b:W + 1 + b] for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]); f = np.isfinite(N); q = f.sum(0) >= 3
    return np.where(np.isfinite(D) | ~q, D, N.min(0))
def person_marks(o):
    """what the drawing says about who this is: True = a moustache"""
    im = rr.beancard.image_of(o)
    if im is None or re.search(r'@(P|B|S)|soot|custard', im.name): return None      # side and back views, and a face with soot or custard on it, don't tell
    A = rr.beancard.raw(im)[:, :, :4]; A = A[::max(1, A.shape[0] // 256), ::max(1, A.shape[1] // 256)]; h, w = A.shape[:2]; a = A[..., 3] > .5; ys, xs = np.nonzero(a)
    if not len(ys): return None
    R = A[..., :3]; skin = a & (R.min(2) > .75); ys, xs = np.nonzero(skin); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); box = np.zeros((h, w), bool); q = y1 - y0
    box[int(y0 + .08 * q):int(y0 + .5 * q), int(x0 + .12 * (x1 - x0)):int(x1 - .12 * (x1 - x0))] = True; r, g, b = R[..., 0], R[..., 1], R[..., 2]
    brown = a & box & (r > .3) & (r < .75) & (r - b > .15) & (r - g > .08) & (g - b > .06)
    return bool(re.search('curly|moustache|mustache', im.name)) or bool(brown.sum() > .008 * skin.sum())
def main():
    a = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; js = [x for x in a if x.endswith('.json')]; out = js[0]; c_ = a[a.index('--contacts') + 1] if '--contacts' in a else None
    sc = bpy.context.scene; O = bpy.data.objects; st = sc.get('gate_steps'); tab = json.loads(st) if isinstance(st, str) else json.load(open([x for x in js[1:] if x != c_][0])) if [x for x in js[1:] if x != c_] else {}
    so = sc.get('see_ok'); OK = tab.get('see_ok', []) + (json.loads(so) if isinstance(so, str) else []); FLY = tab.get('flights', []); f0, f1 = [int(x) for x in os.environ['FR'].split()] if 'FR' in os.environ else (sc.frame_start, sc.frame_end); S = rr.shots(); starts = {v[0] for v in S.values()} | set(tab.get('scene_starts', []))
    EV = [e for e in (rr.events(c_) if c_ else rr.events_in()) if e.get('grab') is not None and e.get('release') is not None]; names = rr.people()[0]; ppl = tuple(n + '_' for n in names) + tuple(o.name + '_' for o in O if o.type == 'EMPTY' and (o.get('kind') or O.get(o.name + '_whole')))
    hugs = lambda n, g, f, m, person: re.search('pillow|cushion|blanket|duvet|sack|bear|bouquet', label[g], re.I) and len({str(e.get('hand')).replace('h3', '') for e in EV if e['char'] == n and e['grab'] <= f <= e['release'] and any(x.name.startswith(str(e.get('prop'))) for o in G[g] for x in up(o))} | {sd for sd, h in person[n]['hand'].items() if (near_ := np.pad(np.isfinite(h), 5)) is not None and any(near_[5 + y:5 + y + H, 5 + x:5 + x + W][m].any() for y in (-4, 0, 4) for x in (-4, 0, 4))}) >= 2      # both arms round something soft: one part in front, one behind is right (armthrough looks for the arm going through it)
    armed = lambda n, f: any(e['char'] == n and re.match('RIFLE|MUSKET|GUN', str(e.get('prop')), re.I) and e['grab'] <= f <= e['release'] for e in EV)
    owner = lambda n: next((p for p in names if n.startswith(p + '_')), None)
    def up(o):
        while o: yield o; o = o.parent
    def alive(o): return any(x.animation_data and (x.animation_data.action or len(x.animation_data.drivers)) or len(x.constraints) or x.name in names for x in up(o))
    allm = [o for o in O if o.type == 'MESH' and '_SHW' not in o.name and rr.ever(o)]
    mine = lambda o: o.name.startswith(ppl) and bool(RIG.search(o.name))
    kit = bool(rr.kitrig.ALIAS) or any(m.name.startswith(('vk_', 'RKC_')) for m in bpy.data.materials); T = [o for o in allm if not mine(o) and not FX.search(o.name) and not ((kit or not names) and KITFX.search(o.name)) and max(o.dimensions) < .8 and len(o.data.polygons) and alive(o)]
    def fam(o):
        r = o
        while r.parent and (r.parent in TS or r.parent.type == 'EMPTY' and not owner(r.parent.name + '_') and not re.search('ROOT|SET', r.parent.name) and not FIXED.search(r.parent.name) and sum(x.type == 'MESH' for x in r.parent.children_recursive) <= 14): r = r.parent
        k = re.sub(r'(_act\w*|_S\d+|[._]\d+)+$', '', r.name); return (r.parent.name if r.parent else '') + '|' + re.sub(r'_(bit|bow|shaft|rim|top|cup)\w*$', '', k) if r.parent and owner(r.parent.name + '_') else r.name
    TS = set(T); G = {}; hatoff = lambda o, f: (lambda c: c.evaluate(f) > .5 if c else o.hide_render)(o.animation_data and o.animation_data.action and o.animation_data.action.fcurves.find('hide_render')); HATS = [o for o in O if kit and re.search(r'_hat\d+_', o.name)]      # the kit draws a worn hat as a card and swaps it for a solid one when it comes off
    for o in T: G.setdefault(fam(o), []).append(o)
    label = {k: k if kit and k in O and O[k].type == 'EMPTY' else min((o.name for o in v), key=len) for k, v in G.items()}; still = [o for o in allm if o not in TS and not mine(o) and not re.search(r'(^|_)fx_|shadow|motes|glow|beam|sky|cloud|glass|bubble|steam|smoke|pov_|halo|fog|haze|volume', o.name, re.I) and len(o.data.polygons)]
    parts = {}
    for n in names:
        kids = [o for o in O if o.name.startswith(n + '_') and o.type in ('MESH', 'CURVE') and '_SHW' not in o.name]; P = parts[n] = dict(body=[], head=[], hand={}, arm={}, face=[])
        for o in kids:
            m = re.search(r'_h3(-?1)_hand', o.name); k = re.search(r'_(?:n3|sleeve)(-?1)$', o.name)
            if m: P['hand'].setdefault(m[1], []).append(o)
            elif k: P['arm'].setdefault(k[1], []).append(o)
            elif rr.TORSO.search(o.name): P['body'].append(o)
            elif '_d_' in o.name: P['face'].append(o)
    keep = TS | {o for P in parts.values() for v in (P['body'], P['face'], *P['hand'].values(), *P['arm'].values()) for o in v}
    PH = [o for o in sc.objects if o.type in ('MESH', 'CURVE') and rr.ever(o) and re.search(r'pov_hand|^eyearm|^finger\d|^thumb', o.name)]; keep |= set(PH)
    for o in still: rr.solid(o)
    def box(o): M = np.array(o.matrix_world); q = np.array(o.bound_box) @ M[:3, :3].T + M[:3, 3]; return q.min(0), q.max(0)
    SB = {o.name: box(o) for o in still}; LIVE = [o for o in still if alive(o)]
    for o in O:
        if o.type in ('MESH', 'CURVE', 'FONT') and o not in keep and not re.search('_btop|_n3|_h3|_ap|_wleg|_act', o.name): o.hide_viewport = o not in still or not alive(o)
    LOC, BEND = {}, {}
    def pts(o):
        if o.name not in LOC:
            V, X = tris(o.data); n = 5000 if max(o.dimensions) > .2 else 1500; s = sampler(V, X, n); LOC[o.name] = V if s is None else (V[s[0]] * s[1][..., None]).sum(1)
        M = np.array(o.matrix_world); return LOC[o.name] @ M[:3, :3].T + M[:3, 3]
    def bendy(o, dg):
        e = o.evaluated_get(dg); me = e.to_mesh()
        if me is None or not len(me.polygons): e.to_mesh_clear(); return np.zeros((0, 3))
        V, X = tris(me); e.to_mesh_clear(); k = (o.name, len(V))
        if k not in BEND: BEND[k] = sampler(V, X, 4000)
        s = BEND[k]; M = np.array(o.matrix_world); return ((V[s[0]] * s[1][..., None]).sum(1) if s else V) @ M[:3, :3].T + M[:3, 3]
    fr = lambda cam: np.abs(np.array([v[:] for v in cam.data.view_frame(scene=sc)]))
    gx, gy = np.meshgrid((np.arange(W) + .5) / W * 2 - 1, 1 - (np.arange(H) + .5) / H * 2)
    def splat(P, V):
        D = np.full(PX, np.inf)
        if len(P):
            q = P @ V['Q'][:3, :3].T + V['Q'][:3, 3]; z = -q[:, 2]; ok = z > .02; q, z, P = q[ok], z[ok], P[ok]; x = np.floor((q[:, 0] / z / V['kx'] + 1) / 2 * W).astype(int); y = np.floor((1 - q[:, 1] / z / V['ky']) / 2 * H).astype(int); ok = (x >= 0) & (x < W) & (y >= 0) & (y < H); np.minimum.at(D, y[ok] * W + x[ok], np.linalg.norm(P[ok] - V['C'], axis=1))
        return grow(D.reshape(H, W))
    def card(o, V):
        D = np.full(PX, np.inf); C = rr.Card(o)
        if C.A is None: return D.reshape(H, W)
        q = C.points(9); q = q @ V['Q'][:3, :3].T + V['Q'][:3, 3]; z = np.maximum(-q[:, 2], .02); x, y = q[:, 0] / z / V['kx'], q[:, 1] / z / V['ky']; m = .12 * max(np.ptp(x), np.ptp(y)) + .02
        s = ((gx > x.min() - m) & (gx < x.max() + m) & (gy > y.min() - m) & (gy < y.max() + m)).ravel()
        if s.any(): h, back = C.hit(V['C'], V['P'][s]); D[s] = np.where(h, 1 + back, np.inf)      # V['P'] lie at distance 1 from the camera
        return D.reshape(H, W)
    def near(o, V):
        q = (np.array(o.bound_box) @ np.array(o.matrix_world)[:3, :3].T + np.array(o.matrix_world)[:3, 3]) @ V['Q'][:3, :3].T + V['Q'][:3, 3]; z = -q[:, 2]
        if z.max() < .02: return False
        if z.min() < .02: return True
        x, y = q[:, 0] / z / V['kx'], q[:, 1] / z / V['ky']; return x.max() > -1 and x.min() < 1 and y.max() > -1 and y.min() < 1
    def out_(P, V):
        """share of points P (world) outside the picture"""
        q = P @ V['Q'][:3, :3].T + V['Q'][:3, 3]; z = np.maximum(-q[:, 2], 1e-6); return float(((np.abs(q[:, 0] / z / V['kx']) > 1) | (np.abs(q[:, 1] / z / V['ky']) > 1) | (q[:, 2] > 0)).mean())
    def hid(P, V, L=None):
        """share of points P (world) that the set hides from the camera"""
        P = P[:: max(1, len(P) // 24)]; C = V['C']; lo, hi = np.minimum(P.min(0), C), np.maximum(P.max(0), C); B = [o for o in still if (SB[o.name][0] < hi).all() and (SB[o.name][1] > lo).all() and rr.shown(o) and rr.solid(o) and o.visible_camera]
        return float(rr.blocks(C, P, B, .01).mean()) if len(P) and B else 0.
    seenf = {}; log, prev, tested, last, FM, FN = {}, None, 0, {}, {}, {}; track = {}
    def rec(kind, thing, who, f, v=0.): log.setdefault((kind, thing, who), {})[f] = v
    vis = lambda D, Z: np.isfinite(D) & (D <= Z + .004)
    for f in range(f0, f1 + 1):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); cam = sc.camera; k = fr(cam); V = dict(Q=np.array(cam.matrix_world.normalized().inverted()), C=np.array(cam.matrix_world.translation), kx=k[:, 0].max() / k[0, 2], ky=k[:, 1].max() / k[0, 2]); R = np.array(cam.matrix_world.normalized())[:3, :3]
        d = np.c_[(gx * V['kx']).ravel(), (gy * V['ky']).ravel(), -np.ones(PX)]; V['P'] = V['C'] + (d / np.linalg.norm(d, axis=1)[:, None]) @ R.T
        for o in LIVE: SB[o.name] = box(o)
        cut = prev is None or f in starts or cam.name != prev['cam'] or np.linalg.norm(V['C'] - prev['C']) > .45 or np.degrees(np.arccos(min(1, R[:, 2] @ prev['R']))) > 7
        L, PT, person = {}, {}, {}
        for n in names:
            P = parts[n]; Q = person[n] = dict(cloth={}, sleeved=set(), body=None, face=None, arm={}, hand={})
            for key in ('body', 'face'):
                o = next((o for o in P[key] if rr.shown(o)), None)
                if o:
                    D = card(o, V)
                    if np.isfinite(D).any(): L[(key, n)] = Q[key] = D
                    if key == 'face' and np.isfinite(D).sum() > .0015 * PX:
                        im = rr.beancard.image_of(o); FN[n] = im.name; FM.setdefault(im.name, person_marks(o)); s = next((s for s, v in S.items() if v[0] <= f < v[1]), '')
                        if FM[im.name] is not None: seenf[(n, f)] = D; track.setdefault((n, s), {})[f] = (im.name, FM[im.name])
            for sd in ('1', '-1'):
                A = [splat(bendy(o, dg), V) for o in P['arm'].get(sd, []) if rr.shown(o)]; A = [x for x in A if np.isfinite(x).any()]; h = next((o for o in P['hand'].get(sd, []) if rr.shown(o)), None); h = card(h, V) if h else None
                if A: 
                    L[('arm', n, sd)] = Q['arm'][sd] = np.min(A, axis=0); Q['cloth'][sd] = Q['arm'][sd].copy(); Q['sleeved'] |= {sd} if len(A) > 1 else set()
                    if len(A) < 2 and h is not None and np.isfinite(h).any():      # a bare arm: the last piece before the hand belongs to the grip
                        hy, hx = np.nonzero(np.isfinite(h)); rad = max(np.ptp(hx), np.ptp(hy)) + 4; Y, X = np.mgrid[:H, :W]; Q['cloth'][sd][(X - hx.mean()) ** 2 + (Y - hy.mean()) ** 2 < rad ** 2] = np.inf
                if h is not None and np.isfinite(h).any(): L[('hand', n, sd)] = Q['hand'][sd] = h
        for g, v in G.items():
            on = [o for o in v if rr.shown(o) and near(o, V)]
            if on:
                p = np.concatenate([pts(o) for o in on]); D = splat(p, V)
                if np.isfinite(D).any(): L[('thing', g)] = D; PT[g] = p
        PV = {o.name: card(o, V) if rr.alpha(o) is not None else splat(pts(o) if o.type == 'MESH' else bendy(o, dg), V) for o in PH if rr.shown(o)}; POV = np.min(list(PV.values()), axis=0) if PV else None
        Z = np.min(list(L.values()), axis=0) if L else np.full((H, W), np.inf); area = {}; mask = {}
        for key, D in L.items():
            if key[0] == 'thing': mask[key] = vis(D, Z); area[key] = mask[key].sum() / PX
        for n in names:                                            # an arm with its hand, as far as nothing hides it
            for sd in ('1', '-1'):
                m = np.zeros((H, W), bool)
                for key in (('arm', n, sd), ('hand', n, sd)):
                    if key in L: m |= vis(L[key], Z)
                if m.any(): mask[('limb', n, sd)] = m; area[('limb', n, sd)] = m.sum() / PX
        OTH = {n: np.min([D for k, D in L.items() if k[0] != 'thing' and k[1] != n], axis=0) for n in names if any(k[0] != 'thing' and k[1] != n for k in L)}      # everybody else, as distances
        flat_ = set()
        for n in names:                                            # a face more than half behind somebody doesn't count
            D = seenf.pop((n, f), None)
            if D is not None and (vis(D, Z)).sum() < .5 * np.isfinite(D).sum(): [v.pop(f, None) for k, v in track.items() if isinstance(k, tuple) and k[0] == n]
        for g in PT:                                               # a flap or badge lying flat on the coat is part of the drawing
            D = L[('thing', g)]; m = np.isfinite(D)
            for n in names:
                b = person[n]['body']
                if b is not None and (m & np.isfinite(b)).sum() > .9 * m.sum() and abs(np.median(D[m & np.isfinite(b)] - b[m & np.isfinite(b)])) < .03 and all(o.parent and (owner(o.parent.name + '_') or o.parent in TS) for o in G[g]): flat_.add(g)
        now = dict(cam=cam.name, C=V['C'], R=R[:, 2], mask={k: v for k, v in mask.items() if k[1] not in flat_}, area=area, PT=PT, V=V, person=person, POV={k: np.isfinite(q) for k, q in PV.items()}, hats={o.name for o in HATS if not hatoff(o, f)})
        # things that come and go
        if not cut and not any(abs(f - x) <= 2 for v in [*S.values(), tab.get('scene_starts', [])] for x in v):      # a shot starts and ends in a blend of a few frames
            for A, B, kind in ((now, prev, 'POPIN'), (prev, now, 'POPOUT')):
                for key, m in A['mask'].items():
                    lim = ARM if key[0] == 'limb' else SMALL
                    if A['area'][key] < lim or B['area'].get(key, 0) > .1 * A['area'][key]: continue
                    ys, xs = np.nonzero(m)
                    if xs.min() < 3 or xs.max() > W - 4 or ys.min() < 3 or ys.max() > H - 4: continue
                    if key[0] == 'thing' and key in B['mask'] and key[1] in B['PT']: continue      # it was there, behind somebody
                    big = np.pad(m, 6)
                    gone = [q for q in B['mask'] if q[0] == key[0] and (q not in A['mask'] or A['area'][q] < .1 * B['area'][q]) and B['area'][q] > .35 * A['area'][key]]
                    c = np.array([xs.mean(), ys.mean()])
                    if any(np.linalg.norm(np.array([z.mean() for z in np.nonzero(B['mask'][q])[::-1]]) - c) < .12 * W and (key[0] == 'thing' or q[1] == key[1]) for q in gone): continue      # one drawing or part gives way to the next
                    if key[0] == 'limb':
                        E = A['person'][key[1]]; bd = E['body']; fc = E['face']
                        if bd is None: continue
                        by, bx = np.nonzero(np.isfinite(bd)); hw = np.ptp(np.nonzero(np.isfinite(fc))[1]) if fc is not None else np.ptp(bx) * 1.5; q = np.c_[xs, ys]; far = float(np.sqrt(((q[:, None] - np.c_[bx, by][None, ::7]) ** 2).sum(2)).min(1).max() / max(hw, 1))
                        if far < OUT: continue
                    if key[0] == 'thing' and any(np.pad(q, 4)[4 + dy:4 + dy + H, 4 + dx:4 + dx + W][m].any() and B['POV'].get(k, np.zeros(1)).sum() < .4 * q.sum() for k, q in A['POV'].items() for dy in (-4, 0, 4) for dx in (-4, 0, 4)): continue      # a hand of our own eyes brings it in, or takes it out
                    if key[0] == 'thing' and B['hats'] - A['hats'] and HEADGEAR.search(label[key[1]]): continue
                    if key[0] == 'thing' and hid(A['PT'][key[1]], A['V']) > .6: continue
                    if key[0] == 'thing' and any(rr.shown(o) for o in G[key[1]]) and out_(A['PT'][key[1]], B['V']) > .5: continue      # the camera swings away from it, or onto it
                    if key[0] == 'limb' and key[2] in ('1', '-1') and any(q[0] == 'limb' and q[1] == key[1] for q in gone): continue
                    rec(kind, label[key[1]] if key[0] == 'thing' else 'arm ' + key[2], '' if key[0] == 'thing' else key[1], f, A['area'][key])
        # things in the hands, over faces, through people
        ELL = {}                                                   # eyes and mouth, and the face a little wider, as ovals on the drawn head
        for n in names:
            E = person[n]['face']; o = next((o for o in parts[n]['face'] if rr.shown(o)), None)
            if E is None or np.isfinite(E).sum() < .004 * PX or re.search('@B|_back', rr.beancard.image_of(o).name): continue
            ys, xs = np.nonzero(np.isfinite(E)); y0, hh, x0, ww = ys.min(), np.ptp(ys), xs.min(), np.ptp(xs); yy, xx = np.mgrid[:H, :W]; side = {'QL': -.12, 'QR': .12, 'PL': -.25, 'PR': .25}.get((re.search(r'@(\w\w?)', rr.beancard.image_of(o).name) or [0, ''])[1], 0)
            ELL[n] = [(((xx - x0 - (.5 + k * side) * ww) / (rx * ww)) ** 2 + ((yy - y0 - .62 * hh) / (ry * hh)) ** 2 < 1) & np.isfinite(E) for k, rx, ry in ((1, .27, .26), (.5, .34, .32))]
        for n in names:                                            # somebody else's arm across the eyes and mouth
            E = person[n]['face']
            if n not in ELL: continue
            for (_, q, sd), M_ in [(k, v) for k, v in mask.items() if k[0] == 'limb' and k[1] != n]:
                v = (M_ & ELL[n][0]).sum() / max(1, ELL[n][0].sum())
                if v > FACE: rec('NOTE arm over a face in a firing row' if v < .25 and armed(q, f) and armed(n, f) else 'ARMFACE', 'arm %s of %s' % (sd, q), n, f, v)
        B0 = {g: (p.min(0), p.max(0)) for g, p in PT.items()}; ok, air = set(), []
        for g, p in PT.items():
            key = ('thing', g); D = L[key]; m = np.isfinite(D); tested += 1; c = p.mean(0); T_ = track.setdefault(g, {}); T_[f] = c
            if m.sum() < 25: ok.add(g); continue
            for n in names:
                Q = person[n]
                for part, E in [('sleeve', x) for x in Q['cloth'].values()] + [('body', Q['body']), ('head', Q['face'])]:
                    if E is None or part == 'head' and re.search('@B|_back', FN.get(n, '')): continue      # aiming, seen from behind: the head hides the butt
                    b = m & np.isfinite(E); w = b.sum()
                    if w < max(18, .15 * m.sum()): continue
                    df = np.full((H, W), np.nan); df[b] = D[b] - E[b]; fro, beh = np.nan_to_num(df, nan=9.) < -.003, np.nan_to_num(df, nan=-9.) > .003
                    if min(fro.sum(), beh.sum()) < max(.15 * w, 5): continue
                    nf, nb = fro & (df > -.03), beh & (df < .03); t = (nf[1:] & nb[:-1]).sum() + (nf[:-1] & nb[1:]).sum() + (nf[:, 1:] & nb[:, :-1]).sum() + (nf[:, :-1] & nb[:, 1:]).sum()
                    if t >= 3 and (vis(E, Z) & beh).sum() >= 5: rec('NOTE back edge in the coat' if part == 'body' and re.search('tray|board|plate|paddle', label[g], re.I) else 'NOTE soft thing in the arms' if part == 'sleeve' and hugs(n, g, f, m, person) else 'THROUGH', label[g], '%s of %s' % (part, n), f, min(fro.sum(), beh.sum()) / w)
                if Q['face'] is not None:
                    if n in ELL:
                        E = Q['face']; over = mask[key] & (D < E); v, w = [(e & over).sum() / max(1, e.sum()) for e in ELL[n]]
                        if (v > FACE or w > HEAD) and np.median(E[np.isfinite(E)]) - np.median(D[m]) < NEAR: rec('NOTE at the mouth' if FOOD.search(label[g]) else 'OVERFACE', label[g], n, f, max(v, w))
            if m.sum() < SMALL * .6 * PX: ok.add(g); continue
            flat = any(re.search(F['prop'], x.name) for F in FLY if F['f0'] <= f <= F['f1'] for o in G[g] for x in up(o))
            if flat or all(FIXED.search(o.name) for o in G[g]) or FIXED.search(label[g]): ok.add(g); continue
            ys, xs = np.nonzero(mask[key]); held = False
            if not names and POV is not None and len(xs):      # a first-person shot with nobody else in it: only our own hands
                hy, hx = np.nonzero(np.isfinite(POV))
                if len(hy): q = np.c_[hx, hy][::3]; r = np.c_[xs, ys][:: max(1, len(xs) // 300)]; held = np.sqrt(((q[:, None] - r[None]) ** 2).sum(2)).min() < .02 * W and abs(np.median(POV[hy, hx]) - np.median(D[m])) < 1.
            for n in names:
                for sd, h in list(person[n]['hand'].items()) + ([('pov', POV)] if POV is not None and n == names[0] else []):
                    hv = np.isfinite(h) & (vis(h, Z) | (np.isfinite(D) & (D < h)) | (OTH[n] < h - .004 if n in OTH else False))      # the hand in sight, behind the thing it holds, or behind somebody else
                    sl = person[n]['arm'].get(sd); hv &= ~(sl < h - .001) if sl is not None and not kit else True
                    hy, hx = np.nonzero(hv); was = held; ys, xs = np.nonzero(mask[key] if (hv & vis(h, Z)).any() else m)      # a hand behind somebody else: near any part of the thing will do
                    if len(hy) >= 2 and len(xs): q = np.c_[hx, hy][::3]; r = np.c_[xs, ys][:: max(1, len(xs) // 300)]; held |= np.sqrt(((q[:, None] - r[None]) ** 2).sum(2)).min() < .02 * W and abs(np.median(h[hv]) - np.median(D[m])) < (1. if kit else .5)      # the kit's hand covers the thing for the lens, wherever the thing is
                    if held and not was and sd in person[n]['sleeved']:
                        E = person[n]['arm'][sd]; u = (m & np.isfinite(E) & (D > E + .003) & (E <= Z + .004)).sum() / m.sum()
                        if .35 < u < .97 and not re.search('collar|belt|strap|loop', label[g]): rec('SUNK' if any(e.get('char') == n and str(e.get('hand')) == 'h3' + sd and e['grab'] <= f <= e['release'] and any(x.name.startswith(str(e.get('prop'))) for o in G[g] for x in up(o)) for e in EV) else 'NOTE sunk', label[g], 'sleeve of ' + n, f, u)
                b = person[n]['body']
                if b is not None and (m & np.isfinite(b)).sum() > .2 * m.sum() and np.nanmedian(np.where(m & np.isfinite(b), abs(D - np.where(np.isfinite(b), b, 0)), np.nan)) < .25: held = True      # worn, or tucked in at the belt
            if held: ok.add(g); continue
            q = p[:: max(1, len(p) // 40)]; lo, hi = q.min(0) - .03, q.max(0) + .03
            for o in still:
                if (SB[o.name][0] < hi).all() and (SB[o.name][1] > lo).all() and rr.solid(o) and rr.shown(o) and min(rr.dist(Vector(x), [o]) for x in q) < .025: ok.add(g); break
            else: air.append(g)
        for _ in range(4):                                         # a tart on a tray that somebody holds
            for g in list(air):
                for h in ok & set(PT):
                    if h != g and (B0[g][0] < B0[h][1] + .02).all() and (B0[h][0] < B0[g][1] + .02).all(): air.remove(g); ok.add(g); break
        for g in air:
            if area[('thing', g)] > SMALL * .6 and hid(PT[g], V) < .5: rec('NOTE bird in the air' if BIRD.search(label[g]) else 'NOHAND', label[g], '', f, area[('thing', g)])
        prev = now
    # falling freely: no hand needed
    for (k, t, w), F in list(log.items()):
        if k != 'NOHAND': continue
        T_ = next(track[g] for g in G if label[g] == t)
        runs = []
        for f in sorted(F): runs.append([f]) if not runs or f > runs[-1][-1] + 1 else runs[-1].append(f)
        for q in runs:                                             # one even pull downward explains the whole stretch
            if len(q) >= 5:
                t_ = np.arange(len(q)) / 30; z = np.array([T_[f][2] for f in q]); c = np.polyfit(t_, z, 2)
                if c[0] * 2 < -4 and np.abs(np.polyval(c, t_) - z).max() < .01: [F.pop(f) for f in q]
    for (n, s), F in [(k, v) for k, v in track.items() if isinstance(k, tuple)]:
        on = [f for f in F if F[f][1]]; off = [f for f in F if not F[f][1]]
        if on and off:
            for f in min(on, off, key=len): rec('FACESWAP', 'moustache %s, drawing ' % ('on' if F[f][1] else 'off') + F[f][0], n, f)
    rows, waived = [], []
    for (k, t, w), F in sorted(log.items()):
        r = {f: v for f, v in F.items()}; runs = []
        for f in sorted(r): runs.append([f]) if not runs or f > runs[-1][-1] + 1 else runs[-1].append(f)
        need = {'NOTE sunk': 3, 'NOTE back edge in the coat': 3, 'NOTE at the mouth': 3, 'NOTE bird in the air': 4, 'NOTE arm over a face in a firing row': 4, **dict(NOHAND=4, OVERFACE=3, ARMFACE=4, THROUGH=2, SUNK=3)}.get(k, 1); fr_ = [f for q in runs if len(q) >= need for f in q]
        free = [x for x in OK if all(x.get(z) for z in ('kind', 'thing', 'who', 'frames', 'why')) and x['kind'] == k and re.search(x['thing'], t + ' ' + w)]; left = [f for f in fr_ if not any(x['frames'][0] <= f <= x['frames'][1] for x in free)]
        if len(left) < len(fr_): waived.append((k, t, w, rr.spans(sorted(set(fr_) - set(left))), free[0]['why']))
        if left: rows.append(dict(kind=k, thing=t, who=w, frames=left, worst=round(float(max(r[f] for f in left)), 3), at=max(left, key=lambda f: r[f])))
    notes = [r for r in rows if r['kind'].startswith('NOTE')]; rows = [r for r in rows if r not in notes]
    for r in rows + notes: print('  ', r['kind'], r['thing'], r['who'], rr.spans(r['frames']), '' if r['kind'] == 'FACESWAP' else '%.1f %% at f%d' % (100 * r['worst'], r['at']), '(blown or thrown? then it needs a flights row in STEPS.json)' if r['kind'] == 'NOHAND' else '')
    for x in waived: print('   WAIVED', *x)
    for x in OK:
        if not all(x.get(z) for z in ('kind', 'thing', 'who', 'frames', 'why')): print('   BAD WAIVER (needs kind, thing, who, frames, why)', json.dumps(x))
    s = rr.finish('SEECHECK', rows, tested + len(names), '%d people, %d loose things, %d frames, %d faults' % (len(names), len(G), f1 - f0 + 1, len(rows))); json.dump(dict(state=s, faults=rows, notes=notes), open(out, 'w'), indent=1); sys.stdout.flush(); os._exit(1 if s == 'FAIL' else 0)
main()
